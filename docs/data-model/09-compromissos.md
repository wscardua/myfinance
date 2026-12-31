# MD-09 — Contas a pagar e a receber

**Opção B aprovada** · v1.4 · 31/12/2026 · [Etapa 7](INDEX.md)

## Base aprovada

A [FEATURE 08](../features/FEATURE-08.md) prevê vencimentos, baixas parciais, encargos e renegociações. O [ADR-029](../adr/ADR-029.md) permite distribuir um pagamento entre vários compromissos e liquidar um compromisso em várias etapas. A [conciliação](../adr/ADR-025.md) vincula evidências externas separadamente. O vencimento não movimenta caixa.

## Decisão estrutural

| Opção | Organização | Consequência |
|---|---|---|
| A · Estruturas separadas | Manter tabelas distintas de contas a pagar e a receber. | Permite restrições específicas por tabela, mas duplica regras de baixa e exige combinar consultas no calendário e no fluxo de caixa. |
| B · Estrutura comum | Registrar compromissos em uma tabela com direção obrigatória a pagar ou a receber. Manter liquidações e alocações separadas. | Compartilha regras de vencimento, baixa e histórico. Exige impedir vínculos entre direções incompatíveis. |

## Decisão aprovada · 30/12/2026

**Opção B.** Reunir contas a pagar e a receber em commitments. Manter liquidações e alocações em tabelas próprias. Usar valores positivos e direção explícita. Distinguir os [estados de compromisso, liquidação e conciliação](../adr/ADR-022.md). Não compensar automaticamente pagamentos com recebimentos.

### Recorte físico aprovado

Financial mantém as tabelas no schema financial. Cada linha tem id UUID como chave primária e workspace_id UUID obrigatório. Seguir a [MD-01](01-chaves.md) nas referências e a [MD-06](06-precisao.md) nos valores. Os campos abaixo são obrigatórios salvo indicação contrária.

| Tabela | Campos principais | Restrições e consultas |
|---|---|---|
| commitments | operation_id UUID, direction TEXT, currency_code TEXT, original_amount NUMERIC, due_date DATE opcional, version BIGINT | Referenciar a operação. Preservar o valor original e registrar o histórico de renegociações. Indexar por workspace, vencimento e direção para o calendário. |
| settlements | operation_id UUID, direction TEXT, currency_code TEXT, cash_amount NUMERIC, settled_on DATE | Identificar cada pagamento ou recebimento confirmado e sua [operação](04-lancamentos.md). Preservar o efeito de caixa uma única vez. |
| settlement_allocations | commitment_id UUID, settlement_id UUID, direction TEXT, commitment_amount NUMERIC, cash_amount NUMERIC | Referenciar ambas as tabelas por workspace, id e direção, com unicidade da tripla em cada destino. Indexar por workspace e compromisso e por workspace e liquidação. |
| settlement_components | allocation_id UUID, kind TEXT, amount NUMERIC, currency_code TEXT | Na [UX-08](../ux/08-diferenca.md), vincular o desconto confirmado à alocação por workspace e id. Indexar por workspace e alocação. Exigir valor positivo na moeda do compromisso. |

- Restringir direction aos mesmos dois valores em commitments, settlements e settlement_allocations. Para pagamentos, exigir a direção a pagar. Para recebimentos, exigir a direção a receber. Uma realocação auditável preserva o movimento bancário original.
- Validar o saldo disponível nos dois lados na mesma transação, com [controle de concorrência e idempotência](../adr/ADR-044.md). Manter resíduos sem destinação identificados. Preservar a [conversão por alocação](../adr/ADR-032.md) e discriminar [encargos e descontos](../adr/ADR-038.md).
- Conservar a identidade das [parcelas](../adr/ADR-027.md) e das [faturas](../adr/ADR-028.md). Uma parcela incorporada à fatura não gera uma segunda saída prevista. As [revisões da composição](10-faturas.md) preservam o vínculo com o compromisso da fatura. Projetar apenas o residual em aberto conforme a [RN-02.01](../business-rules/02-planejamento.md).
- Aplicar [reversões vinculadas](../adr/ADR-024.md) e revalidar permissões de cada recurso antes de gravar ou apresentar totais. Não inferir autorização a partir de um pagamento agrupado.

Na baixa com desconto, commitment_amount registra a redução total e cash_amount o valor efetivo. O desconto explica a diferença e não volta a reduzir o compromisso. Preservar a composição após o descarte da prévia.

A [PB-09](../contracts/09-liquidacoes.md) permite confirmação direta de baixas manuais simples. Exigir prévia do servidor para grupos, conversões, componentes adicionais, diferenças sem destinação, realocações e propostas da IA. Ambos os fluxos exigem confirmação explícita. A tabela financial.settlement_previews preserva a composição revisada até o descarte, sem efeito de caixa.

### Verificações previstas

Duas contas a pagar de R$ 300 e R$ 200 recebem um pagamento único de R$ 400, alocado em R$ 300 e R$ 100. A primeira fica quitada e a segunda mantém R$ 100 em aberto. Uma segunda baixa de R$ 100 encerra o residual. O caixa registra duas saídas, totalizando R$ 500. Repetir a confirmação não cria outra saída.

Rejeitar uma alocação do mesmo pagamento a uma conta a receber, a um compromisso de outro workspace ou acima do saldo disponível. Uma previsão sem baixa confirmada não gera caixa realizado.

Para uma obrigação de US$ 100, uma baixa de US$ 40 a R$ 5,20 por dólar consome R$ 208 de caixa antes de encargos e deixa US$ 60 em aberto. Se uma tarifa de R$ 2 integrar o débito, registrar R$ 210 de saída total. A tarifa não reduz o saldo da obrigação.
