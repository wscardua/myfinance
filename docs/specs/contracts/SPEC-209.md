# SPEC-209 — PB-09 · Prévia de pagamentos, recebimentos e faturas

```yaml
{
  "id": "SPEC-209",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/contracts/09-liquidacoes.md",
    "docs/adr/ADR-029.md",
    "docs/adr/ADR-032.md",
    "docs/adr/ADR-038.md",
    "docs/adr/ADR-042.md",
    "docs/adr/ADR-046.md",
    "docs/data-model/09-compromissos.md",
    "docs/data-model/10-faturas.md",
    "docs/contracts/03-paginacao.md",
    "docs/contracts/04-compatibilidade.md",
    "docs/ux/08-diferenca.md",
    "docs/ux/09-fatura.md",
    "docs/contracts/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "contracts",
    "security"
  ],
  "tarefas": {
    "TASK-0209": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "PB-09"
  ],
  "requisitos": {
    "FR-001": "Permitir confirmação direta de baixas simples e exigir prévia para operações com composição ou efeitos adicionais.",
    "FR-002": "Verificar o limite da decisão PB-09."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Prévia de pagamentos, recebimentos e faturas no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Permitir confirmação direta apenas para baixas manuais simples. Em ambos os fluxos, exigir revisão e confirmação explícita do usuário. Uma baixa manual simples pode ser total ou parcial. Deve envolver uma conta, um compromisso confirmado e uma moeda, com o mesmo valor positivo no caixa e na baixa, sem encargos, descontos, excedentes ou efeitos adicionais. Em pagamentos de cartão, a fatura deve estar confirmada e vinculada ao compromisso na versão exibida. O servidor revalida todas as condições."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Liquidar parcialmente e repetir a intenção.",
      "esperado": "Só a primeira baixa reduz o residual."
    }
  }
}
```

## Objetivo e limites

Verificar Prévia de pagamentos, recebimentos e faturas conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Permitir confirmação direta apenas para baixas manuais simples. Em ambos os fluxos, exigir revisão e confirmação explícita do usuário. Uma baixa manual simples pode ser total ou parcial. Deve envolver uma conta, um compromisso confirmado e uma moeda, com o mesmo valor positivo no caixa e na baixa, sem encargos, descontos, excedentes ou efeitos adicionais. Em pagamentos de cartão, a fatura deve estar confirmada e vinculada ao compromisso na versão exibida. O servidor revalida todas as condições.

Exigir prévia para grupos, conversão, componentes adicionais, diferenças sem destinação e realocações. Preservar a prévia versionada obrigatória da IA e o fluxo de importação. A prévia informa os efeitos no orgfin4u e não movimenta dinheiro em instituições externas.

**Amostra de mensagens da referência**

- SettlementTarget · 1 · commitment_id string UUID, 2 · expected_version int64 positivo, 3 · amount Money, 4 · statement_revision int64 condicional · Exigir a revisão vigente em pagamentos de fatura. Validar a direção conforme o método.
- RecordPayment e RecordReceipt · 1 · context WriteContext, 2 · account_id string UUID, 3 · settled_on CivilDate, 4 · target SettlementTarget · Registrar apenas uma baixa simples confirmada. Retornar OperationReceipt.
- PreviewSettlement · 1 · workspace_id e 2 · account_id strings UUID, 3 · settled_on CivilDate, 4 · direction enum, 5 · targets repeated SettlementTarget, 6 · cash_amount Money, 7 · components repeated SettlementComponent, 8 · settlement_id string UUID condicional · Exigir a liquidação original em realocações. Exigir direção a pagar ou a receber e ao menos um destino. Validar a composição no motor financeiro.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0209** — Conferir contracts/proto, adaptador gRPC do domínio e clientes gerados com o mapa de cobertura. Testar o pedido válido, presença dos campos, erro e retomada na mesma versão.

- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [09-liquidacoes](../../contracts/09-liquidacoes.md) · [ADR-029](../../adr/ADR-029.md) · [ADR-032](../../adr/ADR-032.md) · [ADR-038](../../adr/ADR-038.md) · [ADR-042](../../adr/ADR-042.md) · [ADR-046](../../adr/ADR-046.md) · [09-compromissos](../../data-model/09-compromissos.md) · [10-faturas](../../data-model/10-faturas.md) · [03-paginacao](../../contracts/03-paginacao.md) · [04-compatibilidade](../../contracts/04-compatibilidade.md) · [08-diferenca](../../ux/08-diferenca.md) · [09-fatura](../../ux/09-fatura.md) · [REVIEW](../../contracts/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
