# UX-34 — Primeira fatura de uma compra parcelada

**Opção B aprovada** · v1.1 · 31/12/2026 · [Etapa 9](INDEX.md)

## Decisão sobre a previsão

Ao registrar uma [compra parcelada](../features/FEATURE-09.md) perto do fechamento, o usuário sabe o total e a quantidade de parcelas, mas ainda não sabe em qual fatura virá a primeira cobrança. Como tratar essa incerteza sem atrasar o registro da compra?

| Opção | Primeira fatura | Consequência |
|---|---|---|
| A · Escolha explícita | Quando houver mais de um ciclo possível, exigir que o usuário indique uma previsão antes de salvar. | Dá controle sobre o mês inicial, mas exige uma escolha mesmo sem informação do emissor. |
| B · Previsão ajustável | Sugerir o ciclo a partir das datas disponíveis e do calendário do cartão. Mostrar a previsão e permitir trocar o ciclo antes de confirmar. | Reduz o esforço de registro. A fatura real pode mudar a distribuição dos compromissos entre os meses. |

**Opção B aprovada em 31/12/2026.** Mostrar a primeira e a última fatura previstas, os valores por ciclo e o efeito no fluxo de caixa antes de confirmar a compra. Permitir corrigir a previsão depois. Se não houver calendário suficiente, solicitar o primeiro ciclo. Preservar os dados comprovados pelo emissor.

## Aplicação aprovada

- Financial diferencia data da compra, processamento, fechamento e vencimento conforme o [ADR-028](../adr/ADR-028.md). Usar a data de processamento quando disponível. Se houver incerteza no dia do fechamento, identificar a previsão e mostrar o ciclo alternativo. Não presumir que o fechamento comprova pagamento.
- Persistir o plano completo como no [ADR-027](../adr/ADR-027.md). Preservar o cronograma informado pelo emissor. Na ausência de valores individuais, distribuir sobras nas primeiras parcelas em unidades mínimas. Trocar a primeira fatura não altera o preço nem a data da compra.
- Se a fatura recebida divergir, apresentar os ciclos afetados para [revisão](09-fatura.md). Preservar as identidades das parcelas e o histórico das [versões da fatura](../data-model/10-faturas.md). Revalidar permissões e versões. Não deslocar valores liquidados, repetir despesas ou alterar saldos sem confirmação.
- Manter o caso de importação de um plano em andamento com total desconhecido na [PB-30](../contracts/30-parcelamentos.md).

A [PB-30](../contracts/30-parcelamentos.md) separa a prévia da gravação e da revisão posterior. A [PB-13](../contracts/13-projecoes.md) prevê o efeito por ciclo sem duplicar cobranças.

## Exemplo fictício

Uma compra de R$ 1.000 em três parcelas tem primeira cobrança prevista em maio. Mostrar R$ 333,34 em maio e R$ 333,33 em junho e julho. Se o usuário selecionar junho, mostrar junho, julho e agosto com os mesmos valores antes de salvar. A compra continua somando R$ 1.000.
