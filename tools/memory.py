"""Diário por escopo. O último evento é também a fonte do resumo de retomada."""

import json
import os
import re
import tempfile
from datetime import datetime
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def folder(scope):
    require(re.fullmatch("[a-z][a-z0-9-]*", scope), "Escopo inválido")
    root = Path("docs")
    path = {"global": root / "development", "integration": root / "integration"}.get(
        scope, root / "specs" / scope
    )
    require(path.resolve().is_relative_to(root.resolve()), "Diretório fora de docs")
    return path


def events(path):
    log = path / "MEMORY-LOG.md"
    if not log.exists():
        return []
    entries = []
    ids = set()
    lines = log.read_text().splitlines()
    require(
        lines and lines[0] == "# Eventos de desenvolvimento", f"Log inválido em {path}"
    )
    for line in lines[1:]:
        if not line:
            continue
        require(line.startswith("    {"), f"Evento inválido em {path}")
        e = json.loads(line)
        check_event(e)
        datetime.fromisoformat(e["hora"])
        require(
            e["id"] not in ids and e["anterior"] == last(entries),
            f"Cadeia de eventos inválida em {path}",
        )
        entries.append(e)
        ids.add(e["id"])
    return entries


def last(entries):
    return entries[-1]["id"] if entries else "inicio"


def check_event(e):
    require(
        re.fullmatch(r"[a-zA-Z0-9_-]{1,80}", e["id"]) and e["id"] != "inicio",
        "ID inválido",
    )
    for field in ("referencia", "feito", "validacao", "pendente", "proxima"):
        value = e[field]
        require(
            isinstance(value, str)
            and value.strip()
            and len(value) <= 500
            and len(value.splitlines()) == 1,
            f"{field} deve ter uma linha de até 500 caracteres",
        )
    require(
        e["feito"].strip().casefold() != e["proxima"].strip().casefold(),
        "Próxima ação repete a conclusão",
    )


def summary(e):
    return f"""# Retomada · {e["referencia"]}

{e["hora"]} · Evento `{e["id"]}` · [Histórico](MEMORY-LOG.md)

**Último avanço** — {e["feito"]}

**Validação** — {e["validacao"]}

**Pendências** — {e["pendente"]}

**Próxima ação** — {e["proxima"]}
"""


def verify(path):
    entries = events(path)
    target = path / "MEMORY.md"
    require(
        entries and target.is_file() and target.read_text() == summary(entries[-1]),
        f"Retomada divergente em {path}. Confira o log antes de usar rebuild.",
    )
    return entries


def replace(path, text):
    with tempfile.NamedTemporaryFile("w", dir=path.parent, delete=False) as tmp:
        tmp.write(text)
        tmp.flush()
        os.fsync(tmp.fileno())
    try:
        os.replace(tmp.name, path)
    finally:
        Path(tmp.name).unlink(missing_ok=True)


def write(scope, after, event=None):
    import fcntl

    path = folder(scope)
    if event:
        check_event(event)
        event = dict(event, anterior=after)
        if after == "inicio":
            path.mkdir(parents=True, exist_ok=True)
    fd = os.open(path, os.O_RDONLY)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        entries = events(path)
        head = last(entries)
        if event:
            for old in entries:
                if old["id"] == event["id"]:
                    require(
                        all(old[k] == v for k, v in event.items()),
                        "ID reutilizado com conteúdo diferente",
                    )
                    verify(path)
                    return head
            require(after == head, f"Conflito. Releia o escopo {scope}, atual é {head}")
            if entries:
                verify(path)
            else:
                require(
                    not (path / "MEMORY.md").exists(),
                    "Resumo sem log. Reconcilie primeiro.",
                )
            event["hora"] = datetime.now().astimezone().isoformat(timespec="seconds")
            log = path / "MEMORY-LOG.md"
            previous = log.read_text() if entries else "# Eventos de desenvolvimento\n"
            replace(
                log, previous + "\n    " + json.dumps(event, ensure_ascii=False) + "\n"
            )
            entries.append(event)
        else:
            require(
                entries and after == head,
                "Confira o identificador do último evento antes de reconstruir",
            )
        replace(path / "MEMORY.md", summary(entries[-1]))
        return last(entries)
    finally:
        os.close(fd)
