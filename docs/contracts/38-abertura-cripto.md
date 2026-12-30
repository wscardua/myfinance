# PB-38 — Histórico anterior ao saldo inicial de criptoativos

**Opção B aprovada** · v1.1 · 30/12/2026 · [Etapa 8](INDEX.md)

## Base aprovada

A [FEATURE 32](../features/FEATURE-32.md) permite informar o saldo inicial por ativo sem gerar receita, inclusive com custo desconhecido. A [MD-07](../data-model/07-criptoativos.md) exige posições reconstruíveis pelas partidas. Uma compra anterior à abertura pode já estar incluída na quantidade inicial.

| Opção | Tratamento da sobreposição | Consequência |
|---|---|---|
| A · Ajuste manual | Solicitar ao usuário que informe a quantidade de abertura corrigida junto com a compra anterior. | Permite reconstruir o histórico manualmente. O usuário precisa calcular o ajuste. |
| B · Ajuste assistido | Perguntar se a compra já integra a posição inicial e, se confirmado, calcular a abertura residual e mostrar o resultado antes de gravar. | Reduz o risco de contagem dupla. Exige tratar incertezas, taxas e operações já vinculadas. |

## Decisão aprovada · 30/12/2026

**Opção B.** Uma carteira começou com 0,50 BTC. O usuário registra uma compra anterior de 0,20 BTC líquidos já incluída na abertura. Mostrar a compra de 0,20 BTC e a abertura residual de 0,30 BTC. Sem outros movimentos, a posição continua em 0,50 BTC. Se a compra foi omitida da abertura, mostrar o aumento para 0,70 BTC. Se houver dúvida, manter a operação sem gravação até esclarecer.

### Contrato aprovado

Chamadas unárias de Financial para o desktop autenticado. Usar os [tipos comuns](04-compatibilidade.md). Campos obrigatórios salvo indicação contrária. Este recorte cobre uma compra anterior ao corte, na mesma carteira e no mesmo ativo confirmado.

- RecordCryptoOpening recebe 1 · context WriteContext, 2 · wallet_id string UUID, 3 · quantity AssetQuantity positiva, 4 · opening_date CivilDate e 5 · acquisition_cost Money opcional. Registrar a posição no início da data. Custo ausente permanece desconhecido. Impedir segunda abertura vigente para a mesma carteira e ativo. Retornar 1 · opening_id string UUID e 2 · version int64 positiva.
- PreviewPriorPurchase recebe 1 · workspace_id e 2 · opening_id strings UUID, 3 · opening_version int64 positiva, 4 · purchase com os campos de negócio da [PB-11](11-movimentacoes.md) e 5 · inclusion enum com escolha explícita entre incluída e omitida. Validar identidade, datas, vínculos e duplicidade. Calcular a quantidade líquida na escala do ativo. Não descontar duas vezes taxas já retidas. Exigir revisão se houver saldo residual negativo, custo incompatível ou sobreposição incerta em outro ativo ou conta.
- Retornar 1 · preview_id string UUID, 2 · expires_at Timestamp, 3 · residual_opening e 4 · resulting_position AssetQuantity e 5 · impacts lista de efeitos monetários e taxas por conta, ativo e moeda. Mostrar o histórico afetado. Não inferir custos, pagamentos ou débitos pela cotação atual. Reutilizar vínculos bancários comprovados.
- ConfirmPriorPurchase recebe 1 · context WriteContext e 2 · preview_id string UUID. Revalidar usuário, espaço, recursos, versões, períodos e efeitos. Mudanças exigem nova revisão. Gravar compra, eventual [reversão vinculada](../adr/ADR-024.md) da abertura, abertura residual positiva e posições em uma transação. Se o residual for zero, preservar a referência histórica sem partida de valor zero. Retornar 1 · operation_id string UUID e 2 · version int64 positiva. Recuperar o recibo pela [PB-01](01-gravacoes.md).

### Persistência e verificações previstas

Em financial.crypto_openings, registrar id UUID primário, referências no mesmo workspace à carteira, ativo e operação, data DATE e versão BIGINT positiva. Exigir unicidade parcial por espaço, carteira e ativo para a abertura vigente. As quantidades permanecem nas partidas auxiliares do [ADR-055](../adr/ADR-055.md). Em financial.crypto_opening_previews, vincular o usuário, espaço, escolha e versões à prévia temporária com expires_at TIMESTAMPTZ indexado para descarte.

Com 0,201 BTC brutos e 0,001 BTC retido na própria compra, usar 0,20 BTC líquidos uma única vez. Se a compra já integrava a abertura de 0,50 BTC, conferir a abertura residual de 0,30 BTC e a posição final de 0,50 BTC. Preservar custo desconhecido sem atribuir valor zero.

Conferir os dois resultados do exemplo, uma compra que esgote a abertura, outra com taxa retida e uma duplicata. Simular perda de acesso e período fechado. Comparar a posição reconstruída com a atual e conferir que repetir a confirmação não cria outra compra.
