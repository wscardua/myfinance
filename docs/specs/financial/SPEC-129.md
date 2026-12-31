# SPEC-129 — FEATURE-29 · GESTÃO MULTIMOEDAS

```yaml
{
  "id": "SPEC-129",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "V0.2",
  "fontes": [
    "docs/features/FEATURE-29.md",
    "docs/contracts/COVERAGE.md",
    "docs/features/REVIEW.md",
    "docs/adr/ADR-031.md",
    "docs/adr/ADR-035.md",
    "docs/adr/ADR-036.md",
    "docs/adr/ADR-087.md",
    "docs/architecture/ARQ-06-ai.md",
    "docs/features/FEATURE-02.md",
    "docs/data-model/05-contas.md",
    "docs/data-model/08-cotacoes.md",
    "docs/contracts/31-cotacoes.md",
    "docs/ux/26-consultas-cotacoes.md",
    "docs/ux/36-cotacoes-manuais.md",
    "docs/ux/45-moeda-referencia.md",
    "docs/features/PENDING.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "financial",
    "database",
    "security"
  ],
  "tarefas": {
    "TASK-0129": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "FEATURE-29",
    "Q03"
  ],
  "requisitos": {
    "FR-001": "Manter saldos nativos sem preço de referência.",
    "FR-002": "Q03 · Coleta automática e entrada manual autorizada conforme o ADR-031.",
    "FR-003": "Respeitar os limites de leitura e execução da funcionalidade."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Retirar uma cotação válida.",
      "esperado": "Consolidação parcial identificada sem zerar a posição."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Conferir o caso da questão 3 do refinamento funcional.",
      "esperado": "O preço manual vigente tem prioridade."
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

Delimitar gestão multimoedas no catálogo. A entrega cobre o recorte do backlog vinculado.

## Fluxo e invariantes

Manter saldos nativos sem preço de referência. Retirar uma cotação válida. Consolidação parcial identificada sem zerar a posição.

**Especificações complementares** · [SPEC-305](../database/SPEC-305.md) · [SPEC-308](../database/SPEC-308.md) · [SPEC-231](../contracts/SPEC-231.md) · [SPEC-426](../experience/SPEC-426.md) · [SPEC-436](../experience/SPEC-436.md) · [SPEC-445](../experience/SPEC-445.md)

### Pontos do catálogo para revisão

Conferir na fonte o alcance de cada item antes de detalhar novas operações.

- Cadastro administrativo de moedas.
- Códigos ISO 4217.
- Contas na mesma instituição com moedas diferentes.
- Receitas e despesas internacionais.
- Compras em moedas diferentes da moeda da conta.
- Transferências cambiais.
- Taxas manuais.
- Cotações automáticas.
- Histórico cambial.
- Tarifas e impostos.
- Preservação dos valores e das taxas originais.
- Metas e orçamentos em diferentes moedas.
- Consolidação financeira.
- Análise de exposição cambial.
- Simulações cambiais.
- Moeda da conta.
- Moeda da operação.
- Moeda de liquidação.
- Moeda de referência.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0129** — Conferir backend/src/finance/modules/financial e as superfícies autorizadas. Usar a matriz de cobertura para selecionar as PB, MD e UX do caso. Isolar operações com especificação incompleta antes de programar.

- **financial** — Financial usa decimal exato e moeda explícita. Compare o saldo com as partidas por moeda e data de efeito. Reenvio da intenção não duplica efeitos. Preserve liquidações e separe projeções.
- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [FEATURE-29](../../features/FEATURE-29.md) · [COVERAGE](../../contracts/COVERAGE.md) · [REVIEW](../../features/REVIEW.md) · [ADR-031](../../adr/ADR-031.md) · [ADR-035](../../adr/ADR-035.md) · [ADR-036](../../adr/ADR-036.md) · [ADR-087](../../adr/ADR-087.md) · [ARQ-06-ai](../../architecture/ARQ-06-ai.md) · [FEATURE-02](../../features/FEATURE-02.md) · [05-contas](../../data-model/05-contas.md) · [08-cotacoes](../../data-model/08-cotacoes.md) · [31-cotacoes](../../contracts/31-cotacoes.md) · [26-consultas-cotacoes](../../ux/26-consultas-cotacoes.md) · [36-cotacoes-manuais](../../ux/36-cotacoes-manuais.md) · [45-moeda-referencia](../../ux/45-moeda-referencia.md) · [PENDING](../../features/PENDING.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
