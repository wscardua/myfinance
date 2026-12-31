# FEATURE 04 — TRANSFERÊNCIAS

**V1.0 · escopo funcional aprovado** · v1.5 · 31/12/2026 · [Índice](../INDEX.md)

- Transferências entre contas próprias. A [PB-06](../contracts/06-operacoes.md) reúne as duas pontas e a tarifa adicional da transferência imediata na mesma moeda em uma operação atômica.
- Transferências na mesma moeda.
- Transferências com conversão cambial.
- Registro de tarifas e impostos.
- Transferências previstas e realizadas.
- Conciliação de origem e destino. Se o crédito chegar primeiro, manter a divergência visível até a confirmação da saída. A [PB-28](../contracts/28-transferencias.md) permite confirmar manualmente uma transferência integral em reais sem encargos.
- Estorno de transferências.
- A [UX-33](../ux/33-devolucoes.md) permite confirmar manualmente o crédito integral ou parcial que voltou à origem após débito confirmado, na moeda original e sem nova conversão. Baixar apenas o valor devolvido contra o trânsito na data efetiva. Conciliar o extrato posterior com o crédito existente, sem gerar receita ou repetir o lançamento. Aplicar a [PB-28](../contracts/28-transferencias.md) e apresentar o saldo em trânsito antes e depois da confirmação.

Transferências entre contas próprias não devem gerar receitas
ou despesas indevidas.

[Catálogo](INDEX.md)

## Decisão aprovada · 30/12/2026

[RN-01.02](../business-rules/01-nucleo-financeiro.md) — Transferir o custo proporcional junto com a moeda estrangeira entre contas próprias, inclusive no trânsito, sem resultado cambial sobre o principal na mesma moeda.
