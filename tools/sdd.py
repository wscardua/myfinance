"""Especificações Markdown com bloco YAML restrito à sintaxe JSON."""

import hashlib
import json
import re
from pathlib import Path

from memory import folder, require

TEMPLATE = Path("docs/harness/templates/SPEC.md")
EXTENSIONS = [
    "financial",
    "database",
    "contracts",
    "security",
    "desktop",
    "ux",
    "ai",
    "async",
    "operations",
    "performance",
]


def local(name):
    path = Path(name)
    require(
        not path.is_absolute()
        and ".." not in path.parts
        and path.parts[0] not in (".git", "modelo-hardness")
        and path.resolve().is_relative_to(Path.cwd())
        and path.is_file(),
        f"Arquivo local inválido ou ausente: {name}",
    )
    return path


def unique(pairs):
    obj = {}
    for key, value in pairs:
        require(key not in obj, f"Chave duplicada: {key}")
        obj[key] = value
    return obj


def load(text):
    return json.loads(text, object_pairs_hook=unique)


def specs():
    for path in sorted(Path("docs/specs").glob("*/SPEC-*.md")):
        text = path.read_text()
        blocks = re.findall(r"^```yaml\n(.*?)\n```$", text, re.MULTILINE | re.DOTALL)
        require(len(blocks) == 1, f"{path}: espere um bloco yaml")
        yield path, load(blocks[0])


def create(scope, sid, task, title):
    require(
        scope not in ("global", "integration")
        and re.fullmatch("SPEC-[0-9]{3,}", sid)
        and re.fullmatch("TASK-[0-9]{4,}", task)
        and title.strip()
        and len(title.splitlines()) == 1,
        "Use escopo local, SPEC-NNN, TASK-NNNN e título em uma linha",
    )
    for _, s in specs():
        require(
            sid != s["id"] and task not in s["tarefas"], "SPEC ou TASK já utilizada"
        )
    path = folder(scope) / (sid + ".md")
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x") as f:
        f.write(
            TEMPLATE.read_text()
            .replace("@ID@", sid)
            .replace("@TASK@", task)
            .replace("@TITLE@", title)
        )
    return path


def verify_report(s, path):
    report = load(local(s["evidencia"]).read_text())
    require(
        report["spec"] == s["id"]
        and report["versao"] == s["versao"]
        and report["comando"].strip()
        and report["codigo"] == 0
        and report["data"].strip()
        and report["arquivos"],
        f"{path}: evidência inválida ou de outra versão",
    )
    tests = {result["teste"] for result in report["resultados"].values()}
    require(
        set(report["arquivos"]) - tests, "Inclua os artefatos exercitados no relatório"
    )
    for name, digest in report["arquivos"].items():
        require(
            hashlib.sha256(local(name).read_bytes()).hexdigest() == digest,
            f"Evidência desatualizada: {name}",
        )
    require(
        set(report["resultados"]) == set(s["cenarios"]),
        "Cobertura de execução divergente",
    )
    for cid, ct in s["cenarios"].items():
        r = report["resultados"][cid]
        marker = f"{s['id']} {cid} rev={ct['rev']}"
        require(
            r["resultado"] == "passou"
            and r["rev"] == ct["rev"]
            and r["teste"] in report["arquivos"]
            and re.search(re.escape(marker) + r"\b", local(r["teste"]).read_text()),
            f"Falta aprovação atual de {marker}",
        )


def validate_specs(edges):
    seen = set()
    tasks = set()
    for path, s in specs():
        sid = s["id"]
        require(
            re.fullmatch("SPEC-[0-9]{3,}", sid)
            and sid == path.stem
            and sid not in seen,
            f"{path}: ID inválido ou repetido",
        )
        seen.add(sid)
        require(
            re.fullmatch(r"\d+\.\d+\.\d+", s["versao"])
            and s["estado"] in ("rascunho", "revisao", "aprovada", "substituida")
            and s["entrega"].strip(),
            f"{sid}: versão ou estado inválido",
        )
        require(
            s["fontes"]
            and set(s["relacoes"]) <= edges
            and set(s["extensoes"]) <= set(EXTENSIONS),
            f"{sid}: confira fontes, relações e extensões",
        )
        for source in s["fontes"]:
            local(source)
        req = s["requisitos"]
        require(
            req
            and all(
                re.fullmatch(r"(?:FR|NFR|QL)-\d{3,}", k) and v.strip()
                for k, v in req.items()
            ),
            f"{sid}: requisitos inválidos",
        )
        covered = set()
        for cid, ct in s["cenarios"].items():
            require(
                re.fullmatch(r"CT-\d{3,}", cid)
                and type(ct["rev"]) is int
                and ct["rev"] > 0
                and ct["esperado"].strip()
                and ct["cobre"]
                and set(ct["cobre"]) <= req.keys(),
                f"{sid}/{cid}: CT inválido",
            )
            covered.update(ct["cobre"])
        require(
            covered == req.keys(),
            f"{sid}: requisitos sem CT {sorted(req.keys() - covered)}",
        )
        require(
            s["tarefas"] and isinstance(s["pendencias"], list),
            f"{sid}: confira tarefas e pendências",
        )
        if s["estado"] == "aprovada":
            require(
                not s["pendencias"] and "A definir" not in path.read_text(),
                f"{sid}: pendência bloqueante",
            )
            local(s["aprovacao"])
        for task, state in s["tarefas"].items():
            require(
                re.fullmatch(r"TASK-\d{4,}", task)
                and task not in tasks
                and state
                in (
                    "planejada",
                    "bloqueada",
                    "execucao",
                    "validacao",
                    "verificada",
                    "cancelada",
                ),
                f"{task}: tarefa inválida ou repetida",
            )
            tasks.add(task)
            if (
                state in ("execucao", "validacao", "verificada")
                and s["estado"] != "substituida"
            ):
                require(s["estado"] == "aprovada", f"{task}: falta aprovação")
            if state == "verificada" and s["estado"] != "substituida":
                verify_report(s, path)
    return seen, tasks
