# PB-28 — Crédito identificado antes da saída

**Opção B aprovada** · v1.2 · 31/12/2026 · [Etapa 8](INDEX.md)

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

### Retorno de transferência em trânsito · [UX-33](../ux/33-devolucoes.md) aprovada em 31/12/2026

O débito já está confirmado. Manter esta ação separada de ConfirmOwnTransferFromCredit. Exigir sessão e acesso às duas contas e à transferência no mesmo espaço. As chamadas de Financial registram fatos verificados pelo usuário e não executam ordens bancárias.

| Método ou mensagem | Campos numerados | Regra |
|---|---|---|
| PreviewTransferReturn | 1 · workspace_id e 2 · transfer_id strings UUID, 3 · amount Money, 4 · effective_date CivilDate, 5 · evidence_id string UUID e 6 · evidence_version int64 positiva opcionais em conjunto | Validar sem reservar valores nem alterar saldos. Derivar contas da transferência. Se houver extrato, conferir crédito, origem, moeda, data e valor ainda alocável. |
| TransferReturnPreview | 1 · version int64 positiva, 2 · source_id e 3 · target_id strings UUID, 4 · principal, 5 · received, 6 · returned, 7 · in_transit, 8 · credit e 9 · remaining Money, 10 · effective_date CivilDate | Exibir os valores anteriores, o crédito proposto e o residual resultante. Separar encargos do principal. |
| ConfirmTransferReturn | 1 · context [WriteContext](06-operacoes.md), 2 · transfer_id string UUID, 3 · expected_version int64 positiva, 4 · amount Money, 5 · effective_date CivilDate, 6 · credit_confirmed bool verdadeiro, 7 · evidence_id string UUID e 8 · evidence_version int64 positiva opcionais em conjunto | Confirmar explicitamente os dados revisados. Revalidar a prévia no servidor. Retornar 1 · return_id e 2 · transfer_id strings UUID, 3 · version int64 positiva e 4 · remaining Money do instante confirmado. |

- Exigir valor decimal positivo, na moeda da origem e do saldo em trânsito, sem nova conversão. Não admitir data anterior ao débito ou futura. Respeitar o [fechamento](../adr/ADR-042.md). Validar o residual na data e nos efeitos posteriores, impedindo trânsito negativo. Encaminhar conversões, diferenças e possíveis duplicatas para revisão. Uma rejeição ou sugestão da IA não confirma o crédito.
- Serializar devoluções, recebimentos e ajustes da mesma transferência. Revalidar versão, permissões, evidência e residual na gravação. Em conflito, interromper e renovar a revisão. Não reduzir o pedido automaticamente. Exigir nova confirmação quando mudar o impacto.
- Aumentar o saldo da origem e reduzir o trânsito pelo mesmo valor. Debitar o ativo da origem e creditar o ativo em trânsito. Preservar o custo proporcional da [RN-01.02](../business-rules/01-nucleo-financeiro.md). Não reverter tarifas sem evidência. Não alterar liquidações anteriores.
- Confirmar lançamento, partidas, saldo, vínculo da [MD-04](../data-model/04-lancamentos.md), versão, intenção, evento e eventual alocação de evidência na mesma transação. Reutilizar a [PB-01](01-gravacoes.md) para devolver o recibo original autorizado antes de verificar a versão já avançada pela própria intenção. Rejeitar a mesma chave com dados diferentes.
- Se o crédito já foi registrado, usar a [PB-08](08-conciliacao.md) para vincular a evidência sem nova baixa. Exigir revisão de ambiguidades e alocações parciais. Respeitar o [ADR-024](../adr/ADR-024.md) em correções.

### Persistência e verificações previstas

Derivar a pendência da evidência e do residual do [ADR-025](../adr/ADR-025.md). Conservar a linha original. Em financial.transfers, usar id UUID primário, workspace_id, source_id e target_id UUID obrigatórios, versão BIGINT positiva e referências compostas por espaço. Indexar por espaço e conta em cada ponta. Vincular os lançamentos à mesma operação. Não duplicar o valor em uma tabela de pendências.

Com crédito de R$ 500 no dia 12, conferir que a pendência mantém os saldos registrados. Confirmar manualmente a saída do dia 10. Conferir R$ 500 em trânsito nos dias 10 e 11 e uma única entrada no dia 12. Importar depois o extrato de origem e vincular o débito existente sem lançar outra saída. Se o dia 10 estiver [fechado](../adr/ADR-042.md), bloquear a operação inteira e manter a pendência.

Verificar repetição da mesma intenção, conciliação concorrente e perda de acesso à origem. Conferir que o principal não gera receita, que o destino recebe um único crédito e que nenhuma saída é presumida.

Na UX-33, após saída de R$ 500 e recebimento de R$ 300, devolver R$ 150 e obter R$ 50 em trânsito. Repetir a intenção e importar o extrato sem novo crédito. Recusar R$ 60 e aceitar R$ 50 para encerrar. Disputar os últimos R$ 50 entre devolução e recebimento, confirmando só um efeito. Testar perda de acesso, rejeição sem crédito, período fechado e custo proporcional em moeda estrangeira.
