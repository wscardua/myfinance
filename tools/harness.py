"""Harness local do orgfin4u. Execute da raiz com Python 3.11+."""

import argparse
import json
import re
import sys
from pathlib import Path

import memory
import sdd
from memory import require

MAP = Path("docs/integration/map.yaml")


def graph():
    data = sdd.load(MAP.read_text())
    nodes = set(data["dominios"] + data["clientes"])
    arch = Path("docs/architecture/ARQ-01-solution.md").read_text()
    require(
        len(set(data["dominios"])) == 8
        and all(f"{name} Engine" in arch for name in data["dominios"]),
        "Domínios divergentes da ARQ-01",
    )
    edges = {}
    for e in data["relacoes"]:
        key = e["id"]
        require(
            re.fullmatch(r"REL-\d{3,}", key)
            and key not in edges
            and {e["origem"], e["destino"]} <= nodes,
            f"{key}: ID ou componente inválido",
        )
        pb = e["contrato"]
        source = sdd.local("docs/contracts/" + data["fontes"][pb] + ".md").read_text()
        require(
            pb in source.splitlines()[0]
            and e["operacao"].strip()
            and e["operacao"] in source,
            f"{key}: operação ausente em {pb}",
        )
        sdd.local("docs/features/" + e["feature"] + ".md")
        require(
            e["estado"] in ("planejada", "implementada", "verificada"),
            f"{key}: estado inválido",
        )
        if e["estado"] != "planejada":
            sdd.local(e["codigo"])
        if e["estado"] == "verificada":
            sdd.local(e["evidencia"])
        edges[key] = e
    for fid, f in data["fluxos"].items():
        require(
            re.fullmatch(r"FLOW-\d{3,}", fid)
            and f["passos"]
            and set(f["passos"]) <= edges.keys(),
            f"{fid}: fluxo inválido",
        )
    return edges, data["fluxos"]


def find(edges, term, transitive):
    fields = ("id", "origem", "destino", "contrato", "operacao", "feature")
    found = {
        k
        for k, e in edges.items()
        if term.casefold() in [e[f].casefold() for f in fields]
    }
    result = {k: "direto" for k in edges if k in found}
    while transitive and found:
        users = {edges[k]["origem"] for k in found}
        found = {
            k for k, e in edges.items() if e["destino"] in users and k not in result
        }
        result.update({k: "indireto" for k in edges if k in found})
    return result


def query(cmd, term):
    edges, flows = graph()
    if cmd == "flow":
        f = flows[term.upper()]
        print(f["titulo"])
        matches = dict.fromkeys(f["passos"], "passo")
    else:
        matches = find(edges, term, cmd == "impact")
    for k, kind in matches.items():
        e = edges[k]
        print(
            f"{kind} · {k} · {e['origem']} → {e['destino']} · {e['contrato']} {e['operacao']} · {e['feature']} · {e['estado']}"
        )
    for fid, f in flows.items():
        if cmd != "flow" and set(matches).intersection(f["passos"]):
            print(fid, f["titulo"])
    ok = bool(matches)
    for path, s in sdd.specs():
        if (
            set(matches).intersection(s["relacoes"])
            or term.casefold() in json.dumps(s, ensure_ascii=False).casefold()
        ):
            print(path, s["versao"], s["estado"], s["tarefas"])
            print("Fontes", *s["fontes"])
            if "evidencia" in s:
                print("Relatório declarado", s["evidencia"])
            for cid, ct in s["cenarios"].items():
                print(cid, "rev", ct["rev"], ct["cobre"], ct["esperado"])
            ok = True
    require(
        ok,
        "Sem registro no recorte mapeado. Investigue as fontes antes de concluir ausência de impacto.",
    )


def status():
    print(memory.summary(memory.verify(memory.folder("global"))[-1]))
    for path, s in sdd.specs():
        print(path, s["versao"], s["estado"])
        for task, state in s["tarefas"].items():
            print(f"  {task} · {state}")
        for item in s["pendencias"]:
            print(f"  Pendente · {item}")


def validate():
    edges, flows = graph()
    specs, tasks = sdd.validate_specs(edges.keys())
    roots = {memory.folder("global"), memory.folder("integration")}
    roots.update(p.parent for p in Path("docs/specs").glob("*/MEMORY*.md"))
    for root in roots:
        memory.verify(root)
    skills = Path(".agents/skills")
    names = "workflow specification architecture memory integration backend contracts database financial ai ux-design react electron testing review operations"
    for name in names.split():
        label = "orgfin-" + name
        content = (skills / label / "SKILL.md").read_text()
        require(
            content.startswith(f"---\nname: {label}\ndescription: ")
            and "\n---\n" in content,
            label,
        )
    print(
        f"Harness íntegro · SPECs {len(specs)} · tarefas {len(tasks)} · relações {len(edges)} · fluxos {len(flows)} · memórias {len(roots)} · 16 skills"
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="cmd", required=True)
    commands.add_parser(
        "status", help="mostrar retomada, versões, tarefas e pendências"
    )
    commands.add_parser("validate", help="verificar vínculos, memórias e cobertura")
    for cmd, help_text in [
        ("trace", "buscar SPEC, tarefa, contrato ou operação"),
        ("impact", "incluir consumidores indiretos"),
        ("flow", "listar passos de um fluxo"),
    ]:
        commands.add_parser(cmd, help=help_text).add_argument("term")
    commands.add_parser("resume", help="consultar memória").add_argument(
        "scope", nargs="?", default="global"
    )
    for cmd in ("checkpoint", "rebuild"):
        p = commands.add_parser(
            cmd,
            help="gravar evento" if cmd == "checkpoint" else "recriar resumo do diário",
        )
        p.add_argument("scope")
        p.add_argument("--after", required=True)
        if cmd == "checkpoint":
            for field in (
                "id",
                "referencia",
                "feito",
                "validacao",
                "pendente",
                "proxima",
            ):
                p.add_argument("--" + field, required=True)
    p = commands.add_parser("new", help="criar rascunho SDD com tarefa planejada")
    for arg in ("scope", "spec", "task", "title"):
        p.add_argument(arg)
    a = parser.parse_args()
    if a.cmd == "validate":
        validate()
    elif a.cmd == "status":
        status()
    elif a.cmd == "resume":
        entries = memory.verify(memory.folder(a.scope))
        print(memory.summary(entries[-1]))
    elif a.cmd in ("checkpoint", "rebuild"):
        event = {k: v for k, v in vars(a).items() if k not in ("cmd", "scope", "after")}
        print("Evento vigente", memory.write(a.scope, a.after, event or None))
    elif a.cmd == "new":
        print(sdd.create(a.scope, a.spec, a.task, a.title))
    else:
        query(a.cmd, a.term)


if __name__ == "__main__":
    try:
        main()
    except (
        OSError,
        ValueError,
        KeyError,
        TypeError,
        AttributeError,
        IndexError,
    ) as exc:
        sys.exit(f"Harness · confira os dados e arquivos: {exc}")
