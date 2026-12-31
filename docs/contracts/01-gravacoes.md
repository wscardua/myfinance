# PB-01 — Consulta de gravações após perda de conexão

**Opção B aprovada** · v1.4 · 31/12/2026 · [Etapa 8](INDEX.md)

## Base aprovada

O [ADR-251](../adr/ADR-251.md) exige consultar o resultado sem reenviar a gravação. Ao reabrir o desktop, usar apenas a [referência temporária protegida](../adr/ADR-252.md). O [ADR-044](../adr/ADR-044.md) preserva a intenção original e exige revalidar o acesso. A decisão trata de como expor essa consulta nos serviços gRPC.

| Opção | Contrato | Consequência |
|---|---|---|
| A · Serviço central | Uma consulta encaminha a solicitação ao domínio responsável. | Simplifica a chamada no cliente. Concentra o roteamento e exige manter um catálogo central de operações. |
| B · Consulta por domínio com mensagens comuns | Cada serviço que aceita gravações recuperáveis expõe a mesma consulta de leitura. | O domínio verifica o recurso e interpreta seu próprio resultado. Exige manter os estados e erros consistentes entre serviços. |

## Decisão aprovada · 30/12/2026

**Opção B.** Começar pelo salvamento de uma despesa. O desktop identifica o serviço pela operação original. A consulta usa uma chamada unária e não exige armazenar o formulário para reenvio.

### Mensagens para o primeiro caso

Exemplo de RPC em TransactionsService, com nome provisório GetWriteOutcome. Tipos comuns em finance.common.v1. Os números são locais a cada mensagem.

| Mensagem | Número e campo | Tipo e presença | Regra |
|---|---|---|---|
| GetWriteOutcomeRequest | 1 · workspace_id | string obrigatória | UUID do workspace de origem, mesmo se a tela atual mudou. |
| GetWriteOutcomeRequest | 2 · operation | string obrigatória | Identificador estável de operação aceito pelo serviço. Recusar valores desconhecidos. |
| GetWriteOutcomeRequest | 3 · idempotency_key | string obrigatória | Mesma chave do envio original. O identificador de rastreamento da consulta é independente. |
| GetWriteOutcomeResponse | 1 · outcome | enum obrigatório | UNSPECIFIED = 0 é inválido como resultado. SUCCEEDED = 1, FAILED = 2, UNKNOWN = 3. |
| GetWriteOutcomeResponse | 2 · resource_id | string opcional | UUID do lançamento somente em sucesso e com leitura autorizada. |
| GetWriteOutcomeResponse | 3 · reason_code | string opcional | Código seguro de negócio somente em falha definitiva. |

- Derivar o usuário da sessão autenticada nos metadados. Revalidar workspace e recurso no servidor. Usar UNAUTHENTICATED para sessão inválida, PERMISSION_DENIED para acesso negado sem revelar a existência de gravações alheias e INVALID_ARGUMENT para campos inválidos.
- Consultar apenas o registro de idempotência do domínio pela combinação única de usuário, workspace, operação e chave. O resultado financeiro confirmado integra a transação da [MD-04](../data-model/04-lancamentos.md). A leitura não cria intenção, tarefa ou lançamento.
- Devolver FAILED apenas com evidência definitiva da rejeição. Sem evidência conclusiva, inclusive após expiração do registro, devolver UNKNOWN. Uma indisponibilidade da consulta produz UNAVAILABLE e mantém a incerteza. Limitar novas consultas conforme o ADR-251.
- O resultado resume o envio original. A consulta do lançamento atual exige autorização própria. Não devolver valores, descrições, credenciais ou cópia do pedido.

### Complemento físico para Financial

Detalhar o registro de idempotência previsto no ADR-044 em `financial.write_outcomes`. A resposta da consulta deriva desse registro. Não manter uma segunda cópia do resultado em um serviço central.

| Campos | Tipo, presença e integridade |
|---|---|
| id, workspace_id, user_id | UUID obrigatórios. Chave primária em id e unicidade de (workspace_id, id) conforme a [MD-01](../data-model/01-chaves.md). |
| operation, idempotency_key | TEXT obrigatórios. Índice único em (workspace_id, user_id, operation, idempotency_key) para a consulta e a disputa entre envios simultâneos. |
| request_fingerprint | Referência de comparação do conteúdo original em BYTEA obrigatório, calculada pelo servidor. Definir os campos relevantes por operação. Não usar o identificador de rastreamento na comparação. |
| outcome, operation_id, reason_code | Estado TEXT obrigatório. Sucesso exige operation_id UUID vinculado a financial.operations no mesmo workspace e motivo nulo. Rejeição definitiva exige motivo TEXT e vínculo nulo. UNKNOWN é calculado na leitura. |
| operation_version | BIGINT positivo obrigatório no sucesso e nulo na rejeição. Preservar a versão do recibo original definido na [PB-06](06-operacoes.md). |
| recorded_at | TIMESTAMPTZ obrigatório. Aplicar a política de retenção validada para a operação. Não confundir expiração da referência local com descarte no servidor. |

Resolver o lançamento por meio da operação confirmada. Manter o vínculo mínimo necessário para revalidar os recursos de origem. Se a autorização não puder ser comprovada, omitir o resultado. Registrar uma rejeição definitiva somente quando a intenção não puder ser efetivada por outra tentativa concorrente. Um erro transitório não encerra a intenção.

Para a [PB-35](35-propostas.md), consultar o recibo do grupo em financial.proposal_confirmations e suas operações vinculadas. O formato de write_outcomes acima continua destinado a uma operação por intenção.

### Verificações previstas

1. A despesa foi confirmada e a resposta se perdeu. Duas consultas retornam o mesmo sucesso, com um único lançamento e um único efeito no saldo.
2. A primeira consulta ocorre antes da confirmação. Exibir a pendência e consultar novamente sem gravar. A ausência de registro não autoriza uma nova despesa automática.
3. Revogar acesso antes da consulta ou entrar com outra conta. Impedir a exposição do resultado. A revogação não comprova falha da gravação. [Remover apenas as referências afetadas](../adr/ADR-256.md). Ao sair, limpar as referências conforme o [ADR-253](../adr/ADR-253.md).

### Recuperação cadastral · [V0.1](../roadmap/V01.md) · 31/12/2026

Para CreateAccount na [PB-23](23-cadastros.md), usar GetWriteOutcome no serviço de contas. A operação identifica o recibo de criação da [MD-05](../data-model/05-contas.md). Nesse serviço, resource_id identifica a conta autorizada. Retornar SUCCEEDED com o identificador após confirmação e UNKNOWN na ausência de evidência conclusiva. Não inferir rejeição de uma consulta vazia. Preservar o contrato das operações financeiras e consultar a abertura separadamente pela [PB-17](17-configuracao.md).
