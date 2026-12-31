# UX-44 — Alterações em orçamentos recorrentes

**Opção B aprovada** · v1.1 · 31/12/2026 · [Etapa 9](INDEX.md)

## Decisão de produto

Ao mudar o limite base de uma categoria de [orçamento recorrente](../features/FEATURE-12.md), como distinguir um gasto excepcional de uma mudança permanente no planejamento?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Somente o período escolhido | Alterar o mês selecionado. Para mudar a regra recorrente, editar o cadastro do orçamento em separado. | Reduz o risco de aplicar uma exceção aos meses seguintes. Exige outra operação para ajustes duradouros. |
| B · Escolher o alcance na revisão | Oferecer “Só este período” ou “A partir deste período” na mesma tela. Mostrar os períodos afetados antes de confirmar. | Facilita programar mudanças. Exige proteger exceções e reajustes futuros de uma alteração involuntária. |

**Opção B aprovada em 31/12/2026.** Exigir escolha explícita do alcance. Preservar períodos anteriores, exceções individuais já confirmadas e reajustes posteriores. Mostrar onde a alteração termina e solicitar nova revisão se o plano mudar durante o preenchimento.

## Fluxo aprovado

- Separar o limite base, o ajuste excepcional, a margem positiva trazida e os [remanejamentos](12-orcamento.md). Mostrar o total disponível antes e depois. Manter remanejamentos restritos ao período original.
- Aplicar a alteração recorrente até o próximo reajuste já programado para a categoria ou o fim do orçamento. Se houver conflito com uma exceção no período escolhido, pedir decisão antes de substituir qualquer valor.
- Quando o acúmulo estiver ativo, mostrar também o efeito indireto sobre a margem transportada. Uma alteração limitada a um mês pode mudar a margem seguinte sem mudar o limite base dos outros meses. Não transportar excessos.
- Revalidar autorização e versão no servidor. Preservar despesas reconhecidas, liquidações, metas e reservas. Não criar entradas de caixa. Reavaliar os [alertas do orçamento](32-alertas-planejamento.md) usando o limite efetivo confirmado.

A [PB-32](../contracts/32-rateios.md) define a revisão e a [MD-12](../data-model/12-planejamento.md) preserva as versões. Começar sem alcance selecionado.

## Exemplo fictício

O limite mensal é R$ 500 e já há um reajuste para R$ 650 em julho. Com acúmulo desligado, mudar abril para R$ 600 somente naquele mês mantém maio e junho em R$ 500. Escolher “A partir deste período” aplica R$ 600 de abril a junho. Julho continua em R$ 650 nas duas situações.
