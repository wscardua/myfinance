# MD-04 — Integridade dos lançamentos financeiros

**Opção B aprovada** · v1.8 · 31/12/2026 · [Etapa 7](INDEX.md)

## Base aprovada

Financial traduz as operações em [partidas dobradas](../adr/ADR-013.md) e grava cada fato atomicamente. A [ARQ-05](../architecture/ARQ-05-financial.md) define o livro único por workspace e distingue [operação, lançamento e partida](../adr/ADR-015.md). Uma operação pode existir sem lançamentos. Cada lançamento monetário contém pelo menos duas partidas e deve fechar [por moeda](../adr/ADR-030.md). As [quantidades de criptoativos](../adr/ADR-055.md) têm balanceamento próprio por ativo.

## Decisão estrutural

| Opção | Verificação do conjunto de partidas | Consequência |
|---|---|---|
| A · Motor financeiro | Financial valida o conjunto. O banco aplica tipos, referências e restrições de cada linha. | Menor custo de gravação, mas uma falha no caminho de escrita pode deixar passar um lançamento desequilibrado. |
| B · Motor e banco | Manter a validação de Financial e verificar novamente o equilíbrio no PostgreSQL antes de confirmar a transação. | Bloqueia inconsistências mesmo se a validação inicial falhar. Exige manter a verificação adicional e medir o custo em lotes. |

## Decisão aprovada · 30/12/2026

**Opção B.** Financial calcula valores e valida a coerência econômica. O PostgreSQL verifica apenas a integridade do conjunto persistido. Uma diferença em qualquer moeda impede a confirmação de toda a transação, inclusive dos [saldos atuais](../adr/ADR-017.md) e das demais partidas vinculadas ao fato. Não compensar lançamentos distintos nem gerar ajustes automáticos.

### Recorte físico aprovado

No schema financial, cada tabela possui id UUID como chave primária e workspace_id UUID obrigatório. Aplicar a [MD-01](01-chaves.md) a todas as referências internas. Os campos abaixo são obrigatórios salvo indicação contrária.

| Tabela | Colunas adicionais | Integridade e consultas |
|---|---|---|
| write_outcomes | [PB-01](../contracts/01-gravacoes.md) · Resultado da intenção por usuário, workspace, operação e chave. | Garantir unicidade dessa combinação. Vincular o sucesso à operação no mesmo workspace e na mesma transação. Preservar operation_version BIGINT positivo no sucesso e nulo na rejeição conforme a [PB-06](../contracts/06-operacoes.md). |
| operations | kind TEXT, created_at TIMESTAMPTZ, version BIGINT | Unicidade de (workspace_id, id). Versão positiva. A [PB-02](../contracts/02-conflitos.md) exige conferir a versão na transação de edição e avançá-la apenas ao confirmar a alteração. A [idempotência](../adr/ADR-044.md) distingue uma nova intenção de uma repetição. |
| journal_entries | operation_id UUID, effective_date DATE, recorded_at TIMESTAMPTZ, reversal_of_id UUID opcional | Referenciar a operação e o lançamento original de eventual [reversão](../adr/ADR-024.md). Unicidade de (workspace_id, id). Indexar por workspace e operação para reconstruir o histórico. |
| postings | entry_id UUID, ledger_account_id UUID, currency_code TEXT, side TEXT, amount NUMERIC | Referenciar o lançamento e a conta contábil na moeda correspondente. Aceitar débito ou crédito e valor finito positivo conforme a [MD-06](06-precisao.md). Indexar (workspace_id, entry_id, currency_code) para conferir as partidas. |

Na [UX-33](../ux/33-devolucoes.md), financial.transfer_returns contém id e workspace_id UUID, transfer_id e entry_id UUID e transfer_version BIGINT positiva, todos obrigatórios. Usar referências compostas por espaço a transfers e journal_entries. Garantir unicidade por espaço e lançamento e por espaço, transferência e versão resultante. Indexar a consulta pela transferência. Derivar data e montante do lançamento e das partidas. Preservar os vínculos em correções, sem exclusão em cascata. Usar as alocações de [conciliação](../contracts/08-conciliacao.md) para vincular o extrato, inclusive quando chegar depois.

As contas contábeis incluem contrapartidas técnicas. Conforme a [MD-05](05-contas.md), (workspace_id, ledger_account_id, currency_code) referencia financial.ledger_accounts (workspace_id, id, currency_code). A [MD-07](07-criptoativos.md) detalha as partidas auxiliares de criptoativos vinculadas à operação. Preservar [precisão decimal](../adr/ADR-037.md), datas de efeito e valores liquidados. Previsões e simulações não criam partidas efetivas.

### Como verificar na implementação

- Usar uma restrição diferida por meio de gatilho no PostgreSQL. Cobrir a criação do cabeçalho mesmo sem partidas e qualquer alteração das partidas. Verificar o conjunto final de cada lançamento afetado antes da confirmação. Impedir escrita posterior em partidas contabilizadas e preservar o original nas correções.
- Conferir o conjunto completo dentro do workspace, evitando validação sobre um subconjunto filtrado pela visibilidade do usuário. Preservar RLS e autorização de cada recurso nos contratos públicos conforme [REV-03 e REV-04](../architecture/REVIEW.md). Não expor detalhes privados em erros.
- Transferir R$ 500 com tarifa de R$ 5. Débitos de R$ 500 e R$ 5 fecham com crédito de R$ 505. Se faltar a partida de R$ 5, rejeitar a transação inteira.
- Rejeitar um lançamento vazio e outro com débito de 100 BRL e crédito de 100 USD. Rejeitar também dois lançamentos com diferenças opostas, mesmo quando a operação total parecer equilibrada.
- Reverter o lançamento de R$ 505 com débito de R$ 505 e créditos de R$ 500 e R$ 5, preservando o original. Uma reversão incompleta também deve falhar.
- Medir o custo em importações e gravações concorrentes conforme [L13](../architecture/GAPS.md). Um lançamento equilibrado ainda pode estar duplicado ou classificado incorretamente. Essas verificações continuam no motor.
