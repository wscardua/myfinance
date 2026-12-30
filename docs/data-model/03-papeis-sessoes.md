# MD-03 — Papéis por escopo e sessões

**Opção B aprovada** · v1.2 · 30/12/2026 · [Etapa 7](INDEX.md)

## Decisão estrutural

A [FEATURE 30](../features/FEATURE-30.md) distingue administração da plataforma e participação em espaços financeiros. A [MD-02](02-acesso.md) vincula a consulta restrita à participação vigente. A decisão estabelece quantos papéis podem valer simultaneamente em cada escopo.

| Opção | Organização | Consequência |
|---|---|---|
| A · Papéis cumulativos | Somar permissões de vários papéis vigentes dentro do mesmo escopo. | Facilita combinar funções, mas uma permissão removida de um papel pode continuar autorizada por outro. |
| B · Um papel por escopo | Um papel por vínculo vigente e, separadamente, no máximo um papel administrativo por usuário. | Simplifica verificar e revogar permissões. Combinações novas podem exigir outro perfil ou uma concessão específica prevista nas regras de negócio. |

## Decisão aprovada · 30/12/2026

**Opção B.** Atribuir um papel por vínculo vigente e, separadamente, no máximo um papel administrativo por usuário. Uma pessoa pode ter papéis diferentes em espaços distintos. O papel administrativo não libera conteúdo privado. Preservar a análise de [feedback](../adr/ADR-234.md) e o [atendimento direto](../adr/ADR-345.md) exclusivos do administrador geral. Manter o [MFA](../adr/ADR-192.md) como melhoria futura.

### Modelo físico de Identity

Campos obrigatórios salvo indicação contrária. Os catálogos são globais e distinguem os escopos platform e workspace. Aplicar as convenções da [ARQ-04](../architecture/ARQ-04-data.md) e da [MD-01](01-chaves.md).

| Tabela | Campos | Restrições e uso |
|---|---|---|
| identity.roles e identity.permissions | Cada catálogo tem id UUID, scope TEXT e code TEXT | Chave primária id. Unicidade de (scope, code) e de (scope, id) para as referências compostas. |
| identity.role_permissions | scope TEXT, role_id UUID, permission_id UUID | Chave primária nas três colunas. Referências compostas com scope aos dois catálogos impedem misturar escopos. |
| identity.memberships | Adicionar role_id UUID e role_scope TEXT fixo em workspace ao [vínculo](02-acesso.md) | Referenciar roles (scope, id) por (role_scope, role_id). Registrar alterações de papel em auditoria. |
| identity.platform_roles | user_id UUID, role_scope TEXT fixo em platform, role_id UUID | Chave primária user_id referencia users.id. Mesma referência composta a roles. Ausência de linha indica ausência de papel administrativo. |
| identity.sessions | id UUID, user_id UUID, client TEXT, device_label TEXT opcional, created_at, last_seen_at, expires_at e revoked_at opcional, todos os instantes TIMESTAMPTZ | Chave primária id e referência a users.id. Indexar (user_id, last_seen_at) onde revoked_at IS NULL e filtrar a expiração ao listar sessões. |
| identity.session_revocations | session_id UUID, idempotency_key TEXT, confirmed_at TIMESTAMPTZ | Chave primária (session_id, idempotency_key). Referenciar a sessão solicitante e registrar a intenção na transação de encerramento das demais sessões conforme a [PB-05](../contracts/05-sessoes.md). |

Cada aplicação ou dispositivo pode manter sessões distintas. A sessão identifica o usuário. O servidor revalida o vínculo, o papel, a ação e o recurso em cada acesso. Uma revogação passa a valer imediatamente, inclusive nas sessões já abertas. Não gravar na sessão uma cópia definitiva das permissões. Aplicar os mesmos critérios aos workers e derivados conforme [REV-03 e REV-04](../architecture/REVIEW.md).

A mudança de papel encerra [delegações incompatíveis](../adr/ADR-177.md). Recuperar o papel não restaura essas delegações. Distinguir [exportação própria e de terceiros](../adr/ADR-204.md). Manter a titularidade do workspace sujeita aos [requisitos de transferência](../adr/ADR-219.md), sem permitir mudança de proprietário pela simples edição de um papel.

### Verificações previstas

- Retirar uma permissão do papel durante uma sessão ativa. Negar a próxima operação afetada e revalidar o acesso antes de enviar novos dados por fluxos abertos.

- Um usuário é membro em A e visualizador em B. Alterar o papel em A não afeta B. Rejeitar papel administrativo em qualquer vínculo de workspace.
- Revogar [uma sessão](../adr/ADR-193.md) entre duas do mesmo dispositivo. [Interromper os fluxos](../adr/ADR-194.md) apenas da sessão revogada e impedir sua renovação. A tarefa persistente depende de autorização própria.
- Na [recuperação de senha](../adr/ADR-195.md), encerrar todas as sessões anteriores. Na [troca voluntária](../adr/ADR-196.md), invalidar as anteriores e emitir nova sessão apenas para o cliente que concluiu a troca. Uma falha de emissão mantém as anteriores inválidas.
