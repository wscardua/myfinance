# SPEC-101 — FEATURE-01 · DASHBOARD FINANCEIRO

```yaml
{
  "id": "SPEC-101",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "V0.2",
  "fontes": [
    "docs/features/FEATURE-01.md",
    "docs/contracts/COVERAGE.md",
    "docs/features/REVIEW.md",
    "docs/adr/ADR-240.md",
    "docs/adr/ADR-241.md",
    "docs/adr/ADR-242.md",
    "docs/adr/ADR-243.md",
    "docs/adr/ADR-244.md",
    "docs/adr/ADR-265.md",
    "docs/adr/ADR-266.md",
    "docs/adr/ADR-267.md",
    "docs/adr/ADR-279.md",
    "docs/adr/ADR-280.md",
    "docs/adr/ADR-358.md",
    "docs/adr/ADR-359.md",
    "docs/adr/ADR-360.md",
    "docs/adr/ADR-361.md",
    "docs/adr/ADR-362.md",
    "docs/adr/ADR-363.md",
    "docs/adr/ADR-364.md",
    "docs/adr/ADR-365.md",
    "docs/adr/ADR-366.md",
    "docs/adr/ADR-367.md",
    "docs/adr/ADR-368.md",
    "docs/adr/ADR-369.md",
    "docs/adr/ADR-370.md",
    "docs/adr/ADR-371.md",
    "docs/adr/ADR-372.md",
    "docs/adr/ADR-374.md",
    "docs/adr/ADR-375.md",
    "docs/features/FEATURE-27.md",
    "docs/data-model/17-indicadores.md",
    "docs/contracts/22-dashboard.md",
    "docs/ux/03-dashboard.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [
    "REL-006"
  ],
  "extensoes": [
    "security"
  ],
  "tarefas": {
    "TASK-0101": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "FEATURE-01"
  ],
  "requisitos": {
    "FR-001": "Consultar saldo livre no corte.",
    "FR-002": "Respeitar os limites de leitura e execução da funcionalidade."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Comparar caixa disponível, reservas e compromissos cobertos.",
      "esperado": "A parte coberta não é deduzida duas vezes."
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

Delimitar dashboard financeiro no catálogo. Na V0.1, começar por SPEC-009. Esta ficha verifica o conjunto da funcionalidade.

## Fluxo e invariantes

Consultar saldo livre no corte. Comparar caixa disponível, reservas e compromissos cobertos. A parte coberta não é deduzida duas vezes.

**Especificações complementares** · [SPEC-317](../database/SPEC-317.md) · [SPEC-222](../contracts/SPEC-222.md) · [SPEC-403](../experience/SPEC-403.md)

### Pontos do catálogo para revisão

Conferir na fonte o alcance de cada item antes de detalhar novas operações.

- Saldos por conta e instituição.
- Saldo consolidado multimoedas.
- Próximos vencimentos.
- Distribuição das despesas por categoria.
- Acompanhamento dos orçamentos.
- Acompanhamento das metas.
- Alertas.
- Destaques selecionados de acordo com o contexto do usuário.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0101** — Conferir backend/src/finance/modules/analytics e as superfícies autorizadas. Usar a matriz de cobertura para selecionar as PB, MD e UX do caso. Isolar operações com especificação incompleta antes de programar.

- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [FEATURE-01](../../features/FEATURE-01.md) · [COVERAGE](../../contracts/COVERAGE.md) · [REVIEW](../../features/REVIEW.md) · [ADR-240](../../adr/ADR-240.md) · [ADR-241](../../adr/ADR-241.md) · [ADR-242](../../adr/ADR-242.md) · [ADR-243](../../adr/ADR-243.md) · [ADR-244](../../adr/ADR-244.md) · [ADR-265](../../adr/ADR-265.md) · [ADR-266](../../adr/ADR-266.md) · [ADR-267](../../adr/ADR-267.md) · [ADR-279](../../adr/ADR-279.md) · [ADR-280](../../adr/ADR-280.md) · [ADR-358](../../adr/ADR-358.md) · [ADR-359](../../adr/ADR-359.md) · [ADR-360](../../adr/ADR-360.md) · [ADR-361](../../adr/ADR-361.md) · [ADR-362](../../adr/ADR-362.md) · [ADR-363](../../adr/ADR-363.md) · [ADR-364](../../adr/ADR-364.md) · [ADR-365](../../adr/ADR-365.md) · [ADR-366](../../adr/ADR-366.md) · [ADR-367](../../adr/ADR-367.md) · [ADR-368](../../adr/ADR-368.md) · [ADR-369](../../adr/ADR-369.md) · [ADR-370](../../adr/ADR-370.md) · [ADR-371](../../adr/ADR-371.md) · [ADR-372](../../adr/ADR-372.md) · [ADR-374](../../adr/ADR-374.md) · [ADR-375](../../adr/ADR-375.md) · [FEATURE-27](../../features/FEATURE-27.md) · [17-indicadores](../../data-model/17-indicadores.md) · [22-dashboard](../../contracts/22-dashboard.md) · [03-dashboard](../../ux/03-dashboard.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
