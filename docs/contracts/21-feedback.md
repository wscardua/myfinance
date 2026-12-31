# PB-21 — Indicadores e privacidade do feedback de IA

**Opção B aprovada** · v1.3 · 31/12/2026 · [Etapa 8](INDEX.md)

## Base aprovada

O [ADR-090](../adr/ADR-090.md) permite ao autor avaliar uma resposta, alterar ou retirar o próprio voto. O [ADR-234](../adr/ADR-234.md) restringe painel, indicadores e fila ao administrador geral. Ambos os modelos devem impedir a identificação de pessoas. A escolha trata dos filtros que o contrato administrativo aceitará na V1.0.

| Opção | Consulta administrativa | Consequência |
|---|---|---|
| A · Filtros combináveis | Permitir combinações das dimensões autorizadas, sujeitas a controles de privacidade entre consultas. | Facilita investigar problemas específicos. Exige controlar mais combinações e comparações que poderiam isolar avaliações individuais. |
| B · Relatórios predefinidos | Oferecer conjuntos de indicadores por período, funcionalidade ou versão, com combinações previamente avaliadas. | Simplifica a validação de privacidade. Uma investigação fora dos recortes previstos exige revisar o relatório. |

## Decisão aprovada · 30/12/2026

**Opção B.** Usar relatórios predefinidos. Começar com visão geral por período, qualidade por funcionalidade e comparação de versões de modelos e prompts. Usar períodos fechados e dimensões previstas por relatório. Omitir grupos pequenos ou identificáveis, inclusive totais ou comparações que permitam deduzir o grupo oculto. Se a proteção não puder ser verificada, não publicar o recorte. A [UX-24](../ux/24-privacidade-feedback.md) exige ao menos 20 pessoas distintas com votos vigentes por grupo e período fechado, inclusive por motivo divulgado. Mesmo atingido o mínimo, omitir resultados identificáveis por concentração ou comparação com divulgações anteriores.

### Contratos aprovados

Chamadas unárias. A identidade e o papel vêm da sessão. Campos obrigatórios salvo indicação contrária. Separar a avaliação do usuário no assistente, os indicadores administrativos e a leitura de um trecho compartilhado. Preservar a independência dos [protocolos de atendimento](20-solicitacoes.md).

| RPC ou mensagem | Campos numerados | Regra |
|---|---|---|
| SetResponseVote | 1 · workspace_id e 2 · response_id strings UUID, 3 · vote enum, 4 · intent_key string, 5 · expected_version int64 condicional, 6 · reason string opcional, 7 · comment string opcional | Revalidar acesso à resposta. Aceitar positivo, negativo ou retirada. Exigir versão ao alterar. Motivo e comentário são opcionais após voto negativo. Retornar a versão confirmada. |
| ShareFeedbackExcerpt | 1 · response_id string UUID, 2 · vote_version int64, 3 · reviewed_excerpt string, 4 · intent_key string | Conferir autoria, autorização explícita, versão e trecho selecionado. Informar prazo antes do envio. Retornar a referência do compartilhamento e o vencimento. |
| RevokeFeedbackShare | 1 · share_id string UUID, 2 · intent_key string | Bloquear novas leituras e iniciar a eliminação, preservando o voto. Retirar o voto também revoga o compartilhamento. |
| GetFeedbackReport | 1 · report enum, 2 · period_id string | Verificar o papel de administrador geral em cada consulta. Recusar filtros livres, identificadores pessoais ou de workspace. Retornar FeedbackReport com apenas os grupos permitidos. |
| FeedbackReport | 1 · report enum, 2 · period_id string, 3 · groups repeated FeedbackGroup, 4 · availability enum | Identificar relatório e período fechado. Distinguir AVAILABLE, NO_DATA e UNAVAILABLE sem revelar grupos protegidos. |
| FeedbackGroup | 1 · group_code string, 2 · responses, 3 · votes e 4 · positive_votes int64, 5 · participation e 6 · satisfaction strings decimais opcionais, 7 · reasons repeated ReasonCount | Medir participação por votos vigentes sobre respostas e satisfação por positivos sobre votos vigentes no mesmo conjunto. Calcular a proporção negativa pelos votos negativos sobre os vigentes. Omitir taxas sem denominador. |
| ReasonCount | 1 · reason_code string, 2 · count int64 | Incluir somente motivos agregados permitidos, sem comentários ou trechos. |
| GetSharedExcerpt | 1 · case_id string UUID | Verificar o administrador geral responsável pelo caso, a autorização e o prazo a cada leitura. Auditar sem copiar o conteúdo. Não incluir prévia na fila. |

- Aplicar o [ADR-224](../adr/ADR-224.md) à leitura de trechos. A autorização termina na [revogação](../adr/ADR-225.md), no encerramento do caso ou após [30 dias corridos](../adr/ADR-227.md), o que ocorrer primeiro. Bloquear a leitura mesmo se a [eliminação](../adr/ADR-226.md) ainda estiver pendente. Não reativar o acesso ao reabrir o caso.
- Manter separadas as denúncias de segurança, a [sinalização de avisos documentais](../adr/ADR-233.md) e a avaliação de alertas. Um voto não gera chamado, treinamento ou mudança automática de prompt. Validar ajustes com [avaliações versionadas](../adr/ADR-058.md) e aprovação administrativa.

### Abertura por funcionalidade · [UX-20](../ux/20-feedback-ia.md)

Consultar BY_FEATURE ao abrir o painel. Oferecer OVERVIEW e BY_VERSION no mesmo período. Cada consulta exige nova verificação do papel de administrador geral. Ao trocar o relatório ou período, descartar respostas anteriores. Em revogação, retirar indicadores, comparações e conteúdo derivado. Não fornecer filtros livres ou acesso individual a partir das linhas.

Exibir os valores calculados no servidor. Sem votos, a satisfação fica indisponível. Sem respostas, a participação fica indisponível. Quando a existência de um grupo for sensível, não revelar sequer seu nome ou a razão específica da omissão. Não reconstruir totais no cliente. Manter os relatórios indisponíveis até implementar e validar o limite e a proteção contra inferências entre relatórios.

### Divulgação por grupo · UX-24 aprovada em 31/12/2026

A cada divulgação, contar cada pessoa uma vez no grupo e período, mesmo entre respostas e espaços diferentes. Considerar somente votos vigentes após correções e retiradas. Preservar as taxas por votos. Jamais retornar a contagem de pessoas ou quanto falta para atingir o mínimo. Suprimir também totais e comparações que revelem grupos protegidos. Se a proteção impedir a divulgação de todos os grupos, retornar UNAVAILABLE com mensagem genérica. Reservar NO_DATA para ausência de dados que possa ser informada com segurança.

Verificar 19, 20 e 21 pessoas com as demais proteções satisfeitas. Omitir o primeiro grupo. Retirar o único voto de uma das 20 pessoas e confirmar a nova omissão. Testar também 60 votos de 15 pessoas e um grupo de 20 com concentração identificável. Omitir ambos.

### Correspondência física aprovada

Em intelligence.feedback, exigir id UUID primário, workspace_id, user_id e response_id UUID, versão BIGINT positiva, estado TEXT e atualização TIMESTAMPTZ. Restringir a um voto vigente por usuário e resposta. Vincular a resposta às versões efetivas de tarefa, modelo, prompt e política. Manter motivo e comentário opcionais e privados. Indexar por período e dimensão dos relatórios autorizados.

Separar as cópias autorizadas em intelligence.feedback_shares. Vincular o voto e o caso no mesmo escopo. Registrar id UUID, autorização e vencimento TIMESTAMPTZ obrigatórios e revogação e eliminação opcionais. Indexar vencimentos ativos. Não incorporar trechos à [auditoria](../data-model/19-auditoria.md), aos indicadores ou às tabelas de suporte.

### Verificações previstas

Em um grupo ilustrativo autorizado de 100 respostas com 40 votos vigentes e 30 positivos, conferir participação de 40% e satisfação de 75%. Com 10 votos negativos, conferir 25% de avaliações negativas. Sem votos, mostrar satisfação indisponível. Impedir a identificação de um grupo oculto por diferença entre relatórios. Recusar o acesso de um administrador comum. Revogar o compartilhamento e conferir que o voto permanece válido e o trecho fica inacessível inclusive ao administrador geral.

No exemplo fictício da UX-20, verificar 150, 270 e 460 positivos entre 200, 300 e 500 votos. A visão geral autorizada agrega 880 positivos em 1.000 votos sobre 4.000 respostas. Se um grupo for protegido, verificar que alternar entre relatórios não permite deduzir seus valores.
