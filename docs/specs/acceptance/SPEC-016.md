# SPEC-016 — Revisão da entrega V0.6

```yaml
{
  "id": "SPEC-016",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "V0.6",
  "fontes": [
    "docs/roadmap/REVIEW.md",
    "docs/architecture/GAPS.md",
    "docs/features/FEATURE-12.md",
    "docs/features/FEATURE-13.md",
    "docs/features/FEATURE-14.md",
    "docs/features/FEATURE-15.md",
    "docs/features/FEATURE-16.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "operations"
  ],
  "tarefas": {
    "TASK-0016": "planejada"
  },
  "pendencias": [],
  "decisoes": [],
  "requisitos": {
    "FR-001": "V0.6 · Testar permissões por plano, mudança de limite, reservas e hipóteses salvas. Simular não altera caixa. Concluir projeto preserva compromissos.",
    "FR-002": "FEATURE-12 · Renovar orçamento por categoria.",
    "FR-003": "FEATURE-13 · Distinguir previsão de caixa realizado.",
    "FR-004": "FEATURE-14 · Manter reserva de meta distinta de despesa.",
    "FR-005": "FEATURE-15 · Permitir concluir atividades com pendências visíveis.",
    "FR-006": "FEATURE-16 · Comparar hipóteses sem efetivar.",
    "FR-007": "Não declarar aceite sem evidência."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Comparar os resultados reproduzíveis com o backlog da entrega.",
      "esperado": "Testar permissões por plano, mudança de limite, reservas e hipóteses salvas. Simular não altera caixa. Concluir projeto preserva compromissos."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Deixar 30 de 100 sem uso com acúmulo desligado.",
      "esperado": "Próximo limite de 100 sem transportar a sobra."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Projetar saída vencida sem nova data.",
      "esperado": "A saída afeta o primeiro dia projetado sem liquidação."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Vincular uma meta a projeto já orçado.",
      "esperado": "Valor reservado e valor executado aparecem separados."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Concluir projeto com conta em aberto.",
      "esperado": "Compromisso continua exigível."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Salvar cenário parcelado.",
      "esperado": "Nenhuma partida ou baixa, mesmo ao reabrir."
    },
    "CT-007": {
      "rev": 1,
      "cobre": [
        "FR-007"
      ],
      "acao": "Omitir um resultado obrigatório e repetir a revisão.",
      "esperado": "O relatório mantém a pendência identificada. Não liberar publicação."
    }
  }
}
```

## Objetivo e limites

Revisar o incremento V0.6 após a entrega anterior. O aceite documental não comprova o resultado funcional.

## Fluxo e invariantes

Conferir individualmente as funcionalidades e verificações transversais relacionadas.

[SPEC-112](../planning/SPEC-112.md) · [SPEC-113](../planning/SPEC-113.md) · [SPEC-114](../planning/SPEC-114.md) · [SPEC-115](../planning/SPEC-115.md) · [SPEC-116](../planning/SPEC-116.md) · [SPEC-063](SPEC-063.md) · [SPEC-067](SPEC-067.md)

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0016** — Consolidar os resultados por revisão de CT em relatório local. Separar bloqueios, observações de carga e decisões pendentes do proprietário.

- **operations** — Usar apenas ambiente local, sem publicar. Registrar saída, falhas e recuperação sem segredos ou conteúdo privado. Encerrar os processos criados pelo ensaio.

Fontes · [REVIEW](../../roadmap/REVIEW.md) · [GAPS](../../architecture/GAPS.md) · [FEATURE-12](../../features/FEATURE-12.md) · [FEATURE-13](../../features/FEATURE-13.md) · [FEATURE-14](../../features/FEATURE-14.md) · [FEATURE-15](../../features/FEATURE-15.md) · [FEATURE-16](../../features/FEATURE-16.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
