# UX-08 — Pagamento ou recebimento abaixo do valor em aberto

**Opção B aprovada** · v1.1 · 31/12/2026 · [Etapa 9](INDEX.md)

## Decisão de experiência

Ao registrar um pagamento ou recebimento manual de um compromisso da [FEATURE 08](../features/FEATURE-08.md), como distinguir um valor que permanece em aberto de um desconto concedido?

| Opção | Primeira ação | Benefício e risco |
|---|---|---|
| A · Tipo primeiro | Escolher pagamento integral, parcial ou com ajustes antes de informar o valor. | Útil para quem já conhece a classificação. Exige escolher antes de ver a diferença. |
| B · Valor primeiro | Informar quanto entrou ou saiu. Se o montante for menor, perguntar o destino da diferença. | Permite decidir com os valores à vista. É preciso evitar que uma escolha automática encerre a dívida indevidamente. |

![A mesma conta de mil reais após o usuário indicar que ainda deve cinquenta reais](08-diferenca.png)

**Opção B aprovada em 31/12/2026.** Começar sem escolha marcada. A [ilustração](08-diferenca.svg) mostra a tela após a escolha do usuário. Nos recebimentos, oferecer “Ainda tenho a receber” e “Concedi desconto”, além de outra composição. Permitir corrigir o valor antes de revisar.

## Fluxo aprovado e verificações futuras

- O motor financeiro calcula a diferença na moeda do compromisso. Se o valor mudar, refazer a comparação e limpar a decisão anterior. Exigir destinação explícita antes da confirmação. Manter valores protegidos conforme a preferência de privacidade e permitir seleção pelo teclado e anunciar as opções ao leitor de tela.
- Na [PB-09](../contracts/09-liquidacoes.md), uma baixa parcial simples de R$ 950,00 sobre R$ 1.000,00 deixa R$ 50,00 em aberto. Manter a confirmação direta quando o servidor validar todos os critérios de simplicidade.
- Se o desconto quitar o compromisso, exigir PreviewSettlement com caixa de R$ 950,00, baixa de R$ 1.000,00 e [desconto separado](../adr/ADR-038.md) de R$ 50,00. Mostrar saldo em aberto zero e exigir ConfirmSettlement. Outras composições seguem a prévia com os componentes discriminados.
- Conferir ambas as direções, desconto parcial com valor remanescente, mudança concorrente do compromisso e repetição da confirmação. Preservar um único movimento de caixa. Registrar uma baixa não inicia uma transferência bancária.

**Histórico · 31/12/2026.** Aprovada a opção B para pagamentos e recebimentos manuais. Registrar a composição confirmada conforme a [MD-09](../data-model/09-compromissos.md).
