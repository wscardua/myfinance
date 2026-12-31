# SPEC-103 — FEATURE-03 · RECEITAS E DESPESAS

```yaml
{
  "id": "SPEC-103",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "V0.2",
  "fontes": [
    "docs/features/FEATURE-03.md",
    "docs/contracts/COVERAGE.md",
    "docs/features/REVIEW.md",
    "docs/adr/ADR-108.md",
    "docs/adr/ADR-109.md",
    "docs/adr/ADR-110.md",
    "docs/adr/ADR-261.md",
    "docs/adr/ADR-262.md",
    "docs/adr/ADR-263.md",
    "docs/adr/ADR-264.md",
    "docs/adr/ADR-268.md",
    "docs/adr/ADR-269.md",
    "docs/adr/ADR-270.md",
    "docs/adr/ADR-271.md",
    "docs/adr/ADR-350.md",
    "docs/adr/ADR-351.md",
    "docs/features/FEATURE-06.md",
    "docs/features/FEATURE-19.md",
    "docs/contracts/06-operacoes.md",
    "docs/contracts/23-cadastros.md",
    "docs/contracts/36-aprendizado.md",
    "docs/ux/01-area-de-trabalho.md",
    "docs/ux/38-cadastros.md",
    "docs/features/PENDING.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [
    "REL-003",
    "REL-004"
  ],
  "extensoes": [
    "financial",
    "database",
    "security"
  ],
  "tarefas": {
    "TASK-0103": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "FEATURE-03",
    "Q05"
  ],
  "requisitos": {
    "FR-001": "Permitir registro manual sem categoria ou fornecedor.",
    "FR-002": "Q05 · Permitir salvar sem categoria e identificar o lançamento como “A classificar”. Oferecer filtro e classificação posterior individual ou em lote. Preservar a natureza de receita ou despesa e a situação de previsto ou realizado. Incluir o valor uma única vez nos totais correspondentes. Classificar depois não cria outra movimentação nem altera o valor liquidado. Preservar as regras de autorização, histórico e confirmação de propostas da IA.",
    "FR-003": "Respeitar os limites de leitura e execução da funcionalidade."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Reclassificar despesa paga de 50 BRL.",
      "esperado": "Sai de A classificar sem uma segunda saída."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Conferir o caso da questão 5 do refinamento funcional.",
      "esperado": "Registrar uma despesa realizada de R$ 80 sem categoria. Conferir o valor em “A classificar” e no total realizado. Ao classificá-la como Transporte, retirar R$ 80 do grupo anterior e atribuir R$ 80 a Transporte, mantendo o total e o saldo."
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

Delimitar receitas e despesas no catálogo. Na V0.1, começar por SPEC-008. Esta ficha verifica o conjunto da funcionalidade.

## Fluxo e invariantes

Permitir registro manual sem categoria ou fornecedor. Reclassificar despesa paga de 50 BRL. Sai de A classificar sem uma segunda saída.

**Especificações complementares** · [SPEC-206](../contracts/SPEC-206.md) · [SPEC-223](../contracts/SPEC-223.md) · [SPEC-236](../contracts/SPEC-236.md) · [SPEC-401](../experience/SPEC-401.md) · [SPEC-438](../experience/SPEC-438.md)

### Pontos do catálogo para revisão

Conferir na fonte o alcance de cada item antes de detalhar novas operações.

- Lançamentos previstos e realizados.
- Categorias e subcategorias.
- Fornecedores.
- Tags.
- Observações.
- Anexação de documentos.
- Data de competência.
- Data de vencimento.
- Data de efetivação.
- Pagamentos parciais.
- Estornos.
- Ajustes.
- Histórico de alterações.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0103** — Conferir backend/src/finance/modules/financial e as superfícies autorizadas. Usar a matriz de cobertura para selecionar as PB, MD e UX do caso. Isolar operações com especificação incompleta antes de programar.

- **financial** — Financial usa decimal exato e moeda explícita. Compare o saldo com as partidas por moeda e data de efeito. Reenvio da intenção não duplica efeitos. Preserve liquidações e separe projeções.
- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [FEATURE-03](../../features/FEATURE-03.md) · [COVERAGE](../../contracts/COVERAGE.md) · [REVIEW](../../features/REVIEW.md) · [ADR-108](../../adr/ADR-108.md) · [ADR-109](../../adr/ADR-109.md) · [ADR-110](../../adr/ADR-110.md) · [ADR-261](../../adr/ADR-261.md) · [ADR-262](../../adr/ADR-262.md) · [ADR-263](../../adr/ADR-263.md) · [ADR-264](../../adr/ADR-264.md) · [ADR-268](../../adr/ADR-268.md) · [ADR-269](../../adr/ADR-269.md) · [ADR-270](../../adr/ADR-270.md) · [ADR-271](../../adr/ADR-271.md) · [ADR-350](../../adr/ADR-350.md) · [ADR-351](../../adr/ADR-351.md) · [FEATURE-06](../../features/FEATURE-06.md) · [FEATURE-19](../../features/FEATURE-19.md) · [06-operacoes](../../contracts/06-operacoes.md) · [23-cadastros](../../contracts/23-cadastros.md) · [36-aprendizado](../../contracts/36-aprendizado.md) · [01-area-de-trabalho](../../ux/01-area-de-trabalho.md) · [38-cadastros](../../ux/38-cadastros.md) · [PENDING](../../features/PENDING.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
