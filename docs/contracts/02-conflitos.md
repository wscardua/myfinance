# PB-02 — Conflitos de edição e releitura

**Opção B aprovada** · v1.1 · 30/12/2026 · [Etapa 8](INDEX.md)

## Base aprovada

O [ADR-044](../adr/ADR-044.md) exige controle de versão. Os [ADRs 261](../adr/ADR-261.md), [262](../adr/ADR-262.md), [263](../adr/ADR-263.md) e [264](../adr/ADR-264.md) definem a comparação e a escolha explícita do usuário. A decisão é como obter os dados atuais depois de uma edição recusada por conflito.

| Opção | Contrato | Consequência |
|---|---|---|
| A · Dados no erro | Devolver a versão e os campos atuais autorizados junto com o conflito. | Evita uma chamada, mas exige tratar dados privados também nos detalhes de erro. |
| B · Releitura autorizada | Informar o conflito com um código comum e consultar o recurso pelo serviço de origem. | Acrescenta uma leitura quando há conflito. Mantém valores privados fora dos erros e reaproveita o contrato de consulta. |

## Decisão aprovada · 30/12/2026

**Opção B.** Retornar apenas o código de conflito e consultar os dados atuais pelo serviço de origem. Antes de comparar, distinguir conflito confirmado de resposta perdida. Se o resultado da gravação for incerto, aplicar a [PB-01](01-gravacoes.md). Uma diferença de versão, por si só, não informa quem alterou o registro.

### Contrato aprovado para uma despesa

Usar chamadas unárias no serviço de lançamentos da [ARQ-03](../architecture/ARQ-03-grpc.md). Os números abaixo pertencem a mensagens auxiliares distintas. O pedido de edição mantém a chave de idempotência da intenção e os dados próprios da operação.

| Mensagem | Campo | Tipo e regra |
|---|---|---|
| EditPrecondition | 1 · expected_version | int64 positivo obrigatório. Versão da operação revisada pelo usuário. |
| ConflictDetail | 1 · reason_code | string obrigatória com VERSION_CONFLICT no erro ABORTED. Excluir valores, descrições e cópias do pedido. |
| GetExpenseRequest | 1 · workspace_id, 2 · operation_id | Duas strings UUID obrigatórias. Consultar apenas no workspace original. |
| EditState | 1 · version | int64 positivo obrigatório na leitura, obtido na mesma visão dos campos autorizados da despesa. |

- Revalidar identidade, workspace e recurso antes de expor a existência de conflito. Para uma intenção já confirmada, aplicar o [ADR-044](../adr/ADR-044.md) antes de comparar versões. Para nova edição, validar a versão e a alteração na mesma transação curta. Em conflito, não modificar o lançamento, o saldo ou a versão.
- Na releitura, revalidar consulta e edição. Em caso de perda de acesso, aplicar o [descarte do formulário](../adr/ADR-260.md). Se a consulta estiver indisponível, manter a gravação suspensa. Nunca reenviar a edição automaticamente.
- Comparar o original em memória, a edição local e os campos atuais autorizados. Preservar os campos que o usuário não editou. Aceitar o estado atual dispensa gravação. Reaplicar mudanças exige revisão, ação explícita de salvar, nova chave para a intenção alterada e a versão recém-lida.
- Se houver outra mudança, renovar a comparação e preservar e destacar escolhas explícitas somente se os valores comparados, as permissões e as dependências permanecerem iguais. Deixar conflitos novos ou com dependências incertas sem seleção. O motor financeiro revalida a combinação final e preserva o histórico liquidado.

### Correspondência física aprovada

Reutilizar [financial.operations](../data-model/04-lancamentos.md) com version BIGINT obrigatório e positivo. Consultar pela chave única (workspace_id, id). Comparar a versão dentro da transação e avançá-la apenas ao confirmar uma alteração. O detalhe de conflito é transitório. Não criar tabela de cópias de formulários nem manter bloqueios durante a comparação.

### Verificação prevista

Duas sessões leem a versão 4. A primeira salva a versão 5. A segunda recebe ABORTED sem dados privados. Se o acesso for revogado antes da releitura, impedir a comparação. Com acesso válido, verificar que aceitar a versão 5 não gera escrita e que uma nova alteração concorrente interrompe o salvamento revisado.

Durante a revisão, alterar apenas a categoria em outra sessão. Se a escolha sobre o valor continuar independente e autorizada, preservá-la. Solicitar nova escolha para a categoria em conflito e aguardar a ação explícita de salvar.
