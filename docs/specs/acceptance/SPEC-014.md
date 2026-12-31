# SPEC-014 — Revisão da entrega V0.4

```yaml
{
  "id": "SPEC-014",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "V0.4",
  "fontes": [
    "docs/roadmap/REVIEW.md",
    "docs/architecture/GAPS.md",
    "docs/features/FEATURE-17.md",
    "docs/features/FEATURE-18.md",
    "docs/features/FEATURE-21.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "operations"
  ],
  "tarefas": {
    "TASK-0014": "planejada"
  },
  "pendencias": [],
  "decisoes": [],
  "requisitos": {
    "FR-001": "V0.4 · Reimportar o mesmo arquivo sem duplicar fatos. Permitir correções individuais. Proteger o processamento de conteúdo documental e validar sugestões no servidor.",
    "FR-002": "FEATURE-17 · Revisar importação por linha.",
    "FR-003": "FEATURE-18 · Conciliar por alocação.",
    "FR-004": "FEATURE-21 · Sugerir categorias por item.",
    "FR-005": "Não declarar aceite sem evidência."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Comparar os resultados reproduzíveis com o backlog da entrega.",
      "esperado": "Reimportar o mesmo arquivo sem duplicar fatos. Permitir correções individuais. Proteger o processamento de conteúdo documental e validar sugestões no servidor."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Reenviar o mesmo arquivo já confirmado.",
      "esperado": "Nenhum novo fato sem intenção independente."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Vincular 60 de um total de 100.",
      "esperado": "Só 60 ficam alocados, sem segunda movimentação."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Recusar rateio sugerido.",
      "esperado": "Sem alteração automática da compra."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Omitir um resultado obrigatório e repetir a revisão.",
      "esperado": "O relatório mantém a pendência identificada. Não liberar publicação."
    }
  }
}
```

## Objetivo e limites

Revisar o incremento V0.4 após a entrega anterior. O aceite documental não comprova o resultado funcional.

## Fluxo e invariantes

Conferir individualmente as funcionalidades e verificações transversais relacionadas.

[SPEC-117](../financial/SPEC-117.md) · [SPEC-118](../financial/SPEC-118.md) · [SPEC-121](../intelligence/SPEC-121.md) · [SPEC-061](SPEC-061.md) · [SPEC-065](SPEC-065.md) · [SPEC-066](SPEC-066.md)

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0014** — Consolidar os resultados por revisão de CT em relatório local. Separar bloqueios, observações de carga e decisões pendentes do proprietário.

- **operations** — Usar apenas ambiente local, sem publicar. Registrar saída, falhas e recuperação sem segredos ou conteúdo privado. Encerrar os processos criados pelo ensaio.

Fontes · [REVIEW](../../roadmap/REVIEW.md) · [GAPS](../../architecture/GAPS.md) · [FEATURE-17](../../features/FEATURE-17.md) · [FEATURE-18](../../features/FEATURE-18.md) · [FEATURE-21](../../features/FEATURE-21.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
