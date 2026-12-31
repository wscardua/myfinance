# SPEC-118 — FEATURE-18 · CONCILIAÇÃO

```yaml
{
  "id": "SPEC-118",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "V0.4",
  "fontes": [
    "docs/features/FEATURE-18.md",
    "docs/contracts/COVERAGE.md",
    "docs/features/REVIEW.md",
    "docs/adr/ADR-042.md",
    "docs/adr/ADR-081.md",
    "docs/contracts/08-conciliacao.md",
    "docs/contracts/28-transferencias.md",
    "docs/contracts/29-fechamento.md",
    "docs/ux/07-conciliacao.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "financial",
    "database",
    "security"
  ],
  "tarefas": {
    "TASK-0118": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "FEATURE-18"
  ],
  "requisitos": {
    "FR-001": "Conciliar por alocação.",
    "FR-002": "Respeitar os limites de leitura e execução da funcionalidade."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Vincular 60 de um total de 100.",
      "esperado": "Só 60 ficam alocados, sem segunda movimentação."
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

Delimitar conciliação no catálogo. A entrega cobre o recorte do backlog vinculado.

## Fluxo e invariantes

Conciliar por alocação. Vincular 60 de um total de 100. Só 60 ficam alocados, sem segunda movimentação.

**Especificações complementares** · [SPEC-208](../contracts/SPEC-208.md) · [SPEC-228](../contracts/SPEC-228.md) · [SPEC-229](../contracts/SPEC-229.md) · [SPEC-407](../experience/SPEC-407.md)

### Pontos do catálogo para revisão

Conferir na fonte o alcance de cada item antes de detalhar novas operações.

- Identificação de duplicidades.
- Correspondência por valor, data e descrição.
- Correspondência aproximada.
- Conciliação de lançamentos previstos.
- Conciliação automática conforme critérios confiáveis.
- Revisão manual de casos ambíguos.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0118** — Conferir backend/src/finance/modules/financial e as superfícies autorizadas. Usar a matriz de cobertura para selecionar as PB, MD e UX do caso. Isolar operações com especificação incompleta antes de programar.

- **financial** — Financial usa decimal exato e moeda explícita. Compare o saldo com as partidas por moeda e data de efeito. Reenvio da intenção não duplica efeitos. Preserve liquidações e separe projeções.
- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [FEATURE-18](../../features/FEATURE-18.md) · [COVERAGE](../../contracts/COVERAGE.md) · [REVIEW](../../features/REVIEW.md) · [ADR-042](../../adr/ADR-042.md) · [ADR-081](../../adr/ADR-081.md) · [08-conciliacao](../../contracts/08-conciliacao.md) · [28-transferencias](../../contracts/28-transferencias.md) · [29-fechamento](../../contracts/29-fechamento.md) · [07-conciliacao](../../ux/07-conciliacao.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
