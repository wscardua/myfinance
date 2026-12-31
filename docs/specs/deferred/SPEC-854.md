# SPEC-854 — Planejamento móvel adiado

```yaml
{
  "id": "SPEC-854",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Futuro",
  "fontes": [
    "docs/adr/ADR-354.md",
    "docs/architecture/ARQ-11-clients.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [],
  "tarefas": {
    "TASK-0854": "bloqueada"
  },
  "pendencias": [
    "Fora da V1.0. Sem autorização de implementação."
  ],
  "decisoes": [
    "ADR-354"
  ],
  "requisitos": {
    "FR-001": "ADR-354 · Adiar a escolha da tecnologia móvel."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Conferir o limite vigente de ADR-354.",
      "esperado": "Desktop e portal continuam independentes de Flutter ou Dart. Não gerar cliente móvel nesta entrega."
    }
  },
  "arquiteturas": [
    "ARQ-11.119"
  ]
}
```

## Objetivo e limites

Verificar as decisões de planejamento móvel adiado. Preservar apenas a fronteira da V1.0. Qualquer implementação futura depende de retomada explícita.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.



## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0854** — Revisar a delimitação do backlog. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.


Fontes · [ADR-354](../../adr/ADR-354.md) · [ARQ-11-clients](../../architecture/ARQ-11-clients.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
