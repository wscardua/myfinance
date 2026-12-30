# PB-19 — Recuperação de tarefas e notificações

**Opção B aprovada** · v1.2 · 30/12/2026 · [Etapa 8](INDEX.md)

## Base aprovada

A [ARQ-03](../architecture/ARQ-03-grpc.md) mantém tarefas aceitas após desconexão e prevê recuperação de notificações. A [ARQ-09](../architecture/ARQ-09-events.md) distingue consumidores que precisam de cada transição dos que precisam apenas do estado atual. A decisão trata do que o aplicativo recebe ao se reconectar. As obrigações de entrega dos serviços seguem a [MD-18](../data-model/18-filas.md).

| Opção | Recuperação no aplicativo | Consequência |
|---|---|---|
| A · Reproduzir o histórico disponível | Transmitir em sequência os eventos autorizados desde a última posição, inclusive cada atualização de progresso. | Permite reconstruir o percurso. Uma tarefa extensa pode gerar muitos eventos já superados. |
| B · Recuperar por finalidade | Mostrar o estado atual das tarefas e recuperar individualmente notificações e pendências relevantes. | Evita repetir o progresso intermediário. Exige distinguir atualizações substituíveis de itens que precisam ser preservados. |

## Decisão aprovada · 30/12/2026

**Opção B.** Recuperar o estado atual das tarefas e as notificações relevantes individualmente. Ao reconectar, revalidar a sessão e os recursos, [atualizar a consulta ativa](../adr/ADR-259.md) e recuperar pendências autorizadas. A recuperação é somente leitura. Nunca iniciar, cancelar ou repetir tarefas por causa da reconexão. Verificar gravações incertas pela [PB-01](01-gravacoes.md).

### Contratos aprovados

Chamadas de Automation. Usar os [tipos comuns](04-compatibilidade.md). Campos obrigatórios salvo indicação contrária. Derivar usuário e sessão no servidor.

| RPC ou mensagem | Campos numerados | Regra |
|---|---|---|
| GetJob e WatchJob | 1 · workspace_id e 2 · job_id strings UUID | Para tarefas do workspace, devolver JobState atual. WatchJob mantém o fluxo do servidor e envia revisões posteriores sem lacuna entre leitura e assinatura. |
| JobState | 1 · job_id string UUID, 2 · revision int64 positiva, 3 · state enum, 4 · progress_code string, 5 · pending_action_id string UUID opcional | Identificar revisão humana pendente. Distinguir pedido de cancelamento de parada confirmada conforme o [ADR-154](../adr/ADR-154.md). |
| WatchNotifications | 1 · scope enum, 2 · workspace_id string UUID condicional, 3 · resume_cursor string opcional | Separar avisos pessoais dos avisos do workspace. Exigir o identificador somente para o segundo escopo. Emitir NotificationEvent por fluxo do servidor. |
| NotificationEvent | 1 · notification_id string UUID, 2 · revision int64 positiva, 3 · category enum, 4 · resume_cursor string | Entregar referências autorizadas em ordem no escopo. Não incluir valores financeiros, mensagens privadas ou conteúdo documental. |
| ListNotifications | 1 · scope enum, 2 · workspace_id string UUID condicional, 3 · page PageRequest opcional | Retornar 1 · items repeated NotificationEvent, 2 · page PageInfo e 3 · resume_cursor string. Usar a [PB-03](03-paginacao.md) com corte estável para a recuperação. |

- Consolidar atualizações de percentual ou etapa já superadas. Preservar avisos distintos e ações ainda necessárias. Uma tarefa concluída durante a desconexão aparece com o resultado atual. Consultar detalhes no domínio responsável, com nova autorização.
- Vincular o cursor opaco ao usuário e ao escopo. Manter a posição de cada cliente independente das demais sessões. Avançar após processar os itens recebidos e ignorar repetições por identificador e revisão. Em expiração, devolver FAILED_PRECONDITION com CURSOR_EXPIRED. Reconsultar a lista autorizada e os indicadores. Retomar o fluxo pelo corte da lista após concluir a paginação, incluindo eventos posteriores ao corte.
- Revalidar o acesso antes de cada envio e [interromper os fluxos da sessão encerrada](../adr/ADR-194.md). Ao trocar de workspace, descartar dados e respostas tardias do anterior. Os avisos pessoais de suporte dependem da autoria e continuam acessíveis sem workspace ativo.
- Receber um evento não marca leitura. Registrar a leitura de uma [resposta do suporte](../adr/ADR-308.md) somente quando o autor a visualizar. Preservar as preferências separadas de [alertas financeiros](../adr/ADR-277.md), [suporte](../adr/ADR-309.md) e [sugestões](../adr/ADR-316.md). Não repetir avisos nativos já apresentados.
- Uma transição obrigatória ausente continua pendente conforme o [ADR-146](../adr/ADR-146.md). O resumo exibido no aplicativo não substitui o histórico de tentativas, a auditoria ou a entrega a outros consumidores.

### Correspondência física aprovada

Reutilizar automation.jobs e automation.job_attempts. Atribuir revisão BIGINT positiva ao estado visível da tarefa. Em automation.notifications, exigir id UUID primário, destinatário UUID, escopo e categoria TEXT, revisão e posição BIGINT positivas e criação TIMESTAMPTZ. Exigir workspace_id UUID apenas no escopo do espaço. Indexar por destinatário, escopo, workspace e posição. Ordenar as alterações confirmadas por escopo sem perder commits concorrentes. Separar a posição de recuperação do estado de leitura mantido pelo domínio de origem. Definir a janela de recuperação por categoria antes da implementação.

A [PB-37](37-alertas.md) sincroniza a leitura dos alertas financeiros. Propagar o avanço da leitura pelo fluxo autorizado sem gerar nova revisão de conteúdo. Verificar o estado vigente antes de emitir avisos nativos após reconexão.

### Verificações previstas

Desconectar durante uma importação, concluir a tarefa e receber duas respostas de suporte. Ao retornar, verificar a conclusão sem repetir a importação e recuperar as duas respostas como não lidas. Contar um chamado se ambas forem do mesmo protocolo. Repetir com cursor expirado e uma terceira resposta durante a paginação. Conferir que ela aparece uma vez. Revogar a permissão da conta importada e confirmar que o resultado restrito não é exibido.

Repetir a recuperação em dois dispositivos autorizados. Avançar o cursor de um deles sem suprimir a entrega no outro. Visualizar somente a primeira resposta do suporte e confirmar que a segunda mantém o indicador do chamado.
