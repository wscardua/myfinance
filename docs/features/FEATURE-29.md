# FEATURE 29 — GESTÃO MULTIMOEDAS

**V1.0 · escopo funcional aprovado** · v1.6 · 30/12/2026 · [Índice](../INDEX.md)

Capacidade estrutural obrigatória desde a primeira versão.

- Cadastro administrativo de moedas.
- Códigos ISO 4217.
- Moeda de referência por workspace.
- Contas independentes em diferentes moedas.
- Contas na mesma instituição com moedas diferentes.
- [Agrupamento de subcontas](FEATURE-02.md) na mesma moeda ou em moedas diferentes, em instituições globais ou privadas do workspace. Manter subtotais por moeda apenas para contas autorizadas e incluídas. Aplicar a [consolidação por indicador](../adr/ADR-035.md) e a [contingência cambial](../adr/ADR-036.md) ao exibir um total convertido. Preservar valores liquidados e evitar contar a conta principal novamente.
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

**Distinguir**

- Moeda da conta.
- Moeda da operação.
- Moeda de liquidação.
- Moeda de referência.

A alteração da cotação atual não poderá modificar retroativamente
o valor efetivamente liquidado em uma operação histórica.

[Gestão cambial aprovada](../adr/ADR-031.md) · [Questões de refinamento](PENDING.md)

[Catálogo](INDEX.md)

## Decisão aprovada · 27/12/2026

[ADR-087](../adr/ADR-087.md) · ARQ-06.32 — agendamento diário e supervisão administrativa das coletas cambiais já previstas.

## Decisão aprovada · 30/12/2026

[RN-01.02](../business-rules/01-nucleo-financeiro.md) — Manter custo médio móvel por conta e moeda, preservar cada aquisição e consolidar apenas posições autorizadas pela média ponderada. Indicar quando o histórico for insuficiente.
