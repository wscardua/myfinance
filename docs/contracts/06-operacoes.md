# PB-06 — Operações financeiras de escrita

**Pendente de aprovação** · v1.0 · 30/12/2026 · [Etapa 8](INDEX.md)

## Base aprovada

A [ARQ-03](../architecture/ARQ-03-grpc.md) prevê chamadas unárias para operações financeiras. A [ARQ-05](../architecture/ARQ-05-financial.md) mantém o cálculo das [partidas dobradas](../adr/ADR-013.md) no motor Financial. O cliente informa o fato e o servidor valida as regras. A escolha trata da organização dos pedidos públicos.

| Opção | Contrato | Consequência |
|---|---|---|
| A · Método único | ExecuteOperation recebe uma entre várias mensagens tipadas em um campo oneof. | Simplifica o ponto de entrada. Cada nova ação altera o contrato central e exige distinguir a variante nas políticas de acesso. |
| B · Método por ação | Separar receitas, despesas, transferências e correções, com mensagens comuns para identificação e resultado. | Permite evoluir cada ação e testar suas permissões separadamente. Exige manter as regras comuns consistentes entre métodos. |

## Recomendação para validação

**Opção B.** Expor métodos próprios nos serviços existentes de Financial. Compartilhar o tratamento de permissões, idempotência, erros e concorrência. Cada ação pode gerar vários efeitos na mesma transação, inclusive as duas pontas e a tarifa de uma transferência.

### Primeiro recorte proposto

O recorte cobre [receitas e despesas](../features/FEATURE-03.md) manuais simples realizadas e [transferências próprias](../features/FEATURE-04.md) imediatas na mesma moeda. Preservar as regras de trânsito, câmbio, cartões, rateios e compromissos nos respectivos contratos especializados. Os números de campo são locais a cada mensagem. Campos obrigatórios salvo indicação contrária.

| Mensagem ou método | Campos e tipos | Regra |
|---|---|---|
| WriteContext | 1 · workspace_id e 2 · idempotency_key, strings | UUID de origem e chave da intenção. Derivar o usuário da sessão. Validar todos os recursos no mesmo espaço. |
| RecordIncome e RecordExpense | Cada pedido contém 1 · context WriteContext, 2 · account_id string UUID, 3 · amount Money, 4 · effective_date CivilDate, 5 · category_id string UUID opcional, 6 · description string opcional | Montante positivo. O método determina o sentido. Validar a moeda e a categoria aplicável conforme as regras do domínio. |
| RecordImmediateTransfer | 1 · context WriteContext, 2 · source_id e 3 · target_id strings UUID, 4 · principal Money, 5 · effective_date CivilDate, 6 · additional_fee Money opcional | Contas distintas e autorizadas. Principal positivo. Tarifa adicional positiva, se presente, debitada na origem na mesma moeda. Ambas as pontas confirmadas na mesma data conforme o [ADR-039](../adr/ADR-039.md). |
| OperationReceipt | 1 · operation_id string UUID, 2 · version int64 positivo | Retornar após confirmação da transação. O identificador representa a [operação de negócio](../adr/ADR-015.md). Consultar os detalhes separadamente com autorização atual. |

- Aplicar os [tipos exatos da PB-04](04-compatibilidade.md). Recusar valor inválido com INVALID_ARGUMENT. Impedir a escrita sem acesso a qualquer conta envolvida. Não aceitar partidas, saldos calculados pelo cliente ou uma previsão como comprovação de liquidação.
- Gravar a operação, os lançamentos, as partidas, os [saldos](../data-model/05-contas.md), a intenção e o evento na mesma transação. Usar a chave da [PB-01](01-gravacoes.md) com o método como identificador estável da ação. Mesma intenção e conteúdo devolvem o recibo original após revalidação. Rejeitar divergência de conteúdo sob a mesma chave.
- Para correções, exigir a [versão esperada](02-conflitos.md) e vincular a [reversão e eventual substituição](../adr/ADR-024.md) ao original. Alterações propostas pela IA seguem a [prévia versionada e confirmação explícita](../adr/ADR-046.md). Não expor os métodos de escrita diretamente ao modelo.

### Correspondência física e verificações previstas

Reutilizar a [MD-04](../data-model/04-lancamentos.md). Mapear o método ao tipo de operação, a data a journal_entries.effective_date e o recibo a operations.id e version. A versão do recibo original deve permanecer recuperável após correções. Propor em financial.write_outcomes o campo operation_version BIGINT positivo obrigatório no sucesso e nulo na rejeição, gravado junto ao identificador da operação. Preservar o valor histórico no registro de resultado.

Exemplo de transferência de R$ 500 com tarifa adicional de R$ 5. Conferir saída de R$ 505 na origem, entrada de R$ 500 no destino e despesa de R$ 5. Após perda da resposta, consultar a intenção sem novo débito. Revogar o acesso ao destino antes de outra transferência e verificar que nenhum efeito foi confirmado na origem.
