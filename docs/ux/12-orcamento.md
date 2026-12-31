# UX-12 — Replanejamento do orçamento por categoria

**Opção B aprovada** · v1.2 · 31/12/2026 · [Etapa 9](INDEX.md)

## Decisão de experiência

Uma categoria ultrapassou o limite e outra tem margem. Como redistribuir o orçamento do período mantendo o total planejado na [FEATURE 12](../features/FEATURE-12.md)?

| Opção | Experiência | Benefício e risco |
|---|---|---|
| A · Editar limites | Informar os dois novos limites e revisar o total. | Dá controle direto sobre cada limite. Exige calcular os dois valores e corrigir eventuais diferenças. |
| B · Remanejar entre categorias | Escolher a origem e o destino, informar um valor e revisar os dois limites calculados pelo servidor. | Mantém o total por construção. Usar a margem sem considerar necessidades futuras pode apertar a categoria de origem. |

![Duas maneiras de ajustar os limites de Alimentação e Lazer](12-orcamento.png)

**Opção B aprovada em 31/12/2026.** No [exemplo](12-orcamento.svg), Alimentação gastou R$ 680 de R$ 600. Lazer gastou R$ 150 de R$ 300. Ao remanejar R$ 80, os limites passam a R$ 680 e R$ 220. Sobram R$ 70 de margem em Lazer. O ajuste é opcional e o excesso original permanece no histórico.

## Fluxo e contrato aprovados

- Limitar o ajuste ao período escolhido. Preservar o limite base recorrente e discriminar a margem acumulada, o ajuste do período e a despesa por competência. Se houver acúmulo ativo, mostrar o impacto no valor a transportar. Não reclassificar gastos nem movimentar dinheiro.
- Em Planning, usar PreviewBudgetReallocation com espaço, orçamento, período, versões, categorias distintas e valor decimal positivo na moeda do orçamento. Exibir antes e depois, margem remanescente e eventual excesso não coberto. Destacar gastos a classificar e dados incompletos sem atribuição arbitrária.
- ConfirmBudgetReallocation exige confirmação explícita e revalidação das permissões, versões e margem disponível. Aplicar os dois ajustes em uma única transação idempotente com histórico na [MD-12](../data-model/12-planejamento.md). Manter a [revisão de rateios](../contracts/32-rateios.md) independente.
- Verificar cobertura parcial, margem insuficiente, alteração concorrente, repetição da confirmação, privacidade dos valores e acesso por teclado. Confirmar que gastos, reservas e caixa permanecem iguais.

Para mudar a base de uma categoria, seguir a [UX-44](../ux/44-orcamentos-recorrentes.md). Exibir os remanejamentos existentes separadamente, sem repeti-los na nova regra.

**Histórico · 31/12/2026.** Aprovada a opção B. O [contrato de remanejamento](../contracts/32-rateios.md) trata os limites separadamente dos rateios de fatos financeiros.
