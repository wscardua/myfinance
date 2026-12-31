# SPEC-126 — FEATURE-26 · PERSONALIZAÇÃO E APRENDIZADO CONTÍNUO

```yaml
{
  "id": "SPEC-126",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "V0.7",
  "fontes": [
    "docs/features/FEATURE-26.md",
    "docs/contracts/COVERAGE.md",
    "docs/features/REVIEW.md",
    "docs/adr/ADR-077.md",
    "docs/adr/ADR-078.md",
    "docs/adr/ADR-091.md",
    "docs/adr/ADR-092.md",
    "docs/adr/ADR-093.md",
    "docs/adr/ADR-094.md",
    "docs/adr/ADR-095.md",
    "docs/adr/ADR-096.md",
    "docs/adr/ADR-097.md",
    "docs/adr/ADR-098.md",
    "docs/adr/ADR-099.md",
    "docs/adr/ADR-100.md",
    "docs/adr/ADR-101.md",
    "docs/adr/ADR-102.md",
    "docs/adr/ADR-103.md",
    "docs/adr/ADR-104.md",
    "docs/adr/ADR-105.md",
    "docs/adr/ADR-106.md",
    "docs/adr/ADR-107.md",
    "docs/adr/ADR-108.md",
    "docs/adr/ADR-109.md",
    "docs/adr/ADR-110.md",
    "docs/adr/ADR-111.md",
    "docs/adr/ADR-112.md",
    "docs/adr/ADR-113.md",
    "docs/architecture/ARQ-07-memory.md",
    "docs/data-model/15-memorias.md",
    "docs/contracts/36-aprendizado.md",
    "docs/ux/18-personalizacao.md",
    "docs/ux/40-memorias.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ai",
    "security"
  ],
  "tarefas": {
    "TASK-0126": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "FEATURE-26"
  ],
  "requisitos": {
    "FR-001": "Permitir suspender aprendizado pessoal.",
    "FR-002": "Respeitar os limites de leitura e execução da funcionalidade."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Retomar após compras no período suspenso.",
      "esperado": "Compras excluídas não treinam novos padrões retroativamente."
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

Delimitar personalização e aprendizado contínuo no catálogo. A entrega cobre o recorte do backlog vinculado.

## Fluxo e invariantes

Permitir suspender aprendizado pessoal. Retomar após compras no período suspenso. Compras excluídas não treinam novos padrões retroativamente.

**Especificações complementares** · [SPEC-315](../database/SPEC-315.md) · [SPEC-236](../contracts/SPEC-236.md) · [SPEC-418](../experience/SPEC-418.md) · [SPEC-440](../experience/SPEC-440.md)

### Pontos do catálogo para revisão

Conferir na fonte o alcance de cada item antes de detalhar novas operações.

- Hábitos.
- Prioridades.
- Objetivos.
- Histórico de decisões.
- Recomendações aceitas ou rejeitadas.
- Aprendizado com correções.
- Adaptação da comunicação.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0126** — Conferir backend/src/finance/modules/intelligence e as superfícies autorizadas. Usar a matriz de cobertura para selecionar as PB, MD e UX do caso. Isolar operações com especificação incompleta antes de programar.

- **ai** — Usar fontes e perfis autorizados e respeitar cotas. Validar saídas no servidor. Sem provedor, manter o caminho manual. Uma proposta financeira só produz efeito após confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [FEATURE-26](../../features/FEATURE-26.md) · [COVERAGE](../../contracts/COVERAGE.md) · [REVIEW](../../features/REVIEW.md) · [ADR-077](../../adr/ADR-077.md) · [ADR-078](../../adr/ADR-078.md) · [ADR-091](../../adr/ADR-091.md) · [ADR-092](../../adr/ADR-092.md) · [ADR-093](../../adr/ADR-093.md) · [ADR-094](../../adr/ADR-094.md) · [ADR-095](../../adr/ADR-095.md) · [ADR-096](../../adr/ADR-096.md) · [ADR-097](../../adr/ADR-097.md) · [ADR-098](../../adr/ADR-098.md) · [ADR-099](../../adr/ADR-099.md) · [ADR-100](../../adr/ADR-100.md) · [ADR-101](../../adr/ADR-101.md) · [ADR-102](../../adr/ADR-102.md) · [ADR-103](../../adr/ADR-103.md) · [ADR-104](../../adr/ADR-104.md) · [ADR-105](../../adr/ADR-105.md) · [ADR-106](../../adr/ADR-106.md) · [ADR-107](../../adr/ADR-107.md) · [ADR-108](../../adr/ADR-108.md) · [ADR-109](../../adr/ADR-109.md) · [ADR-110](../../adr/ADR-110.md) · [ADR-111](../../adr/ADR-111.md) · [ADR-112](../../adr/ADR-112.md) · [ADR-113](../../adr/ADR-113.md) · [ARQ-07-memory](../../architecture/ARQ-07-memory.md) · [15-memorias](../../data-model/15-memorias.md) · [36-aprendizado](../../contracts/36-aprendizado.md) · [18-personalizacao](../../ux/18-personalizacao.md) · [40-memorias](../../ux/40-memorias.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
