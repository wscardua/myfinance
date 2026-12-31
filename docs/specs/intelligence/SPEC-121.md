# SPEC-121 — FEATURE-21 · CLASSIFICAÇÃO INTELIGENTE

```yaml
{
  "id": "SPEC-121",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "V0.4",
  "fontes": [
    "docs/features/FEATURE-21.md",
    "docs/contracts/COVERAGE.md",
    "docs/features/REVIEW.md",
    "docs/adr/ADR-046.md",
    "docs/adr/ADR-091.md",
    "docs/adr/ADR-092.md",
    "docs/adr/ADR-093.md",
    "docs/adr/ADR-096.md",
    "docs/adr/ADR-097.md",
    "docs/features/FEATURE-06.md",
    "docs/features/FEATURE-19.md",
    "docs/contracts/26-classificacao.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ai",
    "security"
  ],
  "tarefas": {
    "TASK-0121": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "FEATURE-21"
  ],
  "requisitos": {
    "FR-001": "Sugerir categorias por item.",
    "FR-002": "Respeitar os limites de leitura e execução da funcionalidade."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Recusar rateio sugerido.",
      "esperado": "Sem alteração automática da compra."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Repetir o fluxo com a sessão encerrada antes da ação.",
      "esperado": "Sem nova leitura privada, alteração confirmada ou efeito derivado autorizado pela sessão anterior."
    }
  }
}
```

## Objetivo e limites

Delimitar classificação inteligente no catálogo. A entrega cobre o recorte do backlog vinculado.

## Fluxo e invariantes

Sugerir categorias por item. Recusar rateio sugerido. Sem alteração automática da compra.

**Especificações complementares** · [SPEC-226](../contracts/SPEC-226.md)

### Pontos do catálogo para revisão

Conferir na fonte o alcance de cada item antes de detalhar novas operações.

- Categorias e subcategorias.
- Classificação baseada em regras aprendidas.
- Identificação de categorias inexistentes.
- Revisão de incertezas.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0121** — Conferir backend/src/finance/modules/intelligence e as superfícies autorizadas. Usar a matriz de cobertura para selecionar as PB, MD e UX do caso. Isolar operações com especificação incompleta antes de programar.

- **ai** — Usar fontes e perfis autorizados e respeitar cotas. Validar saídas no servidor. Sem provedor, manter o caminho manual. Uma proposta financeira só produz efeito após confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [FEATURE-21](../../features/FEATURE-21.md) · [COVERAGE](../../contracts/COVERAGE.md) · [REVIEW](../../features/REVIEW.md) · [ADR-046](../../adr/ADR-046.md) · [ADR-091](../../adr/ADR-091.md) · [ADR-092](../../adr/ADR-092.md) · [ADR-093](../../adr/ADR-093.md) · [ADR-096](../../adr/ADR-096.md) · [ADR-097](../../adr/ADR-097.md) · [FEATURE-06](../../features/FEATURE-06.md) · [FEATURE-19](../../features/FEATURE-19.md) · [26-classificacao](../../contracts/26-classificacao.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
