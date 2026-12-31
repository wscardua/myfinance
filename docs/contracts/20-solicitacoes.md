# PB-20 — Protocolos de suporte e sugestões

**Opção B aprovada** · v1.3 · 31/12/2026 · [Etapa 8](INDEX.md)

## Base aprovada

A [Central de Ajuda e Sugestões](../adr/ADR-235.md) reúne os envios do próprio usuário em “Minhas solicitações”. O [ADR-345](../adr/ADR-345.md) mantém o atendimento direto pelo administrador geral na V1.0, sem atribuição, transferência ou revisor. O [feedback de IA](../adr/ADR-234.md) permanece separado. A decisão trata de como alimentar a lista do autor mantendo as duas filas administrativas independentes.

| Opção | Organização | Consequência |
|---|---|---|
| A · Registros independentes | Cada tipo mantém seus protocolos. O servidor combina as duas consultas antes de paginar. | Isola os registros por tipo. Exige combinar pesquisa, ordenação e contagens em cada consulta. |
| B · Dados comuns do protocolo | Compartilhar protocolo, autoria, tipo e datas. Manter os detalhes e ações próprios de cada canal. | Simplifica a consulta do autor. Exige impedir que um protocolo de um tipo seja usado nas ações do outro. |

## Decisão aprovada · 30/12/2026

**Opção B.** Compartilhar protocolo, autoria, tipo e datas. Manter uma lista pessoal e duas filas administrativas. No suporte, o administrador geral abre o chamado e responde diretamente. Na fila de sugestões, registra a avaliação e comunica a evolução ao autor. Nenhum dos canais concede acesso ao workspace ou ao painel de feedback.

### Contratos aprovados

Chamadas unárias em Administration. Derivar o usuário da sessão. Permitir suporte sem workspace ativo. Não anexar automaticamente documentos, conversas, avaliações ou dados financeiros. Campos obrigatórios salvo indicação contrária.

| RPC ou mensagem | Campos numerados | Regra |
|---|---|---|
| OpenSupportTicket | 1 · intent_key string, 2 · subject string, 3 · description string, 4 · category e 5 · impact enums opcionais | Criar um chamado e retornar o protocolo. |
| SubmitSuggestion | 1 · intent_key string, 2 · title string, 3 · description string | Criar uma sugestão com protocolo próprio. |
| ListMyRequests | 1 · query string opcional, 2 · kind enum opcional, 3 · states repeated string, 4 · period intervalo opcional, 5 · date_basis enum opcional, 6 · unread_only bool, 7 · page PageRequest opcional | Retornar 1 · items repeated RequestSummary e 2 · page PageInfo. Aplicar os [filtros autorizados](../adr/ADR-319.md) e a [paginação estável](03-paginacao.md). |
| RequestSummary | 1 · protocol string, 2 · kind enum, 3 · state string, 4 · opened_at e 5 · last_visible_at Timestamp, 6 · unread bool | Ordenar pela última atualização visível ao autor. Notas internas não alteram a ordem. Não exibir assunto ou mensagem na lista. |
| ReplyToTicket | 1 · protocol string, 2 · intent_key string, 3 · text string | Revalidar autoria ou permissão do administrador geral e situação do chamado. Manter a conversa no mesmo protocolo. |
| GetReplyOutcome | 1 · protocol string, 2 · intent_key string | Consultar o [envio original](../adr/ADR-325.md) sem reenviar texto. Responder com situação e identificador da mensagem confirmada quando autorizado. |
| MarkResponseRead | 1 · protocol string, 2 · message_id string UUID | Registrar apenas a resposta visualizada pelo autor. A [recuperação de avisos](19-reconexao.md) mantém intacta a leitura. |

- Validar tipo, autoria e permissão em cada detalhe, mensagem, contagem ou ação. Um protocolo conhecido não concede acesso. Aplicar os estados de [chamados](../adr/ADR-326.md) e [sugestões](../adr/ADR-310.md) separadamente.
- Restringir notas internas ao administrador geral e tratar conteúdo sensível no próprio chamado. Preservar [encerramento](../adr/ADR-327.md) e [reabertura](../adr/ADR-329.md) no protocolo original. Não criar etapa de aprovação, atribuição, transferência ou revisão por terceiro.
- Manter votos, trechos compartilhados e indicadores de qualidade em contratos próprios. O acesso administrativo ao feedback exige a verificação específica do [ADR-234](../adr/ADR-234.md). Não converter votos em chamados ou sugestões.

### Complemento de especificação · UX-01 · 30/12/2026

Para a [resposta no portal](../ux/01-area-de-trabalho.md), especificar GetSupportTicket com 1 · protocol string obrigatório e 2 · page PageRequest opcional. Retornar 1 · state enum, 2 · messages lista de TicketMessage, 3 · page PageInfo e 4 · can_reply bool. TicketMessage contém 1 · message_id string UUID, 2 · sender_role enum, 3 · text string e 4 · sent_at Timestamp. Restringir esta consulta administrativa ao administrador geral. Revalidar o acesso a cada página. Não incluir notas internas. Ordenar as mensagens por sent_at e id dentro do protocolo.

ReplyToTicket recusa texto vazio ou composto apenas por espaços. Retornar 1 · message_id string UUID e 2 · sent_at Timestamp após gravação. GetReplyOutcome retorna 1 · outcome enum da [PB-01](01-gravacoes.md), 2 · message_id string UUID somente em sucesso autorizado e 3 · reason_code string opcional para rejeição definitiva. Consultar a intenção pelo remetente autenticado e protocolo. A ausência de confirmação não autoriza reenvio automático.

Indexar administration.request_messages por (request_id, sent_at, id). Aplicar a unicidade da intenção já definida. Uma nota interna usa suporte de armazenamento separado e não entra na resposta pública, mesmo após reconexão.

### Lista administrativa de suporte · [UX-19](../ux/19-suporte.md)

| Método ou mensagem | Campos numerados | Regra |
|---|---|---|
| ListSupportTickets | 1 · view enum, 2 · page PageRequest opcional | Abrir com MY_ACTION. ALL inclui todas as situações. Revalidar o administrador geral e o acesso a cada protocolo. |
| SupportTicketList | 1 · items repeated SupportTicketSummary, 2 · page PageInfo, 3 · counts repeated StateCount, 4 · critical_outside_view int64 | Contar protocolos distintos no conjunto autorizado completo, antes do filtro e da paginação. Indicar críticos fora do filtro com acesso à aba “Todos”. |
| StateCount | 1 · state enum, 2 · count int64 não negativo | Uma contagem por [situação](../adr/ADR-326.md), inclusive zero. |
| SupportTicketSummary | 1 · protocol string, 2 · state enum, 3 · reported_impact enum opcional, 4 · priority enum opcional, 5 · opened_at Timestamp, 6 · first_reply_wait_seconds int64 opcional | Preservar impacto original e prioridade administrativa separados. Mostrar espera desde a abertura apenas enquanto faltar a primeira resposta, sem prazo prometido. |

MY_ACTION inclui Aberto, Em atendimento e Aguardando suporte. Aguardando usuário, Resolvido e Encerrado ficam disponíveis em ALL. Aplicar a [PB-03](03-paginacao.md) com cursor por visão e ordem estável de abertura e identificador. Não reordenar pela última mensagem. Destacar [prioridade crítica confirmada](../adr/ADR-334.md) independentemente da página e manter os alertas existentes. Não expor mensagens, notas internas, sugestões ou avaliações da IA na lista.

Abrir GetSupportTicket diretamente e responder conforme a UX-01. Após resposta ou reabertura, renovar a consulta com o estado confirmado pelo servidor. Se o chamado sair do filtro, manter o histórico aberto enquanto autorizado. Não selecionar outro protocolo automaticamente. Em revogação, retirar lista, detalhes e contagens.

### Correspondência física aprovada

No schema administration, identificar solicitações pelo autor autenticado, sem exigir vínculo a um workspace. Campos obrigatórios salvo indicação contrária.

| Tabela | Integridade e consulta |
|---|---|
| requests | id UUID primário, protocol TEXT único, author_id UUID, kind e intent_key TEXT, opened_at e last_visible_at TIMESTAMPTZ. Unicidade por autor, tipo e intenção e por (id, kind). Indexar por autor, última atualização visível e id. |
| support_tickets e suggestions | request_id UUID primário e kind TEXT fixo por tabela, com referência composta ao protocolo. Estado e campos próprios do canal. Criar o protocolo e o respectivo detalhe na mesma transação. A referência composta (request_id, kind) aponta para requests (id, kind) e impede misturar tipos. |
| request_messages | id UUID primário, request_id e sender_id UUID, intent_key e body TEXT, sent_at TIMESTAMPTZ. Unicidade por protocolo, remetente e intenção. Validar o sentido da mensagem conforme o canal. |
| request_reads | Chave por autor e mensagem, com instante de leitura TIMESTAMPTZ. Contar cada protocolo com novidades uma única vez por canal. |
| support_notes | Referenciar exclusivamente support_tickets. Separar notas administrativas da conversa, da pesquisa do autor e das notificações. |

Na UX-19, manter em support_tickets state TEXT obrigatório, reported_impact e priority TEXT opcionais e first_reply_at TIMESTAMPTZ opcional. Registrar a primeira resposta pública na mesma transação da mensagem. Notas internas não iniciam nem encerram a espera. Indexar por situação e request_id e consultar requests por opened_at e id. Derivar as contagens sem criar estado de atribuição.

### Verificações previstas

Abrir um chamado e enviar uma sugestão sem avaliar a IA. Repetir o pedido de abertura depois de perder a resposta e conferir que existem apenas dois protocolos. Impedir o acesso de outro membro do mesmo workspace. Responder como administrador geral sem atribuir o chamado. Registrar nota interna e confirmar que a lista do autor não muda. Consultar a lista sem marcar a resposta como lida e verificar que nenhum dado de feedback aparece.

Usar o protocolo de uma sugestão em ReplyToTicket e recusar a operação sem gravar mensagem. Confirmar que um administrador comum não pode consultar notas internas nem responder ao chamado. Verificar que a ausência de workspace ativo não impede o autor de acompanhar o próprio atendimento.

Na UX-19, conferir os quatro protocolos da figura e dois em “Minha ação”. Simular resposta do autor e reabertura de um resolvido, ambos voltando a “Aguardando suporte” sem duplicação. Verificar crítico fora do filtro, lista vazia, resposta concorrente e revogação antes da próxima página.
