# PB-05 — Sessões e abertura do workspace

**Opção B aprovada** · v1.2 · 31/12/2026 · [Etapa 8](INDEX.md)

## Base aprovada

A [MD-03](../data-model/03-papeis-sessoes.md) separa a sessão pessoal do papel em cada espaço e do papel administrativo. O [ADR-249](../adr/ADR-249.md) preserva a seção autorizada na troca. A [PB-04](04-compatibilidade.md) informa funções disponíveis. A decisão é como carregar o contexto inicial de um espaço já escolhido.

| Opção | Contrato | Consequência |
|---|---|---|
| A · Consultas separadas | Obter o vínculo, as seções e as capacidades em chamadas independentes. | Facilita repetir apenas a consulta que falhou. O cliente precisa conciliar respostas que podem refletir momentos diferentes. |
| B · Consulta conjunta | Obter o vínculo, as seções permitidas e as capacidades em uma resposta de Identity. | Reduz as chamadas na abertura. Exige coordenar as consultas internas e tratar indisponibilidade parcial. |

## Decisão aprovada · 30/12/2026

**Opção B.** Reunir vínculo, seções e capacidades em uma resposta de Identity. Usar GetWorkspaceContext na entrada, na troca de espaço e na reconexão. Reaproveitar a consulta de capacidades da PB-04 pelo contrato interno de Administration. Manter GetClientCapabilities para atualização independente. Carregar saldos, documentos e demais recursos somente pelos serviços responsáveis, com autorização própria conforme as [REV-03 e REV-04](../architecture/REVIEW.md).

### Chamadas unárias aprovadas

Autenticar pelos metadados da [ARQ-03](../architecture/ARQ-03-grpc.md). Derivar usuário e sessão atual no servidor. Os números são locais a cada mensagem. Campos obrigatórios salvo indicação contrária.

| RPC | Pedido | Resposta |
|---|---|---|
| ListSessions | Vazio | 1 · sessions, repeated SessionSummary das sessões ativas do próprio usuário. |
| EndSession | 1 · session_id, string UUID de uma sessão própria | Vazia após encerramento. Permitir indicar a sessão atual. |
| EndOtherSessions | 1 · idempotency_key, string da intenção | Vazia. Preservar a sessão solicitante. Uma repetição confirmada não encerra sessões abertas depois. |
| ListWorkspaces | 1 · page, PageRequest opcional da [PB-03](03-paginacao.md) | 1 · workspaces, repeated WorkspaceSummary autorizados. 2 · page, PageInfo. |
| GetWorkspaceContext | 1 · workspace_id, string UUID do destino | 1 · workspace, WorkspaceSummary. 2 · membership_version, int64 positivo. 3 · sections, repeated string. 4 · capabilities, GetClientCapabilitiesResponse opcional. |

| Mensagem | Campos |
|---|---|
| SessionSummary | 1 · session_id, string UUID de referência sem valor de credencial. 2 · client, string. 3 · device_label, string opcional. 4 · last_seen_at, Timestamp. 5 · current, bool. |
| WorkspaceSummary | 1 · workspace_id, string UUID. 2 · display_name, string com o nome autorizado para exibição. |

### Acesso e falhas

- Revalidar o vínculo e as permissões antes de responder. A versão do vínculo não substitui a verificação do papel e do recurso. Falha isolada na leitura de capacidades permite apenas as seções básicas comprovadamente autorizadas. Se o vínculo não puder ser verificado, manter a tela neutra e devolver UNAVAILABLE em falha transitória.
- Em PERMISSION_DENIED por perda do workspace, limpar dados e referências afetados e exigir [escolha explícita](../adr/ADR-257.md), mesmo com um único destino disponível. Distinguir lista vazia de consulta indisponível. Preservar a Central de Ajuda e Sugestões sem workspace ativo.
- Ignorar respostas da seleção anterior. Preservar a seção somente se permitida e iniciar com [valores ocultos](../adr/ADR-267.md). Respeitar [gravações pendentes na origem](01-gravacoes.md). A consulta de contexto não altera o destino de operações já enviadas. Se uma gravação na origem estiver sem confirmação, manter a troca suspensa conforme o [ADR-251](../adr/ADR-251.md).
- Em sessão inválida, devolver UNAUTHENTICATED. Aplicar o [ADR-193](../adr/ADR-193.md) e interromper os [fluxos da sessão encerrada](../adr/ADR-194.md), inclusive os ociosos. Revalidar antes de cada envio. Preservar tarefas persistentes ainda autorizadas. O [MFA](../adr/ADR-192.md) continua fora da V1.0.

### Complemento físico aprovado

Usar identity.sessions e os índices da MD-03. Registrar revoked_at ao encerrar a sessão e verificar a titularidade na mesma transação. Para EndOtherSessions, registrar a intenção confirmada junto à revogação em identity.session_revocations, com session_id UUID referenciando a sessão solicitante, idempotency_key TEXT e confirmed_at TIMESTAMPTZ obrigatórios. Chave primária em (session_id, idempotency_key). Manter o registro enquanto a sessão puder repetir a operação e aplicar o descarte por finalidade da [MD-19](../data-model/19-auditoria.md).

Reutilizar os [vínculos da MD-02](../data-model/02-acesso.md). Mapear display_name a identity.workspaces.display_name TEXT obrigatório e não vazio. Consultar os vínculos vigentes por usuário e workspace. Não persistir na sessão uma cópia das seções, das capacidades ou do workspace ativo.

### Verificações previstas

1. Trocar do espaço A para B com uma leitura de A em trânsito. Verificar que nenhum dado de A aparece em B. Revogar o acesso a B entre a seleção e a resposta e conferir a tela neutra.
2. Encerrar as demais sessões, perder a confirmação e abrir uma nova sessão. Repetir com a chave original e verificar que a nova sessão permanece ativa.
3. Encerrar uma entre duas sessões do mesmo dispositivo durante o acompanhamento de uma tarefa. Conferir que apenas o fluxo da sessão encerrada é interrompido e que o worker revalida a autorização da tarefa.

### Exclusão definitiva de espaço · [UX-27](../ux/27-exclusao-espacos.md) aprovada em 31/12/2026

Especificação das chamadas de Identity. Campos obrigatórios. Autenticar pela sessão e verificar a titularidade conforme o [ADR-214](../adr/ADR-214.md) nas duas chamadas, mesmo com espaço desativado. O papel de administrador geral não concede esse direito.

- PreviewWorkspaceDeletion recebe 1 · workspace_id string UUID. Retornar 1 · impact_version int64 positiva e 2 · impacts lista de códigos de impacto autorizados sobre membros, dados, automações e retenções. Mostrar a irreversibilidade e o bloqueio imediato. Não antecipar a exclusão.
- ConfirmWorkspaceDeletion recebe 1 · workspace_id string UUID, 2 · impact_version int64 e 3 · idempotency_key string não vazia. Revalidar o impacto e a titularidade na confirmação. Exigir nova prévia se houver alteração relevante. Registrar a operação da [MD-02](../data-model/02-acesso.md), o bloqueio, a auditoria e o evento de encerramento das automações atomicamente. Retornar 1 · operation_id string UUID e 2 · confirmed_at Timestamp do servidor. A confirmação inicia o processamento. Não anunciar remoção integral.
- Recusar GetWorkspaceContext, novas leituras, gravações e execuções do espaço bloqueado, inclusive na reconexão. Restringir os workers de exclusão à operação e aos recursos autorizados. Preservar a sessão nos demais espaços elegíveis. Uma repetição não cria nova operação nem renova o prazo. Jamais reabrir o acesso para recuperar uma resposta perdida.
- Verificar perda de titularidade entre as chamadas, confirmação duplicada, sessão em outro dispositivo, falha parcial e retenção simultânea. A meta interna de 24 horas não é prazo de expiração de backups nem janela de cancelamento.
