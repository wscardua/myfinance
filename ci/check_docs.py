"""Validação do catálogo, dos ADRs e dos links locais do orgfin4u."""
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

docs = Path("docs")
files = [Path("README.md"), Path("AGENTS.md"), *docs.rglob("*.md"), *Path(".agents/skills").rglob("*.md")]
count = 0
errors = []
for file in files:
    for url in re.findall(r"\]\(([^)]+)\)", file.read_text(encoding="utf-8")):
        link = urlsplit(url)
        if link.scheme or not link.path:
            continue
        count += 1
        if not (file.parent / unquote(link.path)).exists():
            errors.append(f"{file}: {url}")

catalog = (docs / "features/INDEX.md").read_text()
for label, expected in {"[FEATURE ": 32, "· V1.0": 29, "· Fundamental": 18,
                        "· Diferencial inteligente": 11, "· Adiada": 3}.items():
    if catalog.count(label) != expected:
        errors.append(f"Catálogo divergente para {label}")

index = (docs / "adr/INDEX.md").read_text()
total = int(re.search(r"(\d+) ADRs consolidados", index)[1])
entries = re.findall(r"^- \[(ADR-\d+) .*?\]\((ADR-\d+).md\)", index, re.M)
expected_ids = [f"ADR-{n:03}" for n in range(1, total + 1)]
if entries != [(name, name) for name in expected_ids]:
    errors.append("Ordem, quantidade ou destinos dos ADRs divergentes")
if {p.stem for p in (docs / "adr").glob("ADR-*.md")} != set(expected_ids):
    errors.append("Arquivos de decisão divergentes do índice")
if errors:
    raise SystemExit("\n".join(errors))
print(f"{count} links locais, {total} ADRs e catálogo conferidos.")
