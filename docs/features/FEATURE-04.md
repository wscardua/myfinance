# FEATURE 04 — TRANSFERÊNCIAS

**V1.0 · escopo funcional aprovado** · v1.4 · 30/12/2026 · [Índice](../INDEX.md)

- Transferências entre contas próprias. A [PB-06](../contracts/06-operacoes.md) reúne as duas pontas e a tarifa adicional da transferência imediata na mesma moeda em uma operação atômica.
- Transferências na mesma moeda.
- Transferências com conversão cambial.
- Registro de tarifas e impostos.
- Transferências previstas e realizadas.
- Conciliação de origem e destino. Se o crédito chegar primeiro, manter a divergência visível até a confirmação da saída. A [PB-28](../contracts/28-transferencias.md) permite confirmar manualmente uma transferência integral em reais sem encargos.
- Estorno de transferências.

Transferências entre contas próprias não devem gerar receitas
ou despesas indevidas.

[Catálogo](INDEX.md)

## Decisão aprovada · 30/12/2026

[RN-01.02](../business-rules/01-nucleo-financeiro.md) — Transferir o custo proporcional junto com a moeda estrangeira entre contas próprias, inclusive no trânsito, sem resultado cambial sobre o principal na mesma moeda.
