# UX-09 — Conferência de fatura revisada

**Opção B aprovada** · v1.2 · 31/12/2026 · [Etapa 9](INDEX.md)

## Decisão de experiência

Quando o emissor altera uma fatura já confirmada, qual informação deve aparecer primeiro? Em ambas as alternativas, manter visíveis o total vigente, os pagamentos já registrados e o saldo em aberto da [fatura](../features/FEATURE-09.md), respeitando a ocultação de valores.

| Opção | Primeira tela | Benefício e risco |
|---|---|---|
| A · Fatura completa | Listar as cobranças e créditos atuais e oferecer acesso à versão anterior. | Facilita conferir o extrato inteiro. Encontrar uma alteração em uma lista longa exige comparar versões manualmente. |
| B · Alterações em destaque | Mostrar o que entrou, saiu ou mudou e oferecer a fatura completa. | Ajuda a entender o novo saldo. Uma comparação incompleta pode ocultar mudanças importantes. |

![Comparação das duas formas de apresentar um estorno após pagamento parcial](09-fatura.png)

**Opção B aprovada em 31/12/2026.** No [exemplo](09-fatura.svg), o estorno de R$ 100 reduz a fatura de R$ 1.000 para R$ 900. Os R$ 400 já pagos permanecem registrados e restam R$ 500 a pagar. O estorno não constitui um segundo pagamento.

## Fluxo e contrato aprovados

- Comparar a versão que o usuário estava conferindo com a vigente. Ao abrir diretamente, usar a versão anterior como referência e identificar as duas revisões. Sem versão anterior, abrir a composição vigente. Se a comparação não for confiável, explicar a limitação e oferecer a conferência integral autorizada.
- Usar na [PB-09](../contracts/09-liquidacoes.md) uma consulta de diferenças por espaço, fatura e revisões. Usar a identidade de origem dos itens na [MD-10](../data-model/10-faturas.md). Revalidar acesso a ambas as versões e aos recursos derivados. O motor financeiro devolve totais e saldo atual. Não deduzir correspondências apenas por data e valor.
- Identificar também mudanças de vencimento e trocas de itens com total idêntico. Usar texto além da cor, permitir navegação por teclado e preservar a ocultação de valores na comparação.
- Se a versão mudar durante o registro, interromper a confirmação e solicitar nova conferência. Preservar pagamentos liquidados e não aplicar automaticamente eventual crédito excedente. Conferir esses casos e a reimportação sem alterações antes da entrega.

Na [UX-34](34-primeira-fatura.md), comparar ciclos previstos e informados pelo emissor. Exibir os efeitos em cada fatura envolvida antes de confirmar. Preservar parcelas pagas e evitar uma segunda compra.

**Histórico · 31/12/2026.** Aprovada a opção B. A composição completa permanece acessível e a comparação não altera a fatura.
