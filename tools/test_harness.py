"""Cenários locais em cópia descartável, sem acessar o modelo externo."""

import hashlib
import json
import os
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import harness
import memory
import sdd


class HarnessTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path.cwd()
        self.addCleanup(os.chdir, root)
        os.chdir(temp.name)
        for name in [
            "docs/harness/templates",
            "docs/integration",
            "docs/architecture",
            "docs/contracts",
            "docs/features",
            "docs/development",
        ]:
            shutil.copytree(root / name, name)
        Path("docs/specs").mkdir()
        self.event = {
            "id": "e1",
            "referencia": "teste",
            "feito": "Rascunho",
            "validacao": "não executada",
            "pendente": "Revisão",
            "proxima": "Ler critérios",
        }

    def test_retomada_e_repeticao(self):
        memory.write("demo", "inicio", self.event)
        memory.write("demo", "inicio", self.event)
        self.assertEqual(len(memory.verify(memory.folder("demo"))), 1)
        with self.assertRaisesRegex(ValueError, "reutilizado"):
            memory.write("demo", "inicio", dict(self.event, feito="Outro"))
        with self.assertRaisesRegex(ValueError, "Conflito"):
            memory.write("demo", "inicio", dict(self.event, id="e2"))

    def test_interrupcao_entre_log_e_resumo(self):
        replace = memory.replace

        def interrupt(path, text):
            if path.name == "MEMORY.md":
                raise OSError("interrupção")
            replace(path, text)

        with patch.object(memory, "replace", interrupt), self.assertRaises(OSError):
            memory.write("demo", "inicio", self.event)
        with self.assertRaisesRegex(ValueError, "divergente"):
            memory.verify(memory.folder("demo"))
        memory.write("demo", "e1")
        self.assertEqual(memory.verify(memory.folder("demo"))[-1]["id"], "e1")

    def test_resumo_divergente(self):
        memory.write("demo", "inicio", self.event)
        (memory.folder("demo") / "MEMORY.md").write_text("Próxima ação obsoleta")
        with self.assertRaisesRegex(ValueError, "divergente"):
            memory.write("demo", "e1", dict(self.event, id="e2"))

    def test_proxima_acao_repetida(self):
        with self.assertRaisesRegex(ValueError, "repete"):
            memory.write(
                "demo", "inicio", dict(self.event, proxima=self.event["feito"])
            )

    def test_retomada_com_dois_avancos(self):
        memory.write("demo", "inicio", self.event)
        memory.write(
            "demo",
            "e1",
            dict(self.event, id="e2", feito="Ler critérios", proxima="Testar"),
        )
        entries = memory.verify(memory.folder("demo"))
        self.assertEqual([e["id"] for e in entries], ["e1", "e2"])
        self.assertNotIn("Rascunho", memory.summary(entries[-1]))
        self.assertIn("Testar", memory.summary(entries[-1]))

    def test_escopo(self):
        with self.assertRaises(ValueError):
            memory.write("../outro", "inicio", self.event)

    def test_rascunho_e_ids(self):
        path = sdd.create("demo", "SPEC-901", "TASK-9001", "Rascunho")
        self.assertTrue(path.is_file())
        self.assertIn("SPEC-901", sdd.validate_specs(set())[0])
        for sid, task in [("SPEC-901", "TASK-9002"), ("SPEC-902", "TASK-9001")]:
            with self.assertRaises(ValueError):
                sdd.create("outro", sid, task, "Repetição")

    def test_impacto_indireto_e_ciclo(self):
        def edge(source, target, op):
            return {
                "origem": source,
                "destino": target,
                "operacao": op,
                "id": op,
                "contrato": "pb",
                "feature": "f",
            }

        edges = {
            "1": edge("B", "C", "gravar"),
            "2": edge("A", "B", "ler"),
            "3": edge("B", "A", "mostrar"),
        }
        self.assertEqual(
            harness.find(edges, "gravar", True),
            {"1": "direto", "2": "indireto", "3": "indireto"},
        )

    def test_fluxo_orfao(self):
        data = json.loads(harness.MAP.read_text())
        data["fluxos"]["FLOW-999"] = {"passos": ["REL-999"]}
        harness.MAP.write_text(json.dumps(data))
        with self.assertRaisesRegex(ValueError, "fluxo inválido"):
            harness.graph()

    def test_aceite(self):
        path = sdd.create("demo", "SPEC-901", "TASK-9001", "Rascunho")
        s = dict(sdd.specs())[path]

        def check():
            path.write_text("```yaml\n" + json.dumps(s) + "\n```\n")
            return sdd.validate_specs(set())

        s["requisitos"]["NFR-002"] = "Limite"
        with self.assertRaisesRegex(ValueError, "sem CT"):
            check()
        s["cenarios"]["CT-001"]["cobre"].append("NFR-002")
        s["tarefas"]["TASK-9001"] = "verificada"
        with self.assertRaisesRegex(ValueError, "falta aprovação"):
            check()
        s["estado"] = "aprovada"
        with self.assertRaisesRegex(ValueError, "bloqueante"):
            check()
        s["requisitos"]["FR-001"] = "Exibir total"
        s["cenarios"]["CT-001"]["esperado"] = "Total zero"
        s.update(pendencias=[], aprovacao="ok.md", evidencia="report.json")
        Path("ok.md").write_text("aprovação sintética")
        test = Path("test.py")
        test.write_text("# SPEC-901 CT-001 rev=1")
        Path("app.py").write_text("total = 0")
        report = {
            "spec": "SPEC-901",
            "versao": s["versao"],
            "comando": "teste sintético",
            "codigo": 0,
            "data": "2026-12-31",
            "arquivos": {
                n: hashlib.sha256(Path(n).read_bytes()).hexdigest()
                for n in ("test.py", "app.py")
            },
            "resultados": {
                "CT-001": {"rev": 1, "resultado": "passou", "teste": "test.py"}
            },
        }
        Path(s["evidencia"]).write_text(json.dumps(report))
        check()
        s["cenarios"]["CT-001"]["rev"] = 2
        with self.assertRaisesRegex(ValueError, "rev=2"):
            check()
        Path("app.py").write_text("mudou")
        with self.assertRaisesRegex(ValueError, "desatualizada"):
            check()


if __name__ == "__main__":
    unittest.main()
