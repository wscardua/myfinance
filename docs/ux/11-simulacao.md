# UX-11 — Comparação de compras à vista e parceladas

**Opção B aprovada** · v1.2 · 31/12/2026 · [Etapa 9](INDEX.md)

## Decisão de experiência

Ao comparar formas de pagamento no [simulador](../features/FEATURE-16.md), como mostrar o custo total e o efeito sobre o fluxo de caixa?

| Opção | Apresentação | Benefício e risco |
|---|---|---|
| A · Uma opção por vez | Alternar entre as hipóteses e consultar a projeção original separadamente. | Ocupa menos espaço. Exige lembrar os valores ao alternar. |
| B · Comparação direta | Mostrar sem compra, à vista e parcelado para os mesmos meses. | Expõe a diferença entre custo e disponibilidade de caixa. Exige adaptar a tabela ao zoom e a janelas estreitas. |

![Comparação de uma compra de notebook à vista e em três parcelas](11-simulacao.png)

**Opção B aprovada em 31/12/2026.** No [exemplo fictício](11-simulacao.svg), pagar R$ 1.200 à vista deixa janeiro com saldo de −R$ 200. Três parcelas mensais de R$ 420 a partir de janeiro deixam R$ 580 no fim desse mês e custam R$ 60 a mais no total. Os saldos de fechamento não revelam eventuais déficits em outros dias.

## Fluxo e contrato aprovados

- Na [PB-13](../contracts/13-projecoes.md), usar ComparePurchaseOptions de Planning que receba o espaço, a referência da projeção, o cenário, a data e o valor à vista e o cronograma de pagamentos. Usar a mesma base autorizada, moeda, filtros e período para as três colunas. As hipóteses são alternativas independentes.
- Calcular no servidor custos totais, diferença, saldos mensais e déficits com precisão decimal. Incluir no custo as parcelas além do período e indicar quantas ficam fora da tabela. Em caso de dados insuficientes, indicar a lacuna. Não substituir saldo ausente por zero.
- Identificar a simulação em todas as visualizações. Com zoom, agrupar os três valores por mês com rótulos explícitos. Preservar a ocultação de valores e a leitura por teclado e leitor de tela.
- Salvar apenas por escolha do usuário conforme a [MD-11](../data-model/11-simulacoes.md). Não criar compras, movimentações ou compromissos. Verificar vencimentos fora do período, déficit entre fechamentos, perda de acesso e expiração da base antes de comparar.

Na [UX-42](42-simulacoes-salvas.md), se uma conta ficar indisponível, limpar as curvas, totais, diferenças e explicações dependentes. Oferecer uma simulação em branco ou iniciar outra somente com os campos liberados pelo servidor. Nenhuma alternativa recupera a comparação anterior.

**Histórico · 31/12/2026.** Aprovada a comparação direta das três alternativas. Usar indicadores diários mesmo quando a tabela exibir apenas fechamentos mensais.
