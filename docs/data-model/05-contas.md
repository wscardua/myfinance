# MD-05 — Contas financeiras, contas contábeis e saldos

**Opção B aprovada** · v1.6 · 31/12/2026 · [Etapa 7](INDEX.md)

## Base aprovada

A [FEATURE 02](../features/FEATURE-02.md) permite contas independentes e subcontas com extrato próprio. Uma conta agrupadora apenas consolida as subcontas autorizadas. O [livro único](../adr/ADR-014.md) também precisa de contas internas para contrapartidas de abertura, despesas e conversões. A [MD-04](04-lancamentos.md) vincula cada partida a uma conta contábil na moeda correspondente.

## Decisão estrutural

| Opção | Organização | Consequência |
|---|---|---|
| A · Cadastro único | Reunir contas do usuário, agrupadoras e contas internas em uma tabela, distinguindo seus tipos. | Reduz vínculos, mas exige restrições por tipo e filtros para evitar expor contrapartidas técnicas ou movimentar agrupadoras. |
| B · Cadastros separados | Manter as contas visíveis em accounts e os destinos das partidas em ledger_accounts. | Separa as regras de apresentação das regras contábeis. Exige manter o vínculo e validar sua moeda. |

## Decisão aprovada · 30/12/2026

**Opção B.** Cada conta independente ou subconta tem uma conta contábil de saldo para cada moeda habilitada. Agrupadoras não têm conta contábil própria. Contas técnicas não aparecem na lista de contas nem entram no patrimônio como recursos próprios. A separação preserva um único livro por workspace.

### Recorte físico aprovado

Financial mantém as três tabelas no schema financial. Aplicar a [MD-01](01-chaves.md) e exigir workspace_id UUID em todas as linhas. Campos obrigatórios exceto quando indicado.

| Tabela | Campos adicionais | Integridade e consultas |
|---|---|---|
| accounts | id UUID, name TEXT, kind TEXT, parent_id UUID opcional, visibility TEXT, version BIGINT, archived_at TIMESTAMPTZ opcional, closed_through DATE opcional | Chave primária id. Unicidade de (workspace_id, id). Referenciar o agrupador no mesmo espaço. Indexar (workspace_id, parent_id) para listar subcontas. |
| ledger_accounts | id UUID, account_id UUID opcional, currency_code TEXT, purpose TEXT | Chave primária id. Unicidade de (workspace_id, id, currency_code) para partidas e saldos. Para contas de saldo, exigir a referência composta a accounts e unicidade de (workspace_id, account_id, currency_code). Para contas internas, deixar account_id nulo. |
| account_openings | ledger_account_id UUID, currency_code TEXT, opening_date DATE, operation_id UUID | Uma abertura vigente por (workspace_id, ledger_account_id, currency_code). Referenciar ledger_accounts por essa chave e operations por (workspace_id, operation_id). |
| current_balances | ledger_account_id UUID, currency_code TEXT, amount NUMERIC, version BIGINT | Chave composta (workspace_id, ledger_account_id, currency_code) que também referencia ledger_accounts. Valor finito com sinal, derivado das partidas válidas conforme a [MD-06](06-precisao.md). |

- Exigir que apenas subcontas tenham pai e que o pai seja agrupador. Validar o tipo do destino ao criar ou alterar vínculos e impedir reclassificação que invalide partidas anteriores. Usar a mesma referência tripla nas partidas monetárias.
- Na [UX-05](../ux/05-saldo-inicial.md), registrar a abertura confirmada na mesma transação da [operação](04-lancamentos.md). Para saldo diferente de zero, derivar o saldo das partidas da conta e da contrapartida interna de abertura, com sinal conforme o valor informado. Para zero explícito, registrar a operação sem partidas. Adiar não cria registro. Preservar o histórico de correções e impedir duas aberturas vigentes mesmo com intenções distintas.
- A [seleção de consulta](02-acesso.md) incide sobre accounts. O agrupador não concede acesso às filhas. Não revelar detalhes de contrapartidas privadas. As [reservas virtuais](../adr/ADR-040.md) não duplicam o saldo.
- Gravar o [saldo atual](../adr/ADR-017.md) na mesma transação das partidas, com [controle de concorrência](../adr/ADR-044.md). Manter o [livro como fonte oficial](../adr/ADR-016.md) e calcular o [histórico sob demanda](../adr/ADR-018.md). Preservar o [custo por conta e moeda](../business-rules/01-nucleo-financeiro.md).
- Consolidar por moeda antes de aplicar as [regras de conversão](../adr/ADR-035.md). A atualização de todas as contas afetadas é atômica. Uma falha reverte as partidas e os saldos. A repetição da mesma intenção não reaplica a variação.
- Preservar os cortes de efeito e de conhecimento nas [consultas históricas](../adr/ADR-019.md). A reconstrução deve coincidir com o saldo atual quando considerar os mesmos fatos e o mesmo corte.

**Arquivamento · [PB-25](../contracts/25-arquivamento.md).** Impedir o arquivamento com saldo positivo ou negativo, subconta ativa, transferência em trânsito ou operação futura dependente. A reativação exige autorização própria.

A [PB-29](../contracts/29-fechamento.md) complementa essas tabelas com account_closure_history e account_closure_previews. O corte é inclusivo. A ausência de corte indica que todos os períodos estão abertos. Reativar uma conta preserva o corte.

### Verificações previstas

Duas subcontas em BRL com R$ 800 e R$ 200 somam R$ 1.000 para quem pode consultar ambas. Quem só pode consultar a primeira vê R$ 800 no consolidado autorizado. Uma transferência de R$ 100 entre elas sem tarifa produz saldos de R$ 700 e R$ 300. O total de ambas permanece R$ 1.000. Rejeitar lançamento direto na agrupadora ou partida em USD contra uma conta contábil em BRL.

Uma conta com R$ 800 e US$ 200 mantém dois saldos independentes. Sem cotação elegível, exibir os valores nativos e marcar a consolidação em reais como parcial. Reprocessar a transferência do exemplo anterior deve manter R$ 700 e R$ 300.

### Primeira conta de saldo · [V0.1](../roadmap/V01.md) · 31/12/2026

Para a [PB-23](../contracts/23-cadastros.md), adicionar a financial.accounts global_institution_id e workspace_institution_id UUID opcionais e mutuamente exclusivos. Exigir uma referência para o cenário de conta corrente da V0.1. Validar a global pelo contrato do catálogo e a privada pela chave composta de workspace_institutions no mesmo espaço. Indexar a consulta de contas ativas por espaço, nome e id. Aplicar a [MD-02](02-acesso.md) antes de paginar.

Na criação, iniciar as versões de cadastro e saldo em 1, com projeção de saldo zero e sem partidas. Derivar has_opening de account_openings. Manter o controle de versão de saldo independente do cadastro. Alterar o nome não modifica o livro.

Em financial.account_creation_receipts, usar chave composta por workspace_id UUID, actor_id UUID e idempotency_key TEXT. Guardar a impressão do pedido normalizado, account_id UUID, versão original BIGINT positiva e confirmed_at TIMESTAMPTZ. Vincular a conta no mesmo espaço. Garantir que duas tentativas simultâneas da mesma intenção não criem duas contas.
