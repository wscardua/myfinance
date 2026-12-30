# ARQ-03 — Comunicação e contratos gRPC

**Aprovada conceitualmente** · v1.19 · 30/12/2026 · [Índice](../INDEX.md)

Aplicar com a [revisão aprovada](REVIEW.md) e os [ADRs](../adr/INDEX.md). Exemplos, candidatos e valores preliminares continuam sujeitos a validação.

1. gRPC como protocolo principal.
2. Contract-first com Protobuf e Buf.
3. Serviços gRPC organizados por domínio.
4. Tipos financeiros compartilhados.
5. Autenticação e autorização centralizadas.
6. Idempotência e controle de concorrência.
7. Streaming estruturado de IA.
8. Upload e download documental via gRPC.
9. Tarefas assíncronas persistentes.
10. Canal de notificações em tempo real.
11. Deadlines, reconexão e retries controlados.
12. Versionamento e geração automática de clientes.
13. gRPC-Web para administração web.

gRPC tradicional sobre HTTP/2, protegido por TLS em produção.

## 8.1. Clientes

**Desktop**

- Electron.
- React.
- TypeScript.
- Vite.
- Tailwind CSS e shadcn/ui, inicialmente candidatos e aprovados na [ARQ-11.02](../adr/ADR-237.md) para a biblioteca compartilhada com o portal administrativo.
- TanStack Query, inicialmente candidato, aprovado na [ARQ-11.121](../adr/ADR-356.md) para consultas do desktop.
- Zustand, inicialmente candidato, aprovado na [ARQ-11.122](../adr/ADR-357.md) para o estado visual compartilhado do desktop.
- Recharts, inicialmente candidato, aprovado na [ARQ-11.123](../adr/ADR-358.md) para gráficos financeiros.

O cliente gRPC deverá executar preferencialmente no processo
principal do Electron utilizando @grpc/grpc-js.

**O renderer terá acesso a operações específicas via**

- IPC.
- Preload.
- Context Bridge.
- Context Isolation.

Evitar exposição direta de APIs privilegiadas do Electron.

**Mobile futuro**

- Flutter e Dart como proposta prioritária.
- A escolha definitiva, antes prevista para a ARQ-11, foi [adiada pela ARQ-11.119](../adr/ADR-354.md) para o planejamento da versão móvel, fora da V1.0.

**Administração**

- React Web.
- [TanStack Query](../adr/ADR-356.md) com instância própria do portal.
- [Zustand](../adr/ADR-357.md) para o estado visual compartilhado do portal, separado do desktop.
- gRPC-Web.
- Camada de compatibilidade ou proxy.
- Considerar limitações de client streaming e
  streaming bidirecional em navegadores.

## 8.2. Organização dos contratos

A [etapa 8](../contracts/INDEX.md) detalha as operações e os campos por domínio. A estrutura abaixo permanece como referência até a validação dos contratos.

```text
contracts/
├── buf.yaml
├── buf.gen.yaml
├── buf.lock
└── proto/
    └── finance/
        ├── common/v1/
        ├── auth/v1/
        ├── users/v1/
        ├── workspaces/v1/
        ├── accounts/v1/
        ├── transactions/v1/
        ├── transfers/v1/
        ├── categories/v1/
        ├── suppliers/v1/
        ├── credit_cards/v1/
        ├── currencies/v1/
        ├── recurring/v1/
        ├── budgets/v1/
        ├── planning/v1/
        ├── imports/v1/
        ├── reconciliation/v1/
        ├── documents/v1/
        ├── intelligence/v1/
        ├── analytics/v1/
        ├── notifications/v1/
        ├── jobs/v1/
        └── administration/v1/
```

## 8.3. Tipos de comunicação

**Unary**

- Cadastros, consultas e operações financeiras. A [PB-06](../contracts/06-operacoes.md) separa os métodos de escrita por ação financeira e compartilha WriteContext e OperationReceipt.

**Server Streaming**

- IA.
- Notificações.
- Progresso.
- Download.

**Client Streaming**

- Envio de documentos em blocos.

**Bidirectional Streaming**

- Quando existir necessidade real.

## 8.4. Tipos financeiros

A [PB-04](../contracts/04-compatibilidade.md) detalha os campos e a validação de Money, ExchangeRate, AssetQuantity e CivilDate.

**Money**

- amount: string decimal.
- currency: string com código monetário.

**ExchangeRate**

- source_currency.
- target_currency.
- rate: string decimal.

No backend utilizar Decimal.
No PostgreSQL utilizar NUMERIC.

Não utilizar float ou double para valores financeiros.

UUIDs como identificadores.
Datas civis separadas de timestamps.
Listagens com paginação por cursor quando apropriado. Em históricos de ordenação imutável, continuar pela última chave com desempate por UUID. A [PB-03](../contracts/03-paginacao.md) preserva temporariamente a sequência de identificadores em “Minhas solicitações”. A cada página, revalidar a autoria dos itens e recalcular o total autorizado.

## 8.5. Segurança e resiliência

- Credenciais nos metadados gRPC.
- Autenticação.
- Autorização.
- Validação do workspace.
- Identificação do usuário.
- Verificação de quotas.
- Auditoria.
- Request ID.
- Versão do cliente.
- Renovação controlada de sessão.
- A [PB-05](../contracts/05-sessoes.md) reúne vínculo, seções autorizadas e capacidades em GetWorkspaceContext. Consultar os dados de cada recurso pelo serviço responsável e revalidar o acesso em cada chamada.
- [Interromper os fluxos da sessão encerrada](../adr/ADR-194.md), inclusive WatchJob, notificações e transmissão de respostas da IA. Revalidar antes de cada envio e exigir autenticação e autorização válidas na reconexão.
- Reutilização de canais.
- Health checks.
- Backoff exponencial com jitter.
- Limite de tentativas.
- Deadlines explícitos.
- Cancelamento.
- Limites de mensagens.
- Encerramento gracioso.

**Timeouts preliminares sugeridos, sujeitos a benchmarks**

- Consultas simples: 5 segundos.
- Operações financeiras: 15 segundos.
- Simulações: 30 segundos.
- IA: até 120 segundos.
- Uploads e downloads: configuráveis.

**Idempotência**

A [PB-01](../contracts/01-gravacoes.md) define uma consulta de leitura por domínio com mensagens comuns. Revalidar o acesso e consultar a intenção original sem repetir a gravação. A ausência de resultado conclusivo mantém a situação desconhecida.

- Chaves únicas por operação.
- Escopo por usuário, workspace e operação.
- Persistência transacional da chave e do resultado.
- Verificação do conteúdo da solicitação.
- Prevenção de duplicidade após perda de conexão.
- Controle de versão para concorrência otimista. A [PB-02](../contracts/02-conflitos.md) sinaliza a versão desatualizada com ABORTED e VERSION_CONFLICT, sem valores privados. Consultar novamente o recurso no serviço de origem e revalidar as permissões antes da comparação.

## 8.6. Streaming estruturado de IA

A [PB-16](../contracts/16-respostas.md) permite transmitir blocos independentes após validação no servidor. Aguardar a conferência conjunta quando uma ressalva puder mudar o sentido ou houver dúvida sobre a independência. Revalidar o acesso e a etapa ativa antes de cada envio.

**Eventos conceituais**

- REQUEST_ACCEPTED
- CONTEXT_LOADING
- TOOL_STARTED
- TOOL_COMPLETED
- RESPONSE_DELTA
- ACTION_PROPOSED
- RESPONSE_COMPLETED

O objetivo é criar interfaces guiadas e apresentar progresso
de operações, sem depender de uma janela de chat.

Não expor raciocínio interno dos modelos.

## 8.7. Contratos documentais

A [PB-14](../contracts/14-envios.md) retoma a mesma intenção a partir do primeiro byte ainda não confirmado pelo servidor. Revalidar o acesso e a identidade do arquivo antes de concluir. Uma retomada não cria outro cadastro nem repete o processamento.

- BeginUpload.
- UploadDocument.
- GetUploadStatus.
- CompleteUpload.
- DownloadDocument.
- SearchDocuments.
- GetDocumentExcerpt.
- ListDocuments.
- GetDocumentStatus.
- WatchDocumentProcessing.

A [PB-15](../contracts/15-consulta-documental.md) separa a lista de resultados da consulta de trechos. Na busca manual, carregar texto somente a pedido e revalidar o acesso ao cadastro, à versão e à geração antes de exibi-lo.

Acesso ao S3 coordenado pelo servidor.

URLs pré-assinadas poderão ser avaliadas futuramente para
transferência direta de arquivos.

## 8.8. Contratos de tarefas

- GetJob.
- ListJobs.
- WatchJob.
- [CancelJob](../adr/ADR-154.md) registra o pedido autorizado de forma idempotente. GetJob e WatchJob distinguem o pedido em andamento do cancelamento local confirmado.
- RetryJob.

GetJob e WatchJob indicam [“Aguardando revisão”](../adr/ADR-161.md) no progresso quando o trabalho restante depende de intervenção humana. A indicação preserva os estados da fila.

Uma tarefa persistente já aceita deverá continuar mesmo se
o cliente fechar o aplicativo.

A [PB-19](../contracts/19-reconexao.md) recupera o estado atual das tarefas e os avisos relevantes individualmente. Reconectar não repete comandos nem marca mensagens como lidas. WatchNotifications retoma o fluxo por cursor. Se a posição expirar, usar ListNotifications para recuperar a seleção autorizada antes de retomar o fluxo.

## 8.9. Erros

- INVALID_ARGUMENT
- NOT_FOUND
- UNAUTHENTICATED
- PERMISSION_DENIED
- ALREADY_EXISTS
- FAILED_PRECONDITION
- ABORTED
- RESOURCE_EXHAUSTED
- UNAVAILABLE
- INTERNAL

Padronizar códigos de negócio, mensagens seguras e rastreamento conforme o [ErrorDetail da PB-04](../contracts/04-compatibilidade.md).

## 8.10. Versionamento

A [PB-04](../contracts/04-compatibilidade.md) combina a versão do cliente com as funções opcionais disponíveis no contexto autenticado. A lista orienta a interface. O servidor revalida a versão, as permissões e a disponibilidade em cada operação.

- Não renumerar campos Protobuf.
- Reservar nomes e números removidos.
- Preferir alterações aditivas.
- Versionar alterações incompatíveis.
- Manter compatibilidade entre clientes.
- Gerar clientes automaticamente.
- Validar contratos com Buf em CI.
