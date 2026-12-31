# SPEC-102 — FEATURE-02 · CONTAS FINANCEIRAS

```yaml
{
  "id": "SPEC-102",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "V0.2",
  "fontes": [
    "docs/features/FEATURE-02.md",
    "docs/contracts/COVERAGE.md",
    "docs/features/REVIEW.md",
    "docs/adr/ADR-031.md",
    "docs/adr/ADR-040.md",
    "docs/adr/ADR-174.md",
    "docs/adr/ADR-175.md",
    "docs/adr/ADR-258.md",
    "docs/features/FEATURE-29.md",
    "docs/data-model/05-contas.md",
    "docs/contracts/23-cadastros.md",
    "docs/contracts/25-arquivamento.md",
    "docs/contracts/29-fechamento.md",
    "docs/contracts/33-reservas.md",
    "docs/ux/05-saldo-inicial.md",
    "docs/ux/38-cadastros.md",
    "docs/features/PENDING.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [
    "REL-002",
    "REL-005",
    "REL-008",
    "REL-009",
    "REL-010"
  ],
  "extensoes": [
    "financial",
    "database",
    "security"
  ],
  "tarefas": {
    "TASK-0102": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "FEATURE-02",
    "Q01",
    "Q02",
    "Q04"
  ],
  "requisitos": {
    "FR-001": "Consolidar apenas subcontas autorizadas.",
    "FR-002": "Q01 · Subcontas com saldo e extrato próprios, inclusive na mesma moeda. A conta principal apenas consolida.",
    "FR-003": "Q02 · Reservas virtuais com controle de cobertura conforme o ADR-040.",
    "FR-004": "Q04 · Permitir instituições globais e privadas do workspace. Cadastrar uma instituição privada não a publica no catálogo global.",
    "FR-005": "Respeitar os limites de leitura e execução da funcionalidade."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Somar 5.000 e 3.000 BRL e revogar acesso à segunda.",
      "esperado": "O total passa de 8.000 a 5.000. A principal não recebe lançamento direto."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Conferir o caso da questão 1 do refinamento funcional.",
      "esperado": "Uma consolidadora não recebe lançamentos próprios."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Conferir o caso da questão 2 do refinamento funcional.",
      "esperado": "A cobertura reduz o saldo livre sem debitar a conta."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Conferir o caso da questão 4 do refinamento funcional.",
      "esperado": "A instituição privada não aparece em outro workspace ou como global."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Repetir o fluxo com a sessão encerrada antes da ação.",
      "esperado": "Sem nova leitura privada, alteração confirmada ou efeito derivado autorizado pela sessão anterior."
    }
  }
}
```

## Objetivo e limites

Delimitar contas financeiras no catálogo. Na V0.1, começar por SPEC-006. Esta ficha verifica o conjunto da funcionalidade.

## Fluxo e invariantes

Consolidar apenas subcontas autorizadas. Somar 5.000 e 3.000 BRL e revogar acesso à segunda. O total passa de 8.000 a 5.000. A principal não recebe lançamento direto.

**Especificações complementares** · [SPEC-305](../database/SPEC-305.md) · [SPEC-223](../contracts/SPEC-223.md) · [SPEC-225](../contracts/SPEC-225.md) · [SPEC-229](../contracts/SPEC-229.md) · [SPEC-233](../contracts/SPEC-233.md) · [SPEC-405](../experience/SPEC-405.md) · [SPEC-438](../experience/SPEC-438.md)

### Pontos do catálogo para revisão

Conferir na fonte o alcance de cada item antes de detalhar novas operações.

- Contas correntes.
- Poupanças.
- Contas digitais.
- Contas internacionais.
- Carteiras digitais.
- Dinheiro em espécie.
- Múltiplas contas por instituição.
- Múltiplas contas na mesma moeda.
- Contas em moedas diferentes.
- Saldo histórico.
- Extrato individual.
- Conciliação de saldo.
- Ajustes rastreáveis.
- Arquivamento e reativação.
- Inclusão ou exclusão da consolidação.
- Vinculação de documentos.
- Personalização de nome, ícone e cor.
- Análise inteligente de movimentações.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0102** — Conferir backend/src/finance/modules/financial e as superfícies autorizadas. Usar a matriz de cobertura para selecionar as PB, MD e UX do caso. Isolar operações com especificação incompleta antes de programar.

- **financial** — Financial usa decimal exato e moeda explícita. Compare o saldo com as partidas por moeda e data de efeito. Reenvio da intenção não duplica efeitos. Preserve liquidações e separe projeções.
- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [FEATURE-02](../../features/FEATURE-02.md) · [COVERAGE](../../contracts/COVERAGE.md) · [REVIEW](../../features/REVIEW.md) · [ADR-031](../../adr/ADR-031.md) · [ADR-040](../../adr/ADR-040.md) · [ADR-174](../../adr/ADR-174.md) · [ADR-175](../../adr/ADR-175.md) · [ADR-258](../../adr/ADR-258.md) · [FEATURE-29](../../features/FEATURE-29.md) · [05-contas](../../data-model/05-contas.md) · [23-cadastros](../../contracts/23-cadastros.md) · [25-arquivamento](../../contracts/25-arquivamento.md) · [29-fechamento](../../contracts/29-fechamento.md) · [33-reservas](../../contracts/33-reservas.md) · [05-saldo-inicial](../../ux/05-saldo-inicial.md) · [38-cadastros](../../ux/38-cadastros.md) · [PENDING](../../features/PENDING.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
