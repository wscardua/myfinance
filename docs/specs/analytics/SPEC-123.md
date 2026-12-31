# SPEC-123 — FEATURE-23 · ANÁLISE COMPORTAMENTAL

```yaml
{
  "id": "SPEC-123",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "V0.8",
  "fontes": [
    "docs/features/FEATURE-23.md",
    "docs/contracts/COVERAGE.md",
    "docs/features/REVIEW.md",
    "docs/adr/ADR-105.md",
    "docs/adr/ADR-108.md",
    "docs/adr/ADR-110.md",
    "docs/adr/ADR-111.md",
    "docs/adr/ADR-112.md",
    "docs/adr/ADR-113.md",
    "docs/contracts/36-aprendizado.md",
    "docs/contracts/37-alertas.md",
    "docs/ux/41-gastos-incomuns.md",
    "docs/features/PENDING.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "security"
  ],
  "tarefas": {
    "TASK-0123": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "FEATURE-23",
    "Q15"
  ],
  "requisitos": {
    "FR-001": "Entregar resumo somente por opção pessoal.",
    "FR-002": "Q15 · Permitir que cada usuário ative, altere a frequência ou desative o resumo automático no aplicativo para cada espaço. Oferecer periodicidade semanal ou mensal. Agrupar mudanças relevantes de gastos, desvios de orçamento e próximos vencimentos. Evitar repetir avisos sem novidade. Preservar os alertas urgentes, as preferências de privacidade e os limites do aprendizado pessoal. Comparar somente períodos com dados suficientes e autorizados.",
    "FR-003": "Respeitar os limites de leitura e execução da funcionalidade."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Desativar resumo antes do próximo ciclo.",
      "esperado": "Nenhum novo resumo automático do ciclo."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Conferir o caso da questão 15 do refinamento funcional.",
      "esperado": "Ativar o resumo semanal no espaço pessoal e o mensal em outro espaço. Desativar apenas o semanal. Conferir que a configuração mensal e os alertas urgentes permanecem ativos."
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

Delimitar análise comportamental no catálogo. A entrega cobre o recorte do backlog vinculado.

## Fluxo e invariantes

Entregar resumo somente por opção pessoal. Desativar resumo antes do próximo ciclo. Nenhum novo resumo automático do ciclo.

**Especificações complementares** · [SPEC-236](../contracts/SPEC-236.md) · [SPEC-237](../contracts/SPEC-237.md) · [SPEC-441](../experience/SPEC-441.md)

### Pontos do catálogo para revisão

Conferir na fonte o alcance de cada item antes de detalhar novas operações.

- Padrões de consumo.
- Variações de gastos.
- Sazonalidade.
- Gastos atípicos.
- Mudanças comportamentais.
- Assinaturas e recorrências.
- Comparação com o próprio histórico.
- Oportunidades de economia.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0123** — Conferir backend/src/finance/modules/analytics e as superfícies autorizadas. Usar a matriz de cobertura para selecionar as PB, MD e UX do caso. Isolar operações com especificação incompleta antes de programar.

- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [FEATURE-23](../../features/FEATURE-23.md) · [COVERAGE](../../contracts/COVERAGE.md) · [REVIEW](../../features/REVIEW.md) · [ADR-105](../../adr/ADR-105.md) · [ADR-108](../../adr/ADR-108.md) · [ADR-110](../../adr/ADR-110.md) · [ADR-111](../../adr/ADR-111.md) · [ADR-112](../../adr/ADR-112.md) · [ADR-113](../../adr/ADR-113.md) · [36-aprendizado](../../contracts/36-aprendizado.md) · [37-alertas](../../contracts/37-alertas.md) · [41-gastos-incomuns](../../ux/41-gastos-incomuns.md) · [PENDING](../../features/PENDING.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
