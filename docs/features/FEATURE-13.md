# FEATURE 13 — FLUXO DE CAIXA E PROJEÇÕES

**V1.0 · escopo funcional aprovado** · v1.21 · 31/12/2026 · [Índice](../INDEX.md)

**Parcelamentos em andamento · [PB-30](../contracts/30-parcelamentos.md).** Incluir estimativas futuras somente após confirmação. Ao vincular a cobrança à fatura, usar o residual da fatura e retirar a previsão individual correspondente.

- Fluxo realizado.
- Fluxo previsto.
- [Apresentação integrada no dashboard](../adr/ADR-241.md) com séries distintas na mesma moeda e escala. Exibir data, valor, moeda e natureza do saldo em cada ponto e na tabela acessível. Manter as previsões separadas dos fatos realizados. Usar [Recharts](../adr/ADR-358.md) para apresentação e manter os cálculos no servidor.
- [Adaptar o desenho de séries extensas à largura disponível](../adr/ADR-359.md). Manter a série completa na tabela acessível e nos cálculos. A ampliação visual preserva o período usado por Planning para os indicadores de déficit.
- [Selecionar um intervalo por datas ou arraste no gráfico](../adr/ADR-360.md). Preservar os filtros, os cenários selecionados e os indicadores financeiros do período original durante a ampliação.
- [Aplicar período ao dashboard](../adr/ADR-361.md). Usar os dados completos do período aplicado para as consultas e os indicadores de déficit por cenário. Descartar respostas do período anterior.
- [Desfazer a última alteração de período pelo gráfico](../adr/ADR-362.md). Consultar o servidor para as datas restauradas com os demais filtros e cenários atuais autorizados. Descartar respostas tardias.
- [Atalhos de período no dashboard](../adr/ADR-363.md). Usar o fuso financeiro do workspace para definir meses e anos completos. Preservar as datas de efeito dos lançamentos e distinguir saldos realizados e projetados.
- Diferentes horizontes temporais. Na [UX-11](../ux/11-simulacao.md), comparar sem compra, à vista e parcelado na mesma base. Mostrar o custo integral, as parcelas fora do período e os saldos mensais. Apurar déficits pela série diária. Manter as hipóteses independentes e salvar somente a pedido.
- Recorrências.
- Compromissos futuros.
- Parcelamentos. Na [simulação de antecipação](FEATURE-16.md), deslocar apenas as parcelas selecionadas para a fatura de destino do cenário e aplicar o desconto informado uma vez. Preservar a projeção original até o registro confirmado e evitar somar parcelas já incluídas em faturas.
- A [PB-12](../contracts/12-antecipacao.md) preserva a projeção original até a confirmação da antecipação. Abrir ou descartar o rascunho não altera o fluxo de caixa.
- Estimativas de despesas variáveis.
- A [PB-13](../contracts/13-projecoes.md) entrega o realizado e o cenário provável na abertura. Consultar os cenários opcionais sob demanda, com os mesmos filtros, corte de conhecimento e versões das fontes.
- [Cenários provável, otimista e pessimista](../adr/ADR-242.md). Mostrar juntos os saldos selecionados para a mesma data no gráfico e em colunas distintas na tabela acessível. Manter a mesma moeda e escala, sem somar cenários.
- [Identificação de déficits](../adr/ADR-243.md). Planning fornece a primeira data com saldo abaixo de zero e o menor saldo projetado com sua data por cenário e período autorizados. Distinguir saldo zero de projeção indisponível.
- [Composição do saldo projetado](../adr/ADR-244.md) por data, cenário e moeda. Mostrar saldo de partida, entradas, saídas e saldo projetado com os valores fornecidos por Planning. Separar compromissos e estimativas restantes. Manter os filtros ao navegar do painel para a tela completa.
- Consolidação multimoedas.
- Revisão contínua.

[Integração com o motor financeiro · ADR-045](../adr/ADR-045.md) · [Catálogo](INDEX.md)

**[Questão 7 aprovada · 30/12/2026](PENDING.md).** Usar a estimativa vigente da série ou o ajuste individual até conhecer o compromisso. Substituir a previsão da ocorrência pelo valor confirmado e, após cada baixa, projetar apenas o residual. Preservar o histórico liquidado e separar valores previstos e realizados.

## Decisão aprovada · 30/12/2026

No cenário provável, a [RN-02.01](../business-rules/02-planejamento.md) parte do caixa realizado. Sem nova data prevista, incluir o residual a pagar vencido uma única vez no primeiro dia projetado e listar o residual a receber vencido fora do saldo. Usar a nova data prevista quando informada, preservando o vencimento original. Identificar a hipótese na composição do saldo. A projeção não gera baixas.

**Cenários aprovados · 30/12/2026.** Conforme a [RN-02.02](../business-rules/02-planejamento.md), para despesas variáveis com estimativa histórica, Financial fornece mínimo, média aritmética e máximo das três últimas ocorrências comparáveis, autorizadas e integralmente liquidadas da mesma série e moeda. Planning aplica esses valores aos cenários otimista, provável e pessimista, respectivamente. Preservar ajustes manuais e substituir a previsão pelo residual confirmado em todos os cenários.
