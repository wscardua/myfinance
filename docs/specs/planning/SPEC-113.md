# SPEC-113 — FEATURE-13 · FLUXO DE CAIXA E PROJEÇÕES

```yaml
{
  "id": "SPEC-113",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "V0.6",
  "fontes": [
    "docs/features/FEATURE-13.md",
    "docs/contracts/COVERAGE.md",
    "docs/features/REVIEW.md",
    "docs/adr/ADR-045.md",
    "docs/adr/ADR-241.md",
    "docs/adr/ADR-242.md",
    "docs/adr/ADR-243.md",
    "docs/adr/ADR-244.md",
    "docs/adr/ADR-358.md",
    "docs/adr/ADR-359.md",
    "docs/adr/ADR-360.md",
    "docs/adr/ADR-361.md",
    "docs/adr/ADR-362.md",
    "docs/adr/ADR-363.md",
    "docs/features/FEATURE-16.md",
    "docs/contracts/12-antecipacao.md",
    "docs/contracts/13-projecoes.md",
    "docs/contracts/30-parcelamentos.md",
    "docs/ux/11-simulacao.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "security",
    "financial"
  ],
  "tarefas": {
    "TASK-0113": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "FEATURE-13"
  ],
  "requisitos": {
    "FR-001": "Distinguir previsão de caixa realizado.",
    "FR-002": "Respeitar os limites de leitura e execução da funcionalidade."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Projetar saída vencida sem nova data.",
      "esperado": "A saída afeta o primeiro dia projetado sem liquidação."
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

Delimitar fluxo de caixa e projeções no catálogo. A entrega cobre o recorte do backlog vinculado.

## Fluxo e invariantes

Distinguir previsão de caixa realizado. Projetar saída vencida sem nova data. A saída afeta o primeiro dia projetado sem liquidação.

**Especificações complementares** · [SPEC-212](../contracts/SPEC-212.md) · [SPEC-213](../contracts/SPEC-213.md) · [SPEC-230](../contracts/SPEC-230.md) · [SPEC-411](../experience/SPEC-411.md)

### Pontos do catálogo para revisão

Conferir na fonte o alcance de cada item antes de detalhar novas operações.

- Fluxo realizado.
- Fluxo previsto.
- Recorrências.
- Estimativas de despesas variáveis.
- Consolidação multimoedas.
- Revisão contínua.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0113** — Conferir backend/src/finance/modules/planning e as superfícies autorizadas. Usar a matriz de cobertura para selecionar as PB, MD e UX do caso. Isolar operações com especificação incompleta antes de programar.

- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.
- **financial** — Financial usa decimal exato e moeda explícita. Compare o saldo com as partidas por moeda e data de efeito. Reenvio da intenção não duplica efeitos. Preserve liquidações e separe projeções.

Fontes · [FEATURE-13](../../features/FEATURE-13.md) · [COVERAGE](../../contracts/COVERAGE.md) · [REVIEW](../../features/REVIEW.md) · [ADR-045](../../adr/ADR-045.md) · [ADR-241](../../adr/ADR-241.md) · [ADR-242](../../adr/ADR-242.md) · [ADR-243](../../adr/ADR-243.md) · [ADR-244](../../adr/ADR-244.md) · [ADR-358](../../adr/ADR-358.md) · [ADR-359](../../adr/ADR-359.md) · [ADR-360](../../adr/ADR-360.md) · [ADR-361](../../adr/ADR-361.md) · [ADR-362](../../adr/ADR-362.md) · [ADR-363](../../adr/ADR-363.md) · [FEATURE-16](../../features/FEATURE-16.md) · [12-antecipacao](../../contracts/12-antecipacao.md) · [13-projecoes](../../contracts/13-projecoes.md) · [30-parcelamentos](../../contracts/30-parcelamentos.md) · [11-simulacao](../../ux/11-simulacao.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
