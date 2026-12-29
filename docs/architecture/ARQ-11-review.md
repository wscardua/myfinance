# ARQ-11 — Revisão de encerramento

**Aguardando validação do proprietário · 150 questões deliberadas** · v1.0 · 29/12/2026 · [Estado do projeto](../PROJECT_STATUS.md)

## O que está em validação

A proposta é encerrar conceitualmente a [arquitetura dos clientes](ARQ-11-clients.md) e autorizar a abertura da ARQ-12, de infraestrutura e operações. Os detalhes de telas e critérios de aceite seguem para a especificação. A aprovação do conjunto ainda está pendente.

## Síntese para decisão

| Questões | Resultado para a V1.0 |
|---|---|
| 01 a 14 | Desktop Electron e portal administrativo React com componentes compartilhados, navegação e permissões próprias. |
| 15 a 29 | Proteger edições na troca de espaço, na perda de conexão e em conflitos. Conferir o resultado de gravações incertas antes de repetir operações. |
| 30 a 45 | Ocultar informações sensíveis e exigir revisão explícita da proposta financeira selecionada. |
| 46 a 58 | Interface em português brasileiro, formatos regionais selecionáveis e tratamento de ambiguidades nas importações. |
| 59 a 72 | Distribuição gradual do desktop, verificação da versão, proteção de trabalho em andamento e recuperação de falhas. |
| 73 a 114 | Usuário acompanha chamados e sugestões. O administrador geral atende diretamente e tem acesso exclusivo à análise de feedback. |
| 115 a 123 | Acessibilidade, zoom e separação de dados do servidor e estado visual. Tecnologia móvel adiada. |
| 124 a 135 | Gráficos, períodos e preferências do dashboard por usuário e espaço. |
| 136 a 150 | Configuração inicial assistida ou manual, retomada privada, revisão de propostas e resumo único do resultado. |

## Regras que prevalecem

- O [ADR-345](../adr/ADR-345.md) substitui quatro decisões e ajusta cinco entre ARQ-11.101 e ARQ-11.109. Na V1.0, o administrador geral trata todos os chamados em uma lista, sem atribuição, transferência ou revisor. O [feedback de IA](../adr/ADR-234.md) permanece separado de suporte e sugestões.
- O [MFA](../adr/ADR-192.md) permanece como melhoria futura, inclusive para administração. O [cliente móvel](../adr/ADR-354.md) fica fora da V1.0.
- O servidor revalida permissões por workspace e recurso. O motor financeiro calcula os efeitos. Manter [prévia versionada e confirmação explícita](../adr/ADR-046.md) para propostas financeiras e respeitar a [revisão arquitetural aprovada](REVIEW.md).

## Pendências e riscos

A aprovação conceitual não comprova o funcionamento dos clientes. As [lacunas L08 e L10](GAPS.md) seguem abertas. Verificar formatos, precisão e datas nas importações e validar instalação, atualização e recuperação por plataforma. Coordenar a distribuição do Electron com a ARQ-12. O dimensionamento de produção e o benchmark de embeddings continuam pendentes.

Adiar o encerramento faz sentido se houver decisão estrutural pendente que altere os clientes ou seus contratos. Para os demais detalhes, a recomendação é usar as etapas de refinamento funcional e design previstas no roteiro.

## Rastreabilidade

| Questão | Registro | Situação na V1.0 |
|---|---|---|
| ARQ-11.01 | [ADR-236 — Biblioteca interna de componentes React compartilhados](../adr/ADR-236.md) | Deliberada |
| ARQ-11.02 | [ADR-237 — Tailwind CSS e shadcn/ui na biblioteca compartilhada](../adr/ADR-237.md) | Deliberada |
| ARQ-11.03 | [ADR-238 — Modos Claro, Escuro e Sistema no desktop e no portal administrativo](../adr/ADR-238.md) | Deliberada |
| ARQ-11.04 | [ADR-239 — Sincronização da aparência por usuário e aplicativo](../adr/ADR-239.md) | Deliberada |
| ARQ-11.05 | [ADR-240 — Cores por finalidade no desktop e no portal administrativo](../adr/ADR-240.md) | Deliberada |
| ARQ-11.06 | [ADR-241 — Gráfico integrado de fluxo de caixa realizado e projetado](../adr/ADR-241.md) | Deliberada |
| ARQ-11.07 | [ADR-242 — Comparação opcional de cenários no fluxo de caixa](../adr/ADR-242.md) | Deliberada |
| ARQ-11.08 | [ADR-243 — Destaque e resumo de déficits projetados por cenário](../adr/ADR-243.md) | Deliberada |
| ARQ-11.09 | [ADR-244 — Painel lateral de composição do saldo projetado](../adr/ADR-244.md) | Deliberada |
| ARQ-11.10 | [ADR-245 — Barra lateral esquerda recolhível no desktop](../adr/ADR-245.md) | Deliberada |
| ARQ-11.11 | [ADR-246 — Navegação do desktop organizada por tarefa](../adr/ADR-246.md) | Deliberada |
| ARQ-11.12 | [ADR-247 — Expansão independente dos grupos da barra lateral](../adr/ADR-247.md) | Deliberada |
| ARQ-11.13 | [ADR-248 — Preferências locais da barra lateral por usuário e workspace](../adr/ADR-248.md) | Deliberada |
| ARQ-11.14 | [ADR-249 — Continuidade da seção autorizada ao trocar de workspace](../adr/ADR-249.md) | Deliberada |
| ARQ-11.15 | [ADR-250 — Alterações não salvas ao trocar de workspace](../adr/ADR-250.md) | Deliberada |
| ARQ-11.16 | [ADR-251 — Verificação automática de salvamento após reconexão](../adr/ADR-251.md) | Deliberada |
| ARQ-11.17 | [ADR-252 — Verificação de salvamentos pendentes ao reabrir o desktop](../adr/ADR-252.md) | Deliberada |
| ARQ-11.18 | [ADR-253 — Remoção de referências pendentes ao sair da conta](../adr/ADR-253.md) | Deliberada |
| ARQ-11.19 | [ADR-254 — Referências pendentes quando a sessão expira por tempo](../adr/ADR-254.md) | Deliberada |
| ARQ-11.20 | [ADR-255 — Remoção de referências após encerramento remoto da sessão](../adr/ADR-255.md) | Deliberada |
| ARQ-11.21 | [ADR-256 — Remoção seletiva de referências após revogação de acesso](../adr/ADR-256.md) | Deliberada |
| ARQ-11.22 | [ADR-257 — Escolha explícita após perda de acesso ao workspace ativo](../adr/ADR-257.md) | Deliberada |
| ARQ-11.23 | [ADR-258 — Retorno à lista autorizada após perda de acesso ao recurso aberto](../adr/ADR-258.md) | Deliberada |
| ARQ-11.24 | [ADR-259 — Atualização automática da tela de consulta após reconexão](../adr/ADR-259.md) | Deliberada |
| ARQ-11.25 | [ADR-260 — Preservação em memória de formulário ainda não enviado](../adr/ADR-260.md) | Deliberada |
| ARQ-11.26 | [ADR-261 — Comparação de edições concorrentes após reconexão](../adr/ADR-261.md) | Deliberada |
| ARQ-11.27 | [ADR-262 — Comparação de três valores em conflitos no mesmo campo](../adr/ADR-262.md) | Deliberada |
| ARQ-11.28 | [ADR-263 — Escolha explícita por campo conflitante](../adr/ADR-263.md) | Deliberada |
| ARQ-11.29 | [ADR-264 — Preservação de escolhas válidas ao renovar a comparação](../adr/ADR-264.md) | Deliberada |
| ARQ-11.30 | [ADR-265 — Ocultação de valores nas consultas do desktop](../adr/ADR-265.md) | Deliberada |
| ARQ-11.31 | [ADR-266 — Valores ocultos a cada abertura do desktop](../adr/ADR-266.md) | Deliberada |
| ARQ-11.32 | [ADR-267 — Valores ocultos a cada troca de workspace](../adr/ADR-267.md) | Deliberada |
| ARQ-11.33 | [ADR-268 — Exibição de valores restrita ao formulário financeiro](../adr/ADR-268.md) | Deliberada |
| ARQ-11.34 | [ADR-269 — Ocultação individual de descrições e observações](../adr/ADR-269.md) | Deliberada |
| ARQ-11.35 | [ADR-270 — Privacidade na lista de anexos de lançamentos](../adr/ADR-270.md) | Deliberada |
| ARQ-11.36 | [ADR-271 — Confirmação por abertura de documento original](../adr/ADR-271.md) | Deliberada |
| ARQ-11.37 | [ADR-272 — Confirmação de exportação com privacidade ativa](../adr/ADR-272.md) | Deliberada |
| ARQ-11.38 | [ADR-273 — Lembrete de privacidade junto ao download do ZIP](../adr/ADR-273.md) | Deliberada |
| ARQ-11.39 | [ADR-274 — Exibição individual de mensagens do assistente financeiro](../adr/ADR-274.md) | Deliberada |
| ARQ-11.40 | [ADR-275 — Revisão de proposta financeira com privacidade ativa](../adr/ADR-275.md) | Deliberada |
| ARQ-11.41 | [ADR-276 — Privacidade dos alertas financeiros dentro do desktop](../adr/ADR-276.md) | Deliberada |
| ARQ-11.42 | [ADR-277 — Notificações financeiras nativas opcionais no desktop](../adr/ADR-277.md) | Deliberada |
| ARQ-11.43 | [ADR-278 — Execução opcional em segundo plano ao fechar a janela](../adr/ADR-278.md) | Deliberada |
| ARQ-11.44 | [ADR-279 — Privacidade ao reabrir a janela pela bandeja ou barra de menus](../adr/ADR-279.md) | Deliberada |
| ARQ-11.45 | [ADR-280 — Privacidade ao restaurar uma janela minimizada](../adr/ADR-280.md) | Deliberada |
| ARQ-11.46 | [ADR-281 — Internacionalização do desktop e do portal administrativo](../adr/ADR-281.md) | Deliberada |
| ARQ-11.47 | [ADR-282 — Formato regional selecionável na V1.0](../adr/ADR-282.md) | Deliberada |
| ARQ-11.48 | [ADR-283 — Escolha explícita para números com separadores ambíguos](../adr/ADR-283.md) | Deliberada |
| ARQ-11.49 | [ADR-284 — Escolha explícita para datas ambíguas digitadas ou coladas](../adr/ADR-284.md) | Deliberada |
| ARQ-11.50 | [ADR-285 — Formatos regionais por coluna na importação de CSV e XLSX](../adr/ADR-285.md) | Deliberada |
| ARQ-11.51 | [ADR-286 — Reutilização de formatos regionais nos modelos de importação](../adr/ADR-286.md) | Deliberada |
| ARQ-11.52 | [ADR-287 — Correções locais e novas versões de modelos de importação](../adr/ADR-287.md) | Deliberada |
| ARQ-11.53 | [ADR-288 — Sugestão de versão compatível na importação manual](../adr/ADR-288.md) | Deliberada |
| ARQ-11.54 | [ADR-289 — Importação manual parcial com confirmação explícita](../adr/ADR-289.md) | Deliberada |
| ARQ-11.55 | [ADR-290 — Correção de linhas pendentes no aplicativo ou por reenvio](../adr/ADR-290.md) | Deliberada |
| ARQ-11.56 | [ADR-291 — Lote independente para linhas novas no reenvio](../adr/ADR-291.md) | Deliberada |
| ARQ-11.57 | [ADR-292 — Comparação de divergências em lançamentos já efetivados](../adr/ADR-292.md) | Deliberada |
| ARQ-11.58 | [ADR-293 — Reutilização da decisão de manter o registro atual](../adr/ADR-293.md) | Deliberada |
| ARQ-11.59 | [ADR-294 — Verificação automática e manual de atualizações do desktop](../adr/ADR-294.md) | Deliberada |
| ARQ-11.60 | [ADR-295 — Download manual ou automático de atualizações do desktop](../adr/ADR-295.md) | Deliberada |
| ARQ-11.61 | [ADR-296 — Instalação de atualizações opcionais do desktop](../adr/ADR-296.md) | Deliberada |
| ARQ-11.62 | [ADR-297 — Revisão guiada de pendências antes da instalação no desktop](../adr/ADR-297.md) | Deliberada |
| ARQ-11.63 | [ADR-298 — Atualizações obrigatórias do desktop conforme o risco](../adr/ADR-298.md) | Deliberada |
| ARQ-11.64 | [ADR-299 — Recuperação assistida de falhas de atualização do desktop](../adr/ADR-299.md) | Deliberada |
| ARQ-11.65 | [ADR-300 — Sugestão de instalador do desktop com escolha manual](../adr/ADR-300.md) | Deliberada |
| ARQ-11.66 | [ADR-301 — Sistemas e arquiteturas do desktop na V1.0](../adr/ADR-301.md) | Deliberada |
| ARQ-11.67 | [ADR-302 — Matriz de compatibilidade do desktop por lançamento](../adr/ADR-302.md) | Deliberada |
| ARQ-11.68 | [ADR-303 — Avisos por etapas de fim de suporte no desktop](../adr/ADR-303.md) | Deliberada |
| ARQ-11.69 | [ADR-304 — Distribuição gradual de atualizações opcionais do desktop](../adr/ADR-304.md) | Deliberada |
| ARQ-11.70 | [ADR-305 — Confirmação da liberação antes de instalar atualizações do desktop](../adr/ADR-305.md) | Deliberada |
| ARQ-11.71 | [ADR-306 — Aviso sobre versão retirada já instalada no desktop](../adr/ADR-306.md) | Deliberada |
| ARQ-11.72 | [ADR-307 — Rascunho de suporte a partir do aviso de versão retirada](../adr/ADR-307.md) | Deliberada |
| ARQ-11.73 | [ADR-308 — Indicador de respostas do suporte não lidas no desktop](../adr/ADR-308.md) | Deliberada |
| ARQ-11.74 | [ADR-309 — Notificações nativas opcionais de respostas do suporte](../adr/ADR-309.md) | Deliberada |
| ARQ-11.75 | [ADR-310 — Acompanhamento de sugestões de melhoria pelo autor](../adr/ADR-310.md) | Deliberada |
| ARQ-11.76 | [ADR-311 — Agrupamento manual de sugestões semelhantes](../adr/ADR-311.md) | Deliberada |
| ARQ-11.77 | [ADR-312 — Assistência da IA na triagem de sugestões](../adr/ADR-312.md) | Deliberada |
| ARQ-11.78 | [ADR-313 — Atualização em lote da situação das sugestões](../adr/ADR-313.md) | Deliberada |
| ARQ-11.79 | [ADR-314 — Mensagens em lote com entrega privada por sugestão](../adr/ADR-314.md) | Deliberada |
| ARQ-11.80 | [ADR-315 — Indicadores de novidades nas sugestões](../adr/ADR-315.md) | Deliberada |
| ARQ-11.81 | [ADR-316 — Notificações nativas opcionais sobre sugestões de melhoria](../adr/ADR-316.md) | Deliberada |
| ARQ-11.82 | [ADR-317 — Agrupamento de notificações nativas por solicitação](../adr/ADR-317.md) | Deliberada |
| ARQ-11.83 | [ADR-318 — Horários de silêncio a cargo do sistema operacional](../adr/ADR-318.md) | Deliberada |
| ARQ-11.84 | [ADR-319 — Busca e filtros em Minhas solicitações](../adr/ADR-319.md) | Deliberada |
| ARQ-11.85 | [ADR-320 — Data de referência do filtro de período em Minhas solicitações](../adr/ADR-320.md) | Deliberada |
| ARQ-11.86 | [ADR-321 — Carregamento progressivo em Minhas solicitações](../adr/ADR-321.md) | Deliberada |
| ARQ-11.87 | [ADR-322 — Novidades durante a consulta de solicitações](../adr/ADR-322.md) | Deliberada |
| ARQ-11.88 | [ADR-323 — Painel lateral expansível para detalhes de solicitações](../adr/ADR-323.md) | Deliberada |
| ARQ-11.89 | [ADR-324 — Rascunhos temporários de respostas em chamados de suporte](../adr/ADR-324.md) | Deliberada |
| ARQ-11.90 | [ADR-325 — Confirmação de envio de respostas após falha de conexão](../adr/ADR-325.md) | Deliberada |
| ARQ-11.91 | [ADR-326 — Seis situações dos chamados de suporte](../adr/ADR-326.md) | Deliberada |
| ARQ-11.92 | [ADR-327 — Encerramento de chamados resolvidos por confirmação ou prazo](../adr/ADR-327.md) | Deliberada |
| ARQ-11.93 | [ADR-328 — Prazo e lembrete para encerramento de chamados resolvidos](../adr/ADR-328.md) | Deliberada |
| ARQ-11.94 | [ADR-329 — Reabertura de chamados encerrados](../adr/ADR-329.md) | Deliberada |
| ARQ-11.95 | [ADR-330 — Navegação bidirecional entre chamados vinculados](../adr/ADR-330.md) | Deliberada |
| ARQ-11.96 | [ADR-331 — Categoria opcional na abertura de chamados de suporte](../adr/ADR-331.md) | Deliberada |
| ARQ-11.97 | [ADR-332 — Impacto informado pelo autor na triagem de chamados](../adr/ADR-332.md) | Deliberada |
| ARQ-11.98 | [ADR-333 — Quatro níveis de prioridade dos chamados de suporte](../adr/ADR-333.md) | Deliberada |
| ARQ-11.99 | [ADR-334 — Escalonamento automático de chamados críticos](../adr/ADR-334.md) | Deliberada |
| ARQ-11.100 | [ADR-335 — Tempo de espera e prioridade sem metas de primeira resposta](../adr/ADR-335.md) | Deliberada |
| ARQ-11.101 | [ADR-336 — Atendimento assumido voluntariamente na fila de suporte](../adr/ADR-336.md) | Substituída na V1.0 pelo ADR-345 |
| ARQ-11.102 | [ADR-337 — Retorno automático à fila após revogação de acesso do atendente](../adr/ADR-337.md) | Substituída na V1.0 pelo ADR-345 |
| ARQ-11.103 | [ADR-338 — Devolução individual ou em lote dos próprios chamados](../adr/ADR-338.md) | Substituída na V1.0 pelo ADR-345 |
| ARQ-11.104 | [ADR-339 — Notas internas nos chamados de suporte](../adr/ADR-339.md) | Ajustada na V1.0 pelo ADR-345 |
| ARQ-11.105 | [ADR-340 — Correções vinculadas a notas internas de suporte](../adr/ADR-340.md) | Ajustada na V1.0 pelo ADR-345 |
| ARQ-11.106 | [ADR-341 — Remoção de conteúdo sensível em notas internas de suporte](../adr/ADR-341.md) | Ajustada na V1.0 pelo ADR-345 |
| ARQ-11.107 | [ADR-342 — Delegação por chamado da revisão de notas sensíveis](../adr/ADR-342.md) | Substituída na V1.0 pelo ADR-345 |
| ARQ-11.108 | [ADR-343 — Sinalização de conteúdo sensível por atendentes](../adr/ADR-343.md) | Ajustada na V1.0 pelo ADR-345 |
| ARQ-11.109 | [ADR-344 — Liberação de notas após sinalização improcedente](../adr/ADR-344.md) | Ajustada na V1.0 pelo ADR-345 |
| ARQ-11.110 | [ADR-345 — Atendimento direto pelo administrador geral na V1.0](../adr/ADR-345.md) | Deliberada |
| ARQ-11.111 | [ADR-346 — Menu lateral compacto do portal administrativo](../adr/ADR-346.md) | Deliberada |
| ARQ-11.112 | [ADR-347 — Painel administrativo de pendências com acesso direto](../adr/ADR-347.md) | Deliberada |
| ARQ-11.113 | [ADR-348 — Atualização das pendências ao entrar e voltar ao painel](../adr/ADR-348.md) | Deliberada |
| ARQ-11.114 | [ADR-349 — Falhas parciais por indicador no painel administrativo](../adr/ADR-349.md) | Deliberada |
| ARQ-11.115 | [ADR-350 — Validação de acessibilidade por componente e fluxo essencial](../adr/ADR-350.md) | Deliberada |
| ARQ-11.116 | [ADR-351 — Reorganização da interface ao ampliar ou redimensionar a janela](../adr/ADR-351.md) | Deliberada |
| ARQ-11.117 | [ADR-352 — Controles de zoom pelo menu Exibir e pelo teclado](../adr/ADR-352.md) | Deliberada |
| ARQ-11.118 | [ADR-353 — Preferência local de zoom por usuário e dispositivo](../adr/ADR-353.md) | Deliberada |
| ARQ-11.119 | [ADR-354 — Escolha da tecnologia no planejamento da versão móvel](../adr/ADR-354.md) | Deliberada |
| ARQ-11.120 | [ADR-355 — Separação entre estado da interface e dados do servidor](../adr/ADR-355.md) | Deliberada |
| ARQ-11.121 | [ADR-356 — TanStack Query no desktop e no portal administrativo](../adr/ADR-356.md) | Deliberada |
| ARQ-11.122 | [ADR-357 — React para estado local e Zustand para estado visual compartilhado](../adr/ADR-357.md) | Deliberada |
| ARQ-11.123 | [ADR-358 — Recharts para gráficos financeiros](../adr/ADR-358.md) | Deliberada |
| ARQ-11.124 | [ADR-359 — Visão resumida de séries extensas no fluxo de caixa](../adr/ADR-359.md) | Deliberada |
| ARQ-11.125 | [ADR-360 — Seleção de intervalo por datas ou arraste no gráfico de fluxo de caixa](../adr/ADR-360.md) | Deliberada |
| ARQ-11.126 | [ADR-361 — Aplicação explícita do intervalo ampliado ao dashboard](../adr/ADR-361.md) | Deliberada |
| ARQ-11.127 | [ADR-362 — Desfazer a última alteração de período pelo gráfico](../adr/ADR-362.md) | Deliberada |
| ARQ-11.128 | [ADR-363 — Atalhos de período no dashboard financeiro](../adr/ADR-363.md) | Deliberada |
| ARQ-11.129 | [ADR-364 — Período inicial do dashboard por usuário e workspace](../adr/ADR-364.md) | Deliberada |
| ARQ-11.130 | [ADR-365 — Sincronização do período inicial do dashboard entre dispositivos](../adr/ADR-365.md) | Deliberada |
| ARQ-11.131 | [ADR-366 — Visibilidade e ordem dos indicadores do dashboard](../adr/ADR-366.md) | Deliberada |
| ARQ-11.132 | [ADR-367 — Sincronização da disposição dos indicadores entre dispositivos](../adr/ADR-367.md) | Deliberada |
| ARQ-11.133 | [ADR-368 — Novos indicadores opcionais em dashboards personalizados](../adr/ADR-368.md) | Deliberada |
| ARQ-11.134 | [ADR-369 — Retirada do selo “Novo” por indicador do dashboard](../adr/ADR-369.md) | Deliberada |
| ARQ-11.135 | [ADR-370 — Sincronização das marcações de novidades entre dispositivos](../adr/ADR-370.md) | Deliberada |
| ARQ-11.136 | [ADR-371 — Retomada da configuração inicial pelo dashboard](../adr/ADR-371.md) | Deliberada |
| ARQ-11.137 | [ADR-372 — Dispensa do lembrete de configuração entre sessões e dispositivos](../adr/ADR-372.md) | Deliberada |
| ARQ-11.138 | [ADR-373 — Resumo do progresso ao retomar a configuração inicial](../adr/ADR-373.md) | Deliberada |
| ARQ-11.139 | [ADR-374 — Etapas opcionais puladas na configuração inicial](../adr/ADR-374.md) | Deliberada |
| ARQ-11.140 | [ADR-375 — Acesso às etapas opcionais após concluir a configuração](../adr/ADR-375.md) | Deliberada |
| ARQ-11.141 | [ADR-376 — Escolha entre retomar o rascunho e começar do zero](../adr/ADR-376.md) | Deliberada |
| ARQ-11.142 | [ADR-377 — Substituição confirmada do rascunho de etapa opcional](../adr/ADR-377.md) | Deliberada |
| ARQ-11.143 | [ADR-378 — Descarte manual de rascunho de etapa opcional](../adr/ADR-378.md) | Deliberada |
| ARQ-11.144 | [ADR-379 — Data e hora do último salvamento do rascunho](../adr/ADR-379.md) | Deliberada |
| ARQ-11.145 | [ADR-380 — Fuso de exibição do último salvamento do rascunho](../adr/ADR-380.md) | Deliberada |
| ARQ-11.146 | [ADR-381 — Revisão final da configuração inicial por situação](../adr/ADR-381.md) | Deliberada |
| ARQ-11.147 | [ADR-382 — Edição de propostas na etapa de origem](../adr/ADR-382.md) | Deliberada |
| ARQ-11.148 | [ADR-383 — Comparação das propostas após uma correção](../adr/ADR-383.md) | Deliberada |
| ARQ-11.149 | [ADR-384 — Comparação com a versão imediatamente anterior](../adr/ADR-384.md) | Deliberada |
| ARQ-11.150 | [ADR-385 — Resumo de conclusão da configuração inicial](../adr/ADR-385.md) | Deliberada |
