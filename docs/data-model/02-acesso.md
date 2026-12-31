# MD-02 — Vínculos e acesso a recursos restritos

**Opção B aprovada** · v1.5 · 31/12/2026 · [Etapa 7](INDEX.md)

## Regras já aprovadas

A [FEATURE 30](../features/FEATURE-30.md) distingue a pessoa do vínculo com o workspace. A [saída](../adr/ADR-182.md) encerra o vínculo e as seleções individuais de consulta a recursos restritos de terceiros. Um novo convite aceito cria outro vínculo. A [suspensão temporária](../adr/ADR-183.md) bloqueia o acesso e conserva o vínculo. Ao reativar, revalidar as seleções ainda vigentes e o papel atual.

A [visibilidade](../adr/ADR-174.md) pode ser privada, compartilhada ou restrita. O acesso a um recurso exige autorização própria. Consultar uma conta não libera seus documentos. A titularidade não é uma seleção individual de terceiro.

## Modelo parcial de identidade

Aplicar a [MD-01](01-chaves.md). Identity responde pelos registros abaixo. Os campos listados são obrigatórios, exceto os marcados como opcionais. Este recorte cobre referências e ciclo de vida dos vínculos. A [MD-03](03-papeis-sessoes.md) define a composição dos papéis e o registro de sessões. Credenciais e convites serão detalhados separadamente.

| Tabela | Colunas do recorte | Integridade |
|---|---|---|
| identity.users | id UUID, created_at TIMESTAMPTZ | Chave primária id. Identidade pessoal independente do workspace. |
| identity.workspaces | id UUID, created_at TIMESTAMPTZ, display_name TEXT obrigatório e não vazio conforme a [PB-05](../contracts/05-sessoes.md) | Chave primária id. É a raiz do espaço, sem duplicar o próprio id em workspace_id. |
| identity.memberships | id UUID, workspace_id UUID, user_id UUID, joined_at TIMESTAMPTZ, suspended_at TIMESTAMPTZ opcional, ended_at TIMESTAMPTZ opcional, version BIGINT | Chave primária id. Referências às raízes workspaces.id e users.id. Unicidade em (workspace_id, id) para as referências de acesso. |

- Impedir duas participações simultâneas com índice único parcial em (workspace_id, user_id) onde ended_at IS NULL. Incluir os suspensos. Indexar (user_id, workspace_id) no mesmo subconjunto para listar os espaços do usuário.
- Exigir version positiva e datas de suspensão e saída iguais ou posteriores à entrada. Um vínculo encerrado é terminal. Registrar transições em auditoria. Ao reativar uma participação suspensa, limpar suspended_at sem apagar as evidências anteriores.
- Reservar a escrita ao domínio responsável. Revalidar a identidade e o contexto de acesso no servidor e aplicar RLS por transação conforme o [ADR-004](../adr/ADR-004.md).

## Alternativas avaliadas

Como registrar os membros selecionados individualmente para consultar contas, carteiras de criptoativos, projetos e documentos restritos?

| Opção | Organização | Consequência |
|---|---|---|
| A · Tabela genérica | Uma tabela com tipo e UUID do recurso. | Facilita consultas centralizadas, mas uma chave estrangeira comum não consegue validar o destino entre quatro tabelas. Exige controle adicional para evitar referências inválidas. |
| B · Tabela por tipo | Cada domínio mantém as seleções de seus recursos, com referências compostas para o recurso e o vínculo. | Permite validar diretamente os dois destinos no banco. Exige manter quatro tabelas e coordenar as migrações. |

## Decisão aprovada · 30/12/2026

**Opção B.** Usar as quatro tabelas abaixo apenas para consulta restrita. Identity mantém o vínculo. Cada domínio mantém a relação com seu recurso. A referência entre schemas não autoriza escrita em outro domínio. Coordenar encerramentos pelos [contratos públicos](../architecture/ARQ-02-backend.md).

| Tabela de consulta | Coluna do recurso | Destino no mesmo workspace |
|---|---|---|
| financial.account_readers | account_id | financial.accounts |
| financial.crypto_wallet_readers | wallet_id | financial.crypto_wallets |
| planning.project_readers | project_id | planning.projects |
| documents.document_readers | document_id | documents.documents |

Na [UX-23](../ux/23-acesso.md), cada domínio mantém uma prévia temporária por tipo de recurso. Registrar id, workspace_id, vínculo do autor e identificador do recurso em UUID, versão de acesso BIGINT positiva, modalidade, vínculos analisados, versões das permissões e expires_at TIMESTAMPTZ. Usar referências compostas no mesmo espaço e indexar vencimento para descarte. Não copiar conteúdo do recurso. Ao confirmar, atualizar a versão de acesso, encerrar seleções removidas, registrar novas concessões e consumir a prévia atomicamente com o recibo da intenção. Manter a auditoria independente do descarte.

Cada tabela tem id UUID como chave primária, workspace_id UUID, membership_id UUID, a coluna UUID do recurso e granted_at TIMESTAMPTZ obrigatórios. Apenas revoked_at TIMESTAMPTZ é opcional e não pode anteceder granted_at.

- Referenciar (workspace_id, membership_id) em identity.memberships (workspace_id, id) e o par (workspace_id, coluna do recurso) em (workspace_id, id) do destino. Não permitir que uma seleção mude de espaço, recurso ou vínculo.
- Usar índice único parcial por workspace, recurso e vínculo onde revoked_at IS NULL. Indexar (workspace_id, membership_id) no mesmo subconjunto para consultar e encerrar as seleções do membro. Uma nova concessão cria outra linha. Ao encerrar o vínculo, preencher revoked_at nas seleções ainda vigentes desse vínculo. Uma suspensão temporária por si só não preenche revoked_at.
- Autorizar consulta de terceiros a recurso restrito somente com vínculo ativo, papel elegível e seleção vigente. Revalidar na leitura e na gravação, inclusive em workers e dados derivados conforme [REV-04](../architecture/REVIEW.md). A saída bloqueia imediatamente o acesso mesmo durante o processamento da revogação. Preservar o histórico conforme a [retenção](../adr/ADR-216.md).
- Manter independentes a [edição](../adr/ADR-188.md), a [exportação](../adr/ADR-203.md) e a [gestão de participantes](../adr/ADR-176.md). A opção B não concede nenhuma dessas ações.

## Casos de verificação para a implementação

1. Rejeitar a seleção que combine um documento de A com um vínculo de B. Rejeitar também um recurso inexistente.
2. Suspender um membro, retirar sua seleção e reativar o vínculo. O documento permanece inacessível.
3. Encerrar a participação e aceitar outro convite com o mesmo papel. A nova participação não herda a seleção anterior.
4. Repetir uma concessão concorrente sem criar duas seleções vigentes. Revogar a consulta antes da execução de uma tarefa e impedir que ela devolva trechos do recurso.

### Exclusão de espaços · [UX-27](../ux/27-exclusao-espacos.md) aprovada em 31/12/2026

Detalhamento operacional da [PB-05](../contracts/05-sessoes.md) em Identity. Campos obrigatórios salvo indicação em contrário.

- identity.workspace_deletions guarda operation_id UUID primário, workspace_id UUID único, versão confirmada BIGINT positiva, chave de idempotência TEXT, confirmed_at e due_at TIMESTAMPTZ. Fixar due_at em confirmed_at mais 86.400 segundos. active_verified_at TIMESTAMPTZ permanece nulo até a verificação das etapas ativas. Indexar por due_at enquanto houver pendência. A operação sobrevive à remoção do cadastro ativo do espaço.
- identity.workspace_deletion_steps usa chave composta por operação, domínio e etapa. Registrar estado, revisão crescente BIGINT, updated_at TIMESTAMPTZ e código de falha opcional. Separar etapas de remoção e retenções por finalidade, permitindo que ambas coexistam. Nunca gravar cópias de documentos, mensagens ou valores. Cada domínio verifica seus próprios recursos e comunica o resultado autorizado.
- No vencimento, verificar as etapas em transação e registrar o evento de atraso uma única vez por operação e tipo na caixa de saída. Usar a mesma identidade na entrega. Se a verificação executar tarde, comparar o instante efetivo de conclusão com a meta e identificar atrasos já resolvidos. Uma conclusão no instante exato atende à meta.
- Limitar a guarda operacional ao acompanhamento e à reconciliação. Aplicar descarte por finalidade conforme o [ADR-216](../adr/ADR-216.md). A trilha da [MD-19](19-auditoria.md) e o [registro mínimo independente da restauração](../adr/ADR-218.md) têm ciclos próprios. A comprovação das dependências e os prazos por categoria permanecem na [L14](../architecture/GAPS.md).
