# FEATURE 16 — SIMULADOR DE DECISÕES

**V1.0 · escopo funcional aprovado** · v1.6 · 30/12/2026 · [Índice](../INDEX.md)

DIFERENCIAL INTELIGENTE CONFIRMADO.

- Compras à vista ou parceladas.
- Novos compromissos.
- Reduções ou aumentos de renda.
- Despesas extraordinárias.
- Alterações cambiais.
- Comparação de cenários. Identificar separadamente a [pontuação de saúde financeira](FEATURE-27.md) observada e a simulada. Preservar a série histórica ao salvar uma simulação.
- Impacto nos objetivos.
- Explicações personalizadas.
- Salvamento de simulações. A [MD-11](../data-model/11-simulacoes.md) preserva hipóteses, fontes, datas, métodos e resultados de cada versão salva. Reabrir exige revalidar o acesso às fontes. Recalcular somente a pedido e salvar a atualização em nova versão, sem alterar os fatos observados.

Nenhuma simulação deverá alterar os registros financeiros reais.

A [PB-12](../contracts/12-antecipacao.md) permite usar a seleção de parcelas e o desconto simulado como rascunho. Preservar o registro manual independente. Exigir nova conferência das condições do emissor e confirmação explícita antes de alterar o cronograma.

**[Questão 8 aprovada · 30/12/2026](PENDING.md).** Comparar o cronograma original das [parcelas do cartão](FEATURE-09.md) com antecipações totais ou parciais. Exibir valor das parcelas selecionadas, desconto informado, valor líquido, economia nominal em valor e percentual e impacto nas faturas atual e futuras e no [fluxo de caixa](FEATURE-13.md). A simulação não executa operações bancárias.

[Catálogo](INDEX.md)
