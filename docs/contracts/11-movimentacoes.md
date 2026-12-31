# PB-11 — Movimentações de criptoativos em etapas

**Opção B aprovada** · v1.3 · 31/12/2026 · [Etapa 8](INDEX.md)

## Base aprovada

A [FEATURE 32](../features/FEATURE-32.md) registra operações realizadas fora da plataforma, sem custódia. Os [ADRs 052](../adr/ADR-052.md) e [053](../adr/ADR-053.md) vinculam as partes da negociação ou transferência a uma operação única. A questão é como comunicar uma confirmação posterior, como o recebimento parcial de uma transferência já debitada.

| Opção | Pedido de atualização | Consequência |
|---|---|---|
| A · Reenviar a operação completa | O cliente envia a composição atual e a versão esperada. Financial identifica as novidades e preserva os fatos anteriores. | Simplifica o formato do formulário. Exige comparar todo o histórico e distinguir dados omitidos de alterações. |
| B · Registrar somente o novo fato | O cliente identifica a operação, a versão esperada e o novo crédito, taxa, liquidação ou restituição. | Reduz o risco de repetir efeitos anteriores. Exige identificar cada confirmação e controlar o saldo pendente no servidor. |

## Decisão aprovada · 30/12/2026

**Opção B.** Aceitar uma única chamada quando todos os efeitos forem conhecidos juntos. Quando houver novas confirmações, acrescentar apenas os fatos comprovados à mesma operação. Registrar correções pela [reversão vinculada](../adr/ADR-024.md). Nenhum método envia ordens, movimenta ativos externos ou recebe chaves privadas.

### Contratos aprovados

Usar chamadas unárias de Financial com [WriteContext e OperationReceipt](06-operacoes.md). Os números são locais a cada mensagem. Campos obrigatórios salvo indicação contrária.

| Mensagem | Campos numerados | Regra |
|---|---|---|
| CryptoLeg | 1 · wallet_id string UUID, 2 · quantity AssetQuantity, 3 · effective_date CivilDate, 4 · occurred_at Timestamp opcional, 5 · source_ref string opcional | Quantidade positiva na escala do ativo. O método e a posição do campo definem o sentido. |
| CashLeg | 1 · account_id string UUID, 2 · gross Money, 3 · settled Money, 4 · effective_date CivilDate, 5 · movement_id string UUID opcional | Conservar o bruto e o valor efetivamente liquidado. Vincular movimento já registrado sem repetir o caixa. |
| CryptoFee | 1 · kind enum, 2 · treatment enum, 3 · asset_charge CryptoLeg ou 4 · cash_charge CashLeg | Exigir uma única cobrança por taxa. Distinguir corretora, rede e outras cobranças comprovadas. Identificar inclusão no débito, retenção no crédito ou cobrança adicional. |
| FactContext | 1 · context WriteContext, 2 · operation_id string UUID, 3 · expected_version int64 positivo | Cada novo fato recebe chave de intenção própria. Repetições usam a chave original. |

| RPC | Pedido | Efeito |
|---|---|---|
| RecordCryptoPurchase e RecordCryptoSale | 1 · context WriteContext, 2 · asset CryptoLeg opcional, 3 · cash CashLeg opcional, 4 · fees repeated CryptoFee, 5 · unit_price string decimal e 6 · price_currency string opcionais em conjunto | Exigir ao menos uma ponta comprovada. Preservar preços conhecidos sem inferir a liquidação da outra ponta. |
| RecordCryptoSwap | 1 · context WriteContext, 2 · delivered CryptoLeg, 3 · received CryptoLeg opcional, 4 · fees repeated CryptoFee | Vincular os ativos trocados sem criar passagem fictícia pelo caixa. |
| RecordCryptoTransfer | 1 · context WriteContext, 2 · debit CryptoLeg, 3 · destination_id string UUID, 4 · credit CryptoLeg opcional, 5 · fees repeated CryptoFee, 6 · network e 7 · tx_id strings opcionais, 8 · preview_id string UUID obrigatório no registro guiado | Identificar o mesmo ativo nas duas pontas. Registrar diretamente quando ambas forem confirmadas juntas na mesma data. Nos demais casos, acompanhar o trânsito. |
| RecordCryptoSettlement | 1 · fact FactContext, 2 · asset CryptoLeg ou 3 · cash CashLeg, 4 · fees repeated CryptoFee | Registrar uma ponta pendente da negociação conforme o tipo original. Vincular o movimento já importado sem repetir seu efeito de caixa. |
| RecordTransferCredit e RecordTransferRefund | 1 · fact FactContext, 2 · leg CryptoLeg | Abater do principal em trânsito somente o crédito no destino ou a restituição comprovada na origem. |
| RecordCryptoFee | 1 · fact FactContext, 2 · fee CryptoFee | Incorporar cobrança tardia comprovada. Taxa já incluída não gera novo débito. |

- Conferir workspace, carteiras, contas e ativo de cada parte, inclusive da taxa. Se a rede alterar a identidade do ativo, interromper a classificação como transferência simples. Uma divergência sem explicação permanece em conciliação. Uma rejeição sem restituição comprovada não recompõe a posição de origem.
- Aplicar a [PB-01](01-gravacoes.md) antes da [verificação de versão](02-conflitos.md) para repetições autorizadas. Revalidar o residual e rejeitar excesso ou efeito já identificado. Uma nova evidência do mesmo fato segue a [PB-08](08-conciliacao.md). O TxID opcional não identifica sozinho cada crédito parcial.
- Manter os cálculos no motor financeiro. Aplicar [confirmação explícita de propostas da IA](../adr/ADR-046.md). A [avaliação patrimonial](10-carteira.md) não substitui dados da negociação.

### Registro guiado · [UX-15](../ux/15-transferencia-cripto.md) · 31/12/2026

| Mensagem ou RPC | Campos numerados | Regra |
|---|---|---|
| PreviewCryptoTransfer | 1 · workspace_id string UUID, 2 a 7 · mesmos campos de RecordCryptoTransfer | Sem chave de escrita. Exigir o débito comprovado. Omitir credit quando só a saída estiver confirmada. Aceitar crédito parcial comprovado. |
| CryptoTransferPreview | 1 · preview_id string UUID, 2 · expires_at Timestamp, 3 · source_debit AssetQuantity, 4 · principal AssetQuantity, 5 · credited AssetQuantity opcional, 6 · in_transit AssetQuantity, 7 · fees repeated CryptoFee, 8 · warnings repeated string | Financial separa o principal das taxas na escala de cada ativo e discrimina a carteira ou conta pagadora. Distinguir crédito ausente de trânsito zerado. |

- Usar as regras do [ADR-053](../adr/ADR-053.md). Descontar uma taxa incluída no débito do mesmo ativo apenas uma vez para obter o principal. Não subtrair do principal uma cobrança adicional em outra unidade. Não inferir taxa de uma diferença sem evidência. Não registrar crédito esperado.
- Vincular a prévia ao usuário, espaço, conteúdo revisado, efeitos e versões das fontes. Qualquer edição exige nova prévia. Em RecordCryptoTransfer, recuperar primeiro a intenção já confirmada após validar acesso. Para nova intenção, exigir confirmação explícita, revalidar fontes, dados, acesso e validade e impedir reaplicação. Se houver mudança, solicitar nova revisão antes de gravar. O crédito posterior usa RecordTransferCredit na operação original.

### Correspondência física aprovada

Em financial.crypto_transfer_previews, guardar id, workspace_id e author_id UUID, expires_at TIMESTAMPTZ indexado, composição revisada e versões das fontes. Vincular a confirmação à operação por espaço e registrar o consumo da prévia na mesma transação. Preservar o recibo após o descarte da prévia.

Reutilizar financial.operations, write_outcomes e as [partidas auxiliares da MD-07](../data-model/07-criptoativos.md). Em financial.crypto_facts, usar id UUID primário, workspace_id e operation_id UUID obrigatórios, versão BIGINT positiva, tipo TEXT e instante de registro TIMESTAMPTZ obrigatórios. Garantir unicidade por workspace, operação e versão confirmada. Associar os lançamentos e evidências do fato no mesmo workspace. Atualizar partidas, posições, versão e recibo na mesma transação. Preservar a data efetiva de cada efeito e o histórico de correções.

Se a compra anteceder a abertura registrada, aplicar a [PB-38](38-abertura-cripto.md) antes de gravar. Impedir que a chamada comum ignore a verificação de sobreposição. Revalidar também a data da entrada do ativo quando essa ponta for confirmada posteriormente.

### Verificações previstas

Debitar 0,0200 BTC com taxa incluída de 0,0001 BTC. Após crédito parcial de 0,0100 BTC, restam 0,0099 BTC em trânsito. Repetir a confirmação e conferir que o residual não muda. Registrar o crédito restante e verificar que o trânsito zera. Se a taxa for adicional em outro ativo, conferir a redução apenas na posição pagadora dessa taxa e preservar o principal transferido.

Em outro cenário, após o crédito parcial de 0,0100 BTC, registrar devolução comprovada de 0,0040 BTC à origem. Manter 0,0059 BTC em trânsito. Repetir a devolução sem alterar o residual e recusar um novo crédito acima dele.

Na UX-15, conferir a prévia de 0,0199 BTC em trânsito antes do primeiro crédito, sem gravar partidas. Alterar a taxa e rejeitar a prévia anterior. Testar revogação de acesso, repetição após expiração e rejeição sem restituição comprovada.
