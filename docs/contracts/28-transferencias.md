# PB-28 — Crédito identificado antes da saída

**Opção B aprovada** · v1.1 · 30/12/2026 · [Etapa 8](INDEX.md)

## Base aprovada

O [ADR-039](../adr/ADR-039.md) separa a chegada dos extratos da confirmação dos efeitos financeiros. A [ARQ-05](../architecture/ARQ-05-financial.md) impede presumir a ponta ausente. A dúvida se restringe a um crédito importado em moeda nacional, identificado como possível transferência própria, sem lançamento correspondente e sem confirmação da saída. Se o usuário já confirmou ambas as pontas, basta [conciliar](08-conciliacao.md) o extrato disponível.

| Opção | Tratamento | Consequência |
|---|---|---|
| A · Registrar o crédito isolado | Com confirmação explícita, lançar o crédito contra uma conta transitória até identificar a saída. | Atualiza o saldo do destino mais cedo. Exige controlar a contrapartida pendente para evitar duplicidade na consolidação. |
| B · Manter a evidência pendente | Exibir o crédito e a divergência na conciliação. Aguardar confirmação da saída para contabilizar a transferência. | Evita criar uma contrapartida provisória. Até a confirmação, o saldo registrado no aplicativo pode divergir do extrato. |

## Decisão aprovada · 30/12/2026

**Opção B.** Se o extrato de destino mostrar R$ 500, manter a linha visível como pendente, sem somá-la à receita ou ao saldo registrado. Permitir ao usuário confirmar a saída manualmente se já tiver os dados da operação. A chegada do extrato de origem não é obrigatória. Se a hipótese de transferência for descartada, devolver a linha à conciliação comum.

### Contrato aprovado

Chamadas unárias de Financial para o desktop autenticado. Usar os [tipos comuns](04-compatibilidade.md). Campos obrigatórios salvo indicação contrária.

- GetPendingTransferCredit recebe 1 · workspace_id e 2 · evidence_id strings UUID. Verificar acesso à conta de destino e à evidência. Retornar 1 · evidence_version int64 positiva, 2 · remaining_amount Money, 3 · effective_date CivilDate e 4 · status enum. Não expor possíveis contas de origem sem autorização.
- ConfirmOwnTransferFromCredit recebe 1 · context [WriteContext](06-operacoes.md), 2 · evidence_id string UUID, 3 · evidence_version int64 positiva, 4 · source_id string UUID, 5 · debit_date CivilDate e 6 · principal Money. Restringir este método à correspondência integral em BRL, sem encargos, com origem e destino distintos e débito na mesma data ou antes do crédito. Derivar destino e data de crédito da evidência. Exigir confirmação explícita e revalidar ambas as contas, períodos e residual. Se já houver lançamento correspondente, encaminhar à conciliação sem nova gravação. Diferenças, devoluções e pagamentos parciais exigem revisão própria.
- Aplicar a [PB-06](06-operacoes.md) para datas iguais. Para datas distintas, registrar saída e recebimento nas datas comprovadas, mantendo o trânsito fora do disponível no intervalo. Confirmar os efeitos e a alocação da evidência atomicamente. Retornar 1 · transfer_id string UUID e 2 · version int64 positiva. Se a evidência mudar, interromper a gravação e renovar a revisão. Após desconexão, recuperar o recibo pela [PB-01](01-gravacoes.md).

### Persistência e verificações previstas

Derivar a pendência da evidência e do residual do [ADR-025](../adr/ADR-025.md). Conservar a linha original. Em financial.transfers, usar id UUID primário, workspace_id, source_id e target_id UUID obrigatórios, versão BIGINT positiva e referências compostas por espaço. Indexar por espaço e conta em cada ponta. Vincular os lançamentos à mesma operação. Não duplicar o valor em uma tabela de pendências.

Com crédito de R$ 500 no dia 12, conferir que a pendência mantém os saldos registrados. Confirmar manualmente a saída do dia 10. Conferir R$ 500 em trânsito nos dias 10 e 11 e uma única entrada no dia 12. Importar depois o extrato de origem e vincular o débito existente sem lançar outra saída. Se o dia 10 estiver [fechado](../adr/ADR-042.md), bloquear a operação inteira e manter a pendência.

Verificar repetição da mesma intenção, conciliação concorrente e perda de acesso à origem. Conferir que o principal não gera receita, que o destino recebe um único crédito e que nenhuma saída é presumida.
