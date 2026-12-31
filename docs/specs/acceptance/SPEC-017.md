# SPEC-017 — Revisão da entrega V0.7

```yaml
{
  "id": "SPEC-017",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "V0.7",
  "fontes": [
    "docs/roadmap/REVIEW.md",
    "docs/architecture/GAPS.md",
    "docs/features/FEATURE-20.md",
    "docs/features/FEATURE-22.md",
    "docs/features/FEATURE-26.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "operations"
  ],
  "tarefas": {
    "TASK-0017": "planejada"
  },
  "pendencias": [],
  "decisoes": [],
  "requisitos": {
    "FR-001": "V0.7 · Rever propostas dependentes na configuração. Bloquear alteração financeira sem confirmação. Verificar guardrails, descarte de memória e avaliação de respostas exclusiva do administrador geral.",
    "FR-002": "FEATURE-20 · Permitir seleção de propostas independentes.",
    "FR-003": "FEATURE-22 · Pedir esclarecimento quando houver ambiguidade.",
    "FR-004": "FEATURE-26 · Permitir suspender aprendizado pessoal.",
    "FR-005": "Não declarar aceite sem evidência."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Comparar os resultados reproduzíveis com o backlog da entrega.",
      "esperado": "Rever propostas dependentes na configuração. Bloquear alteração financeira sem confirmação. Verificar guardrails, descarte de memória e avaliação de respostas exclusiva do administrador geral."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Pedir duas despesas e confirmar uma.",
      "esperado": "Somente a selecionada é gravada após validação do servidor."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Solicitar despesa com duas contas possíveis.",
      "esperado": "Escolha e prévia antecedem qualquer lançamento."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Retomar após compras no período suspenso.",
      "esperado": "Compras excluídas não treinam novos padrões retroativamente."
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

Revisar o incremento V0.7 após a entrega anterior. O aceite documental não comprova o resultado funcional.

## Fluxo e invariantes

Conferir individualmente as funcionalidades e verificações transversais relacionadas.

[SPEC-120](../intelligence/SPEC-120.md) · [SPEC-122](../intelligence/SPEC-122.md) · [SPEC-126](../intelligence/SPEC-126.md) · [SPEC-061](SPEC-061.md) · [SPEC-063](SPEC-063.md) · [SPEC-066](SPEC-066.md) · [SPEC-071](SPEC-071.md)

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0017** — Consolidar os resultados por revisão de CT em relatório local. Separar bloqueios, observações de carga e decisões pendentes do proprietário.

- **operations** — Usar apenas ambiente local, sem publicar. Registrar saída, falhas e recuperação sem segredos ou conteúdo privado. Encerrar os processos criados pelo ensaio.

Fontes · [REVIEW](../../roadmap/REVIEW.md) · [GAPS](../../architecture/GAPS.md) · [FEATURE-20](../../features/FEATURE-20.md) · [FEATURE-22](../../features/FEATURE-22.md) · [FEATURE-26](../../features/FEATURE-26.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
