# SPEC-112 — FEATURE-12 · ORÇAMENTO FINANCEIRO

```yaml
{
  "id": "SPEC-112",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "V0.6",
  "fontes": [
    "docs/features/FEATURE-12.md",
    "docs/contracts/COVERAGE.md",
    "docs/features/REVIEW.md",
    "docs/adr/ADR-045.md",
    "docs/data-model/12-planejamento.md",
    "docs/contracts/32-rateios.md",
    "docs/ux/12-orcamento.md",
    "docs/ux/32-alertas-planejamento.md",
    "docs/ux/44-orcamentos-recorrentes.md",
    "docs/features/PENDING.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "security",
    "financial"
  ],
  "tarefas": {
    "TASK-0112": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "FEATURE-12",
    "Q09"
  ],
  "requisitos": {
    "FR-001": "Renovar orçamento por categoria.",
    "FR-002": "Q09 · Desativar o acúmulo por padrão. Permitir ativá-lo por categoria em orçamentos recorrentes. Para as categorias habilitadas, levar apenas a margem positiva para o período seguinte. Apurar a margem pelas despesas reconhecidas por competência. Mostrar separadamente limite base, margem trazida e limite disponível. Manter excessos visíveis no período de origem. O acúmulo altera apenas o planejamento, sem criar saldo, reserva ou entrada de caixa, conforme o ADR-045.",
    "FR-003": "Respeitar os limites de leitura e execução da funcionalidade."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Deixar 30 de 100 sem uso com acúmulo desligado.",
      "esperado": "Próximo limite de 100 sem transportar a sobra."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Conferir o caso da questão 9 do refinamento funcional.",
      "esperado": "Com limite base de R$ 500 e despesas de R$ 350 em janeiro, fevereiro começa com R$ 650 se o acúmulo estiver ativo e com R$ 500 se estiver desativado."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Repetir o fluxo com a sessão encerrada antes da ação.",
      "esperado": "Sem nova leitura privada, alteração confirmada ou efeito derivado autorizado pela sessão anterior."
    }
  }
}
```

## Objetivo e limites

Delimitar orçamento financeiro no catálogo. A entrega cobre o recorte do backlog vinculado.

## Fluxo e invariantes

Renovar orçamento por categoria. Deixar 30 de 100 sem uso com acúmulo desligado. Próximo limite de 100 sem transportar a sobra.

**Especificações complementares** · [SPEC-312](../database/SPEC-312.md) · [SPEC-232](../contracts/SPEC-232.md) · [SPEC-412](../experience/SPEC-412.md) · [SPEC-432](../experience/SPEC-432.md) · [SPEC-444](../experience/SPEC-444.md)

### Pontos do catálogo para revisão

Conferir na fonte o alcance de cada item antes de detalhar novas operações.

- Orçamento mensal, anual e personalizado.
- Limites por categoria e subcategoria.
- Planejado versus realizado.
- Orçamentos recorrentes.
- Distribuição de recursos.
- Alertas de excesso.
- Sugestões baseadas no histórico individual.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0112** — Conferir backend/src/finance/modules/planning e as superfícies autorizadas. Usar a matriz de cobertura para selecionar as PB, MD e UX do caso. Isolar operações com especificação incompleta antes de programar.

- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.
- **financial** — Financial usa decimal exato e moeda explícita. Compare o saldo com as partidas por moeda e data de efeito. Reenvio da intenção não duplica efeitos. Preserve liquidações e separe projeções.

Fontes · [FEATURE-12](../../features/FEATURE-12.md) · [COVERAGE](../../contracts/COVERAGE.md) · [REVIEW](../../features/REVIEW.md) · [ADR-045](../../adr/ADR-045.md) · [12-planejamento](../../data-model/12-planejamento.md) · [32-rateios](../../contracts/32-rateios.md) · [12-orcamento](../../ux/12-orcamento.md) · [32-alertas-planejamento](../../ux/32-alertas-planejamento.md) · [44-orcamentos-recorrentes](../../ux/44-orcamentos-recorrentes.md) · [PENDING](../../features/PENDING.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
