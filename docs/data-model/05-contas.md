# MD-05 — Contas financeiras, contas contábeis e saldos

**Pendente de aprovação** · v1.0 · 30/12/2026 · [Etapa 7](INDEX.md)

## Base aprovada

A [FEATURE 02](../features/FEATURE-02.md) permite contas independentes e subcontas com extrato próprio. Uma conta agrupadora apenas consolida as subcontas autorizadas. O [livro único](../adr/ADR-014.md) também precisa de contas internas para contrapartidas de abertura, despesas e conversões. A [MD-04](04-lancamentos.md) vincula cada partida a uma conta contábil na moeda correspondente.

## Decisão estrutural

| Opção | Organização | Consequência |
|---|---|---|
| A · Cadastro único | Reunir contas do usuário, agrupadoras e contas internas em uma tabela, distinguindo seus tipos. | Reduz vínculos, mas exige restrições por tipo e filtros para evitar expor contrapartidas técnicas ou movimentar agrupadoras. |
| B · Cadastros separados | Manter as contas visíveis em accounts e os destinos das partidas em ledger_accounts. | Separa as regras de apresentação das regras contábeis. Exige manter o vínculo e validar sua moeda. |

## Recomendação para validação

**Opção B.** Cada conta independente ou subconta tem uma conta contábil de saldo para cada moeda habilitada. Agrupadoras não têm conta contábil própria. Contas técnicas não aparecem na lista de contas nem entram no patrimônio como recursos próprios. A separação preserva um único livro por workspace.

### Recorte físico proposto

Financial mantém as três tabelas no schema financial. Aplicar a [MD-01](01-chaves.md) e exigir workspace_id UUID em todas as linhas. Campos obrigatórios exceto quando indicado.

| Tabela | Campos adicionais | Integridade e consultas |
|---|---|---|
| accounts | id UUID, name TEXT, kind TEXT, parent_id UUID opcional, visibility TEXT, version BIGINT | Chave primária id. Unicidade de (workspace_id, id). Referenciar o agrupador no mesmo espaço. Indexar (workspace_id, parent_id) para listar subcontas. |
| ledger_accounts | id UUID, account_id UUID opcional, currency_code TEXT, purpose TEXT | Chave primária id. Unicidade de (workspace_id, id, currency_code) para partidas e saldos. Para contas de saldo, exigir a referência composta a accounts e unicidade de (workspace_id, account_id, currency_code). Para contas internas, deixar account_id nulo. |
| current_balances | ledger_account_id UUID, currency_code TEXT, amount NUMERIC, version BIGINT | Chave composta (workspace_id, ledger_account_id, currency_code) que também referencia ledger_accounts. Valor finito com sinal, derivado das partidas válidas. |

- Exigir que apenas subcontas tenham pai e que o pai seja agrupador. Validar o tipo do destino ao criar ou alterar vínculos e impedir reclassificação que invalide partidas anteriores. Usar a mesma referência tripla nas partidas monetárias.
- A [seleção de consulta](02-acesso.md) incide sobre accounts. O agrupador não concede acesso às filhas. Não revelar detalhes de contrapartidas privadas. As [reservas virtuais](../adr/ADR-040.md) não duplicam o saldo.
- Gravar o [saldo atual](../adr/ADR-017.md) na mesma transação das partidas, com [controle de concorrência](../adr/ADR-044.md). Manter o [livro como fonte oficial](../adr/ADR-016.md) e calcular o [histórico sob demanda](../adr/ADR-018.md). Preservar o [custo por conta e moeda](../business-rules/01-nucleo-financeiro.md).

### Verificações previstas

Duas subcontas em BRL com R$ 800 e R$ 200 somam R$ 1.000 para quem pode consultar ambas. Quem só pode consultar a primeira vê R$ 800 no consolidado autorizado. Uma transferência de R$ 100 entre elas sem tarifa produz saldos de R$ 700 e R$ 300. O total de ambas permanece R$ 1.000. Rejeitar lançamento direto na agrupadora ou partida em USD contra uma conta contábil em BRL.
