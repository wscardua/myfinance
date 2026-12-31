# SPEC-690 — MFA adiado e controles vigentes

```yaml
{
  "id": "SPEC-690",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Futuro",
  "fontes": [
    "docs/adr/ADR-190.md",
    "docs/architecture/ARQ-10-security.md",
    "docs/adr/ADR-191.md",
    "docs/adr/ADR-192.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [],
  "tarefas": {
    "TASK-0690": "bloqueada"
  },
  "pendencias": [
    "Fora da V1.0. Sem autorização de implementação."
  ],
  "decisoes": [
    "ADR-190",
    "ADR-191",
    "ADR-192"
  ],
  "requisitos": {
    "FR-001": "ADR-190 · Preservar o desenho futuro do MFA por tipo de acesso. ADR-192 adia a ativação.",
    "FR-002": "ADR-191 · Preservar a relação futura de ações sensíveis sem habilitar MFA.",
    "FR-003": "ADR-192 · Manter MFA integralmente fora da V1.0, inclusive na administração."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Conferir o limite vigente de ADR-190.",
      "esperado": "Na V1.0 nenhuma tela ou sessão exige inscrição no MFA."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Conferir o limite vigente de ADR-191.",
      "esperado": "A ação sensível mantém autorização e confirmação sem desafio de segundo fator na V1.0."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Conferir o limite vigente de ADR-192.",
      "esperado": "Verificar manutenção de autenticação, autorização por recurso, confirmação e auditoria sem ativar MFA."
    }
  },
  "arquiteturas": [
    "ARQ-10.17",
    "ARQ-10.18",
    "ARQ-10.19"
  ]
}
```

## Objetivo e limites

Verificar as decisões de mfa adiado e controles vigentes. Preservar apenas a fronteira da V1.0. Qualquer implementação futura depende de retomada explícita.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.



## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0690** — Revisar a delimitação do backlog. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.


Fontes · [ADR-190](../../adr/ADR-190.md) · [ARQ-10-security](../../architecture/ARQ-10-security.md) · [ADR-191](../../adr/ADR-191.md) · [ADR-192](../../adr/ADR-192.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
