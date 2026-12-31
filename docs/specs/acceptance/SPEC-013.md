# SPEC-013 — Revisão da entrega V0.3

```yaml
{
  "id": "SPEC-013",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "V0.3",
  "fontes": [
    "docs/roadmap/REVIEW.md",
    "docs/architecture/GAPS.md",
    "docs/features/FEATURE-07.md",
    "docs/features/FEATURE-08.md",
    "docs/features/FEATURE-09.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "operations"
  ],
  "tarefas": {
    "TASK-0013": "planejada"
  },
  "pendencias": [],
  "decisoes": [],
  "requisitos": {
    "FR-001": "V0.3 · Uma baixa parcial reduz apenas o residual. Conciliar fatura sem duplicar a despesa. Antes da V0.4, verificar cotas, privacidade, versões dos modelos, custos e indisponibilidade do provedor.",
    "FR-002": "FEATURE-07 · Ocorrências têm identidade estável.",
    "FR-003": "FEATURE-08 · Separar compromisso e liquidação.",
    "FR-004": "FEATURE-09 · Conciliar fatura sem repetir consumo.",
    "FR-005": "Não declarar aceite sem evidência."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Comparar os resultados reproduzíveis com o backlog da entrega.",
      "esperado": "Uma baixa parcial reduz apenas o residual. Conciliar fatura sem duplicar a despesa. Antes da V0.4, verificar cotas, privacidade, versões dos modelos, custos e indisponibilidade do provedor."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Deslocar vencimento de domingo para segunda e regenerar a janela.",
      "esperado": "A mesma ocorrência é preservada sem duplicação."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Pagar 40 de 100 BRL.",
      "esperado": "Residual de 60 e saída efetiva de 40."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Pagar fatura com compra já registrada.",
      "esperado": "A baixa não gera outra despesa de compra."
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

Revisar o incremento V0.3 após a entrega anterior. O aceite documental não comprova o resultado funcional.

## Fluxo e invariantes

Conferir individualmente as funcionalidades e verificações transversais relacionadas.

[SPEC-107](../financial/SPEC-107.md) · [SPEC-108](../financial/SPEC-108.md) · [SPEC-109](../financial/SPEC-109.md) · [SPEC-061](SPEC-061.md) · [SPEC-062](SPEC-062.md) · [SPEC-064](SPEC-064.md) · [SPEC-066](SPEC-066.md) · [SPEC-071](SPEC-071.md) · [SPEC-075](SPEC-075.md)

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0013** — Consolidar os resultados por revisão de CT em relatório local. Separar bloqueios, observações de carga e decisões pendentes do proprietário.

- **operations** — Usar apenas ambiente local, sem publicar. Registrar saída, falhas e recuperação sem segredos ou conteúdo privado. Encerrar os processos criados pelo ensaio.

Fontes · [REVIEW](../../roadmap/REVIEW.md) · [GAPS](../../architecture/GAPS.md) · [FEATURE-07](../../features/FEATURE-07.md) · [FEATURE-08](../../features/FEATURE-08.md) · [FEATURE-09](../../features/FEATURE-09.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
