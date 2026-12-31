# SPEC-111 — FEATURE-11 · INVESTIMENTOS

```yaml
{
  "id": "SPEC-111",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Futuro",
  "fontes": [
    "docs/features/FEATURE-11.md",
    "docs/contracts/COVERAGE.md",
    "docs/features/REVIEW.md",
    "docs/adr/ADR-047.md",
    "docs/features/FEATURE-32.md",
    "docs/roadmap/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [],
  "tarefas": {
    "TASK-0111": "bloqueada"
  },
  "pendencias": [
    "Funcionalidade adiada pelo proprietário."
  ],
  "decisoes": [
    "FEATURE-11"
  ],
  "requisitos": {
    "FR-001": "Adiar a gestão especializada de investimentos."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Revisar o catálogo de V1.0.",
      "esperado": "Nenhum módulo de investimentos é exigido para operar contas."
    }
  }
}
```

## Objetivo e limites

Delimitar investimentos no catálogo. A entrega cobre o recorte do backlog vinculado.

## Fluxo e invariantes

Adiar a gestão especializada de investimentos. Revisar o catálogo de V1.0. Nenhum módulo de investimentos é exigido para operar contas.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0111** — Conferir as exclusões do roadmap sem criar componentes.


Fontes · [FEATURE-11](../../features/FEATURE-11.md) · [COVERAGE](../../contracts/COVERAGE.md) · [REVIEW](../../features/REVIEW.md) · [ADR-047](../../adr/ADR-047.md) · [FEATURE-32](../../features/FEATURE-32.md) · [REVIEW](../../roadmap/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
