# SPEC-120 — FEATURE-20 · LANÇAMENTOS EM LINGUAGEM NATURAL

```yaml
{
  "id": "SPEC-120",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "V0.7",
  "fontes": [
    "docs/features/FEATURE-20.md",
    "docs/contracts/COVERAGE.md",
    "docs/features/REVIEW.md",
    "docs/contracts/35-propostas.md",
    "docs/ux/17-esclarecimentos.md",
    "docs/features/PENDING.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ai",
    "security"
  ],
  "tarefas": {
    "TASK-0120": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "FEATURE-20",
    "Q13"
  ],
  "requisitos": {
    "FR-001": "Permitir seleção de propostas independentes.",
    "FR-002": "Q13 · Apresentar as operações em uma prévia consolidada. Permitir editar, desmarcar, cancelar ou confirmar um ou mais itens independentes. Solicitar esclarecimento sobre dados ambíguos. Manter operações ambíguas fora da confirmação até esclarecer os dados. Preservar as duas pontas de uma transferência como uma única operação. Exigir confirmação explícita das versões selecionadas, revalidar cada recurso no servidor e evitar duplicidades em reenvios.",
    "FR-003": "Respeitar os limites de leitura e execução da funcionalidade."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Pedir duas despesas e confirmar uma.",
      "esperado": "Somente a selecionada é gravada após validação do servidor."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Conferir o caso da questão 13 do refinamento funcional.",
      "esperado": "Na mesma conta em reais, selecionar despesas de R$ 150, R$ 80 e R$ 35 e uma receita de R$ 500. Conferir quatro operações e impacto líquido de +R$ 235. Desmarcar a receita e conferir três operações e impacto de −R$ 265."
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

Delimitar lançamentos em linguagem natural no catálogo. A entrega cobre o recorte do backlog vinculado.

## Fluxo e invariantes

Permitir seleção de propostas independentes. Pedir duas despesas e confirmar uma. Somente a selecionada é gravada após validação do servidor.

**Especificações complementares** · [SPEC-235](../contracts/SPEC-235.md) · [SPEC-417](../experience/SPEC-417.md)

### Pontos do catálogo para revisão

Conferir na fonte o alcance de cada item antes de detalhar novas operações.

- Interpretação de texto.
- Receitas, despesas e transferências.
- Interpretação de valores, moedas e datas.
- Identificação de contas e cartões.
- Múltiplos lançamentos em uma solicitação.
- Perguntas para esclarecer ambiguidades.
- Pré-visualização.
- Confirmação.
- Aprendizado com correções.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0120** — Conferir backend/src/finance/modules/intelligence e as superfícies autorizadas. Usar a matriz de cobertura para selecionar as PB, MD e UX do caso. Isolar operações com especificação incompleta antes de programar.

- **ai** — Usar fontes e perfis autorizados e respeitar cotas. Validar saídas no servidor. Sem provedor, manter o caminho manual. Uma proposta financeira só produz efeito após confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [FEATURE-20](../../features/FEATURE-20.md) · [COVERAGE](../../contracts/COVERAGE.md) · [REVIEW](../../features/REVIEW.md) · [35-propostas](../../contracts/35-propostas.md) · [17-esclarecimentos](../../ux/17-esclarecimentos.md) · [PENDING](../../features/PENDING.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
