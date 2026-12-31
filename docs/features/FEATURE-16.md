# FEATURE 16 — SIMULADOR DE DECISÕES

**V1.0 · escopo funcional aprovado** · v1.8 · 31/12/2026 · [Índice](../INDEX.md)

DIFERENCIAL INTELIGENTE CONFIRMADO.

- Compras à vista ou parceladas. Na [UX-11](../ux/11-simulacao.md), comparar sem compra, à vista e parcelado na mesma base. Mostrar o custo integral, as parcelas fora do período e os saldos mensais. Apurar déficits pela série diária. Manter as hipóteses independentes e salvar somente a pedido.
- Novos compromissos.
- Reduções ou aumentos de renda.
- Despesas extraordinárias.
- Alterações cambiais.
- Comparação de cenários. Identificar separadamente a [pontuação de saúde financeira](FEATURE-27.md) observada e a simulada. Preservar a série histórica ao salvar uma simulação.
- Impacto nos objetivos.
- Explicações personalizadas.
- Salvamento de simulações. A [MD-11](../data-model/11-simulacoes.md) preserva hipóteses, fontes, datas, métodos e resultados de cada versão salva. Reabrir exige revalidar o acesso às fontes. Recalcular somente a pedido e salvar a atualização em nova versão, sem alterar os fatos observados.

Na [UX-42](../ux/42-simulacoes-salvas.md), se o espaço e a simulação continuarem acessíveis, permitir iniciar outra simulação com hipóteses ainda autorizadas e comprovadamente independentes das fontes restritas. Solicitar nova seleção de fontes. Omitir campos de origem incerta e impedir comparações que revelem dados revogados. Recalcular e salvar somente a pedido, com identidade própria conforme a [PB-13](../contracts/13-projecoes.md).

Nenhuma simulação deverá alterar os registros financeiros reais.

A [PB-12](../contracts/12-antecipacao.md) permite usar a seleção de parcelas e o desconto simulado como rascunho. Preservar o registro manual independente. Exigir nova conferência das condições do emissor e confirmação explícita antes de alterar o cronograma.

**[Questão 8 aprovada · 30/12/2026](PENDING.md).** Comparar o cronograma original das [parcelas do cartão](FEATURE-09.md) com antecipações totais ou parciais. Exibir valor das parcelas selecionadas, desconto informado, valor líquido, economia nominal em valor e percentual e impacto nas faturas atual e futuras e no [fluxo de caixa](FEATURE-13.md). A simulação não executa operações bancárias.

[Catálogo](INDEX.md)
