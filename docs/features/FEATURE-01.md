# FEATURE 01 — DASHBOARD FINANCEIRO

**V1.0 · escopo funcional aprovado** · v1.32 · 30/12/2026 · [Índice](../INDEX.md)

- [Ocultar valores pelo cabeçalho](../adr/ADR-265.md) em indicadores, gráficos, tabelas acessíveis e detalhes. Manter a ocultação ao navegar para outras consultas.
- [Iniciar com os valores ocultos](../adr/ADR-266.md) antes de exibir ou anunciar o dashboard a cada abertura do desktop.
- [Ocultar os valores do dashboard antes da primeira exibição ou leitura](../adr/ADR-279.md) ao reabrir a janela pela bandeja ou barra de menus.
- [Ocultar os valores ao restaurar a janela minimizada](../adr/ADR-280.md) antes de exibir ou anunciar os saldos. Alternar o foco sem minimizar preserva a visibilidade.
- [Ocultar os valores do dashboard ao trocar de workspace](../adr/ADR-267.md), inclusive ao retornar a um espaço já visitado.
- [Lembrete opcional de configuração inicial](../adr/ADR-371.md) apenas para o titular do progresso pendente no espaço pessoal. Oferecer “Continuar configuração” e “Dispensar” sem bloquear o painel. Remover automaticamente ao concluir. Excluir [etapas opcionais puladas](../adr/ADR-374.md) das pendências que geram o lembrete.
- Manter o lembrete desativado ao [acessar etapas opcionais após a conclusão](../adr/ADR-375.md).
- [Dispensar o lembrete de configuração](../adr/ADR-372.md). Informar onde continuar e respeitar a dispensa nas próximas sessões e nos demais dispositivos.
- A [PB-22](../contracts/22-dashboard.md) permite exibir blocos independentes e repetir a consulta de uma seção no mesmo corte. Bloquear o painel se a sessão ou o acesso ao workspace não puderem ser validados. Remover resultados e totais dependentes de uma fonte revogada.
- Saldos por conta e instituição.
- Saldo consolidado multimoedas.
- Receitas e despesas por período. A [MD-17](../data-model/17-indicadores.md) prevê resumos diários reconstruíveis de receitas e despesas por recurso, moeda, categoria e regime. Revalidar o acesso antes de exibir cada resultado. Se o resumo incluir dados sem autorização, consultar apenas os fatos autorizados na origem.
- Saldo disponível e comprometido. Conforme a [UX-03](../ux/03-dashboard.md), a ordem padrão começa pelo saldo livre com data de corte e próximos vencimentos. Exibir o resultado realizado do período em seguida. Manter as preferências pessoais e iniciar com valores ocultos.
- Próximos vencimentos.
- Evolução financeira.
- Distribuição das despesas por categoria.
- Acompanhamento dos orçamentos.
- Acompanhamento das metas.
- [Usar Recharts nos gráficos financeiros](../adr/ADR-358.md). Adaptar os componentes à largura disponível e aos temas claro e escuro. Preservar os valores decimais originais nos detalhes e nas tabelas acessíveis.
- [Gráfico integrado de fluxo de caixa](../adr/ADR-241.md) com linha contínua para o realizado, tracejada para o projetado e marcador vertical de referência. Identificar as séries na legenda, nos detalhes de cada ponto e na tabela acessível. Preservar o histórico se a projeção estiver indisponível.
- [Adaptar o desenho de séries extensas à largura disponível](../adr/ADR-359.md). Identificar a visão resumida, permitir ampliar um intervalo pelo teclado e preservar extremos, déficits breves e a transição entre realizado e projetado.
- [Selecionar um intervalo por datas ou arraste no gráfico](../adr/ADR-360.md). Ampliar ao concluir o arraste, sincronizar as datas e permitir ajustes pelo teclado ou calendário. Oferecer “Ver período completo”.
- [Aplicar período ao dashboard](../adr/ADR-361.md). Mostrar as datas junto ao comando e atualizar gráficos, consultas e indicadores somente após a ação explícita. Preservar os demais filtros e cenários autorizados.
- [Desfazer a última alteração de período pelo gráfico](../adr/ADR-362.md). Guardar em memória apenas as datas anteriores. Descartá-las após o uso, ao mudar manualmente o período geral, sair do dashboard, trocar de workspace ou encerrar a sessão.
- [Atalhos de período no dashboard](../adr/ADR-363.md). Oferecer “Mês atual”, “Mês anterior”, “Ano atual” e “Período personalizado”. Mostrar as datas antes de aplicar. Aplicar um atalho descarta a referência de desfazer do gráfico.
- [Configurar o período inicial](../adr/ADR-364.md) por usuário e workspace. Usar “Mês atual” na ausência de escolha. Permitir também “Mês anterior” e “Ano atual”. Resolver as datas no fuso financeiro do workspace a cada nova sessão. Consultas pontuais preservam o padrão.
- [Sincronizar o período inicial entre dispositivos](../adr/ADR-365.md). Recuperar o atalho na nova sessão após autenticação e validação de acesso ao workspace. Preservar os filtros temporários das sessões abertas.
- [Comparação opcional de cenários](../adr/ADR-242.md). Exibir o provável por padrão e permitir sobrepor o otimista, o pessimista ou ambos. Distinguir as projeções por traços e rótulos, preservando uma única série realizada.
- [Déficits projetados](../adr/ADR-243.md). Destacar saldos negativos no gráfico e na tabela. Para cada cenário visível afetado, mostrar a primeira data negativa e o menor saldo com sua data no período selecionado.
- [Painel lateral de composição do saldo projetado](../adr/ADR-244.md) em modo de leitura, acessível pelo resumo de déficits, gráfico e tabela. Preservar os filtros ao fechar ou abrir o fluxo de caixa completo.
- Indicadores inteligentes. Apresentar o [índice de saúde financeira](FEATURE-27.md), sua evolução e o detalhamento por dimensão. Sinalizar dados insuficientes sem exibir uma pontuação geral.
- [Cores por finalidade](../adr/ADR-240.md) nos dois temas. Distinguir saldos positivos e negativos também por sinais e rótulos. Usar azul nas ações principais e âmbar nos avisos.
- Alertas.
- [Personalizar dashboard](../adr/ADR-366.md) por usuário e workspace. Permitir mostrar, ocultar, mover para cima ou para baixo e restaurar a disposição padrão dos indicadores opcionais autorizados. Oferecer controles por teclado e preservar a ocultação de valores.
- [Sincronizar a disposição dos indicadores entre dispositivos](../adr/ADR-367.md). Adaptar as colunas à largura disponível, preservando a ordem escolhida, a sequência de leitura e a ocultação de valores.
- [Novos indicadores opcionais em dashboards personalizados](../adr/ADR-368.md). Sinalizar o botão “Personalizar dashboard” e usar o selo “Novo” na lista. Preservar a disposição personalizada até o usuário escolher o que adicionar.
- [Retirada do selo “Novo” por indicador](../adr/ADR-369.md). Oferecer “Adicionar ao dashboard”, “Marcar como visto” e “Marcar todos como vistos”. Abrir a lista preserva os selos. Marcar como visto mantém a disposição e permite inclusão posterior.
- [Sincronizar as marcações de novidades entre dispositivos](../adr/ADR-370.md). Preservar a ordem e a visibilidade dos indicadores. Uma novidade dispensada permanece disponível para inclusão posterior sem repetir o selo.
- Destaques selecionados de acordo com o contexto do usuário.

[Catálogo](INDEX.md)
