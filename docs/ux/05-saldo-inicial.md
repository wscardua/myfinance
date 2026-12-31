# UX-05 — Saldo inicial da primeira conta

**Opção B aprovada** · v1.1 · 30/12/2026 · [Etapa 9](INDEX.md)

## Decisão de experiência

Na configuração da [primeira conta](../features/FEATURE-02.md), usar como referência o saldo antes da primeira movimentação do dia escolhido. A decisão vale para contas independentes e subcontas com saldo próprio. A abertura de criptoativos segue a [PB-38](../contracts/38-abertura-cripto.md).

| Opção | Experiência | Benefício e risco |
|---|---|---|
| A · Preenchimento direto | Informar data e saldo. Consultar a ajuda se necessário. | Menos texto. O usuário pode informar o saldo de hoje e incluir novamente os gastos do mês. |
| B · Prévia na mesma tela | Mostrar o início do controle e oferecer ajuste para incluir histórico anterior. | Explica o efeito da data antes da revisão. Ocupa mais espaço quando há zoom. |

![Comparação do preenchimento direto com a prévia de abertura](05-saldo-inicial.png)

**Opção B aprovada em 30/12/2026.** No [exemplo ilustrado](05-saldo-inicial.svg), os R$ 1.200,00 são o saldo de abertura de dezembro e ficam fora das receitas. Uma compra de R$ 50 em 1º de dezembro reduz o saldo para R$ 1.150,00. Uma compra de novembro já considerada na abertura não deve ser descontada novamente.

## Fluxo aprovado e verificações futuras

- Para incluir novembro, voltar ao campo de data e solicitar o saldo correspondente ao novo início. Preservar o rascunho anterior até a substituição confirmada. Não projetar um saldo histórico a partir do saldo atual.
- Se o [extrato](../contracts/07-importacoes.md) contiver movimentos anteriores ao corte, destacá-los para revisão antes da aplicação. Preservar movimentos liquidados e respeitar [períodos fechados](../adr/ADR-042.md).
- O motor financeiro calcula a prévia na moeda da conta com precisão decimal. O servidor revalida conta, acesso, data e versão. Usar a [PB-17](../contracts/17-configuracao.md) para revisar dependências e exigir confirmação antes de aplicar. Adiar não grava saldo zero.
- Verificar saldo zero, negativo, mudança de data, primeira movimentação do dia e confirmação repetida. Respeitar a ocultação de valores também na prévia. Com zoom, empilhar os campos e manter o acesso por teclado.

**Histórico · 30/12/2026.** Aprovada a prévia na própria tela. O rascunho segue a [PB-17](../contracts/17-configuracao.md), a abertura confirmada segue a [MD-05](../data-model/05-contas.md) e a revisão de linhas anteriores segue a [PB-07](../contracts/07-importacoes.md).
