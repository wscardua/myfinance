# PB-09 — Prévia de pagamentos, recebimentos e faturas

**Opção B aprovada** · v1.3 · 31/12/2026 · [Etapa 8](INDEX.md)

## Base aprovada

A [MD-09](../data-model/09-compromissos.md) separa compromissos, liquidações e alocações. A [MD-10](../data-model/10-faturas.md) preserva versões da fatura e pagamentos confirmados. O [ADR-029](../adr/ADR-029.md) permite baixas parciais e agrupadas. A decisão trata de quando o aplicativo solicita uma prévia calculada pelo servidor antes da confirmação manual.

| Opção | Fluxo | Consequência |
|---|---|---|
| A · Prévia em toda baixa | Solicitar a prévia ao servidor antes de cada confirmação. | Uniformiza a revisão. Acrescenta uma chamada mesmo para quitar um único valor já conhecido. |
| B · Prévia seletiva | Permitir confirmação direta de baixas simples e exigir prévia para operações com composição ou efeitos adicionais. | Simplifica o caso comum. Exige que o servidor classifique a operação e bloqueie confirmações diretas indevidas. |

## Decisão aprovada · 30/12/2026

**Opção B.** Permitir confirmação direta apenas para baixas manuais simples. Em ambos os fluxos, exigir revisão e confirmação explícita do usuário. Uma baixa manual simples pode ser total ou parcial. Deve envolver uma conta, um compromisso confirmado e uma moeda, com o mesmo valor positivo no caixa e na baixa, sem encargos, descontos, excedentes ou efeitos adicionais. Em pagamentos de cartão, a fatura deve estar confirmada e vinculada ao compromisso na versão exibida. O servidor revalida todas as condições.

Exigir prévia para grupos, [conversão](../adr/ADR-032.md), [componentes adicionais](../adr/ADR-038.md), diferenças sem destinação e realocações. Preservar a [prévia versionada obrigatória da IA](../adr/ADR-046.md) e o [fluxo de importação](07-importacoes.md). A prévia informa os efeitos no MyFinance e não movimenta dinheiro em instituições externas.

### Contratos aprovados

Usar chamadas unárias de Financial com [tipos comuns](04-compatibilidade.md). Os números são locais a cada mensagem. Campos obrigatórios salvo indicação contrária.

| Mensagem ou RPC | Campos | Regra |
|---|---|---|
| SettlementTarget | 1 · commitment_id string UUID, 2 · expected_version int64 positivo, 3 · amount Money, 4 · statement_revision int64 condicional | Exigir a revisão vigente em pagamentos de fatura. Validar a direção conforme o método. |
| RecordPayment e RecordReceipt | 1 · context WriteContext, 2 · account_id string UUID, 3 · settled_on CivilDate, 4 · target SettlementTarget | Registrar apenas uma baixa simples confirmada. Retornar [OperationReceipt](06-operacoes.md). |
| PreviewSettlement | 1 · workspace_id e 2 · account_id strings UUID, 3 · settled_on CivilDate, 4 · direction enum, 5 · targets repeated SettlementTarget, 6 · cash_amount Money, 7 · components repeated SettlementComponent, 8 · settlement_id string UUID condicional | Exigir a liquidação original em realocações. Exigir direção a pagar ou a receber e ao menos um destino. Validar a composição no motor financeiro. |
| SettlementComponent | 1 · kind string controlada, 2 · amount Money, 3 · commitment_id string UUID opcional | Distinguir acréscimos e reduções. Vincular ao compromisso específico quando aplicável. |
| SettlementPreview | 1 · preview_id string UUID, 2 · version int64, 3 · cash_amount Money, 4 · effects repeated SettlementEffect, 5 · unallocated Money, 6 · components repeated SettlementComponent | Mostrar o movimento de caixa, os componentes e a destinação de diferenças antes de confirmar. |
| SettlementEffect | 1 · commitment_id string UUID, 2 · applied Money, 3 · cash_share Money, 4 · remaining Money, 5 · rate ExchangeRate condicional | Mostrar a baixa, a parcela de caixa e o residual na moeda de origem. Exigir taxa quando houver conversão. |
| ConfirmSettlement | 1 · context WriteContext, 2 · preview_id string UUID, 3 · version int64 positivo | Aplicar somente a prévia autorizada e confirmada. Devolver o recibo da operação. |

- Rejeitar a chamada direta fora do caso simples com FAILED_PRECONDITION e PREVIEW_REQUIRED. Se um compromisso ou a fatura mudar, devolver ABORTED e exigir [releitura](02-conflitos.md). Nunca ajustar o valor confirmado silenciosamente.
- Validar permissões, direção, moeda, saldo em aberto e [fechamento](../adr/ADR-042.md) dentro da transação. Verificar a [intenção original](01-gravacoes.md) em repetições. Não manter bloqueios durante a revisão. Para nova intenção, rejeitar prévia vencida ou substituída e exigir nova revisão. Repetir uma intenção já efetivada recupera o recibo após revalidar o acesso, mesmo se a prévia tiver expirado.
- Registrar um único efeito de caixa por movimento. O pagamento de fatura reduz a obrigação sem repetir as despesas das compras. A [conciliação](08-conciliacao.md) posterior vincula evidências. Uma realocação de pagamento existente deve referenciar a liquidação original e preservar o caixa.

### Diferença na baixa manual · [UX-08](../ux/08-diferenca.md)

O motor calcula o restante na moeda do compromisso. Para apresentar a diferença antes da escolha, usar GetSettlementDifference com 1 · workspace_id e 2 · commitment_id strings UUID, 3 · expected_version int64 positiva e 4 · cash_amount Money positivo na mesma moeda. Revalidar acesso e versão. Devolver 1 · outstanding Money e 2 · difference Money com sinal, igual ao valor em aberto menos o caixa informado. A consulta não grava, não autoriza confirmação e não cria prévia persistente. Descartar retornos para valores, versões ou espaços anteriores.

Se a diferença for positiva, perguntar como tratá-la. Em baixa parcial simples, informar apenas a parcela paga ou recebida em SettlementTarget.amount. Em caso de desconto, usar PreviewSettlement com o total da redução do compromisso em SettlementTarget.amount e o desconto discriminado em SettlementComponent de tipo DISCOUNT. Mostrar applied, cash_share e remaining. A diferença mantida em aberto pertence ao compromisso e não representa caixa sem destinação. Exigir ConfirmSettlement para efetivar a composição revisada.

### Conferência de fatura revisada · [UX-09](../ux/09-fatura.md)

Consultar Financial sem efeitos de escrita. Usar os tipos da [PB-04](04-compatibilidade.md). Revalidar autorização sobre espaço, fatura, revisões e dados derivados em cada página.

| Mensagem ou RPC | Campos | Regra |
|---|---|---|
| GetStatementChanges | 1 · workspace_id e 2 · statement_id strings UUID, 3 · current_revision int64 positiva, 4 · base_revision int64 positiva opcional, 5 · page PageRequest opcional | Comparar a revisão em conferência com a vigente. Se a base for omitida, usar a anterior. Exigir versões da mesma fatura e base anterior à vigente. |
| StatementChanges | 1 · current StatementSummary, 2 · base StatementSummary opcional, 3 · paid Money, 4 · remaining Money, 5 · credit Money, 6 · changes repeated StatementChange, 7 · page PageInfo, 8 · state enum, 9 · commitment_version int64 positiva quando houver compromisso | Informar pagamentos preservados, saldo a pagar e eventual crédito separadamente. Estados COMPARED, FIRST_REVISION ou INDETERMINATE. Nos dois últimos, oferecer composição integral autorizada sem inferir ausência de mudanças. |
| StatementSummary | 1 · revision int64 positiva, 2 · total Money, 3 · due_date CivilDate | Exibir ambas as datas se o vencimento mudar. |
| StatementChange | 1 · kind enum, 2 · before StatementItemRef opcional, 3 · after StatementItemRef opcional | ADDED exige apenas after, REMOVED apenas before e CHANGED ambos. |
| StatementItemRef | 1 · item_id string UUID, 2 · description string, 3 · billed_amount Money | Retornar dados autorizados da versão correspondente. Identificar créditos pela convenção de sinal do domínio. |

Vincular o cursor da [PB-03](03-paginacao.md) à fatura, revisões e versão do compromisso. Se a referência vigente ou o compromisso mudar, solicitar releitura e descartar a comparação anterior. Falta de acesso não autoriza exibir diferenças ou totais restritos. Na confirmação, conferir novamente as duas versões exigidas em SettlementTarget.

### Correspondência física aprovada

Reutilizar commitments, settlements e settlement_allocations da MD-09. Para faturas, conferir a referência à versão vigente da MD-10. Manter prévias em financial.settlement_previews com chave primária id UUID, workspace_id UUID obrigatório, unicidade de (workspace_id, id), versão BIGINT positiva, autor UUID e vencimento TIMESTAMPTZ obrigatórios. Vincular a composição revisada, as versões de origem e as referências de conversão à prévia. Indexar o vencimento para descarte. Impedir uma segunda efetivação da mesma versão, preservando o recibo mesmo após o descarte da prévia.

### Verificações previstas

1. Registrar R$ 400 sobre uma fatura de R$ 700 sem encargos. Restam R$ 300. Repetir a intenção e conferir que há uma única saída. Se a revisão vigente mudou antes da baixa, rejeitar o pedido.
2. Revisar um pagamento de R$ 400 distribuído entre compromissos de R$ 300 e R$ 200. Aplicar R$ 300 e R$ 100, deixando R$ 100 em aberto no segundo. Uma alteração concorrente impede toda a confirmação.
3. Para US$ 40 a R$ 5,20 por dólar e tarifa de R$ 2, mostrar R$ 210 de saída. A tarifa não reduz o principal. Os valores são ilustrativos.
4. Alterar a composição da fatura mantendo o mesmo total. Recusar a revisão anterior mesmo com o valor inalterado. Repetir a confirmação de uma baixa já efetivada após expirar a prévia e verificar que o recibo original foi preservado sem nova saída.
5. Na UX-08, para R$ 1.000 em aberto e R$ 950 de caixa, verificar nos dois sentidos que a baixa simples deixa R$ 50, um desconto de R$ 20 deixa R$ 30 e um desconto de R$ 50 quita o compromisso. Alterar o valor e conferir o descarte da escolha anterior. Verificar um único movimento mesmo após repetição.
6. Na UX-09, conferir que R$ 1.000 menos estorno de R$ 100 e pagamento anterior de R$ 400 deixam R$ 500 em aberto. Trocar uma cobrança por outra de igual valor e alterar o vencimento. Verificar as duas linhas e a data mesmo sem variação do total. Testar acesso revogado, reimportação idêntica e crédito excedente sem aplicação automática.
