# PB-30 — Projeção de parcelamentos importados em andamento

**Opção B aprovada** · v1.2 · 31/12/2026 · [Etapa 8](INDEX.md)

## Base aprovada

O [ADR-027](../adr/ADR-027.md) permite estimar parcelas futuras de um plano em andamento. Uma linha 07/12 comprova a cobrança observada. As seis anteriores permanecem sem comprovação de pagamento. A [MD-10](../data-model/10-faturas.md) preserva a identidade de cada parcela. Falta definir quando uma estimativa sem total contratado entra no fluxo de caixa.

| Opção | Fluxo de caixa | Consequência |
|---|---|---|
| A · Aguardar o cronograma | Mostrar a cobrança conhecida e aguardar os valores futuros informados pelo usuário ou emissor. | Evita extrapolar uma cobrança atípica. O fluxo pode omitir compromissos futuros. |
| B · Oferecer uma estimativa | Mostrar uma prévia das parcelas restantes com base no valor observado. Incluir a estimativa somente após confirmação do usuário. | Dá visibilidade aos próximos meses. Exige identificar a incerteza e substituir cada estimativa quando houver valor confirmado. |

## Decisão aprovada · 30/12/2026

**Opção B.** Ao importar a parcela 07/12 de R$ 100 sem o total da compra, oferecer cinco previsões de R$ 100 para os próximos ciclos. Permitir revisar ou recusar a projeção sem impedir a importação da cobrança. Exibir os R$ 500 como estimativa futura, separada de valores realizados e do total contratado ainda desconhecido.

### Contrato aprovado

Chamadas unárias de Financial para o desktop autenticado. Aplicar os [tipos comuns](04-compatibilidade.md). Campos obrigatórios salvo indicação contrária.

- PreviewRemainingInstallments recebe 1 · workspace_id e 2 · evidence_id strings UUID e 3 · evidence_version int64 positiva. Revalidar a conta de crédito, a evidência e os vínculos existentes. Exigir posição e quantidade conhecidas, valor positivo na moeda de faturamento e ciclos identificáveis. Se houver divergência, encargos inseparáveis ou dúvida sobre o plano, solicitar revisão antes de extrapolar.
- Retornar 1 · preview_id string UUID, 2 · expires_at Timestamp e 3 · estimates lista de itens com 1 · position int32 positiva, 2 · cycle_date CivilDate e 3 · amount Money. Incluir somente posições futuras sem cobrança ou previsão já vinculada. Se houver cronograma validado, priorizá-lo. O motor financeiro preserva moeda e precisão.
- ConfirmRemainingInstallments recebe 1 · context [WriteContext](06-operacoes.md) e 2 · preview_id string UUID. Vincular a prévia ao usuário, espaço, conta, evidência, versões e posições exibidas. Revalidar acesso e conteúdo na gravação. Se uma fatura chegar ou a prévia vencer, interromper com FAILED_PRECONDITION e renovar a revisão. Retornar 1 · plan_id string UUID e 2 · version int64 positiva. Recuperar o recibo conforme a [PB-01](01-gravacoes.md).
- Planning considera cada posição uma única vez na [projeção](13-projecoes.md). Quando a cobrança for confirmada e vinculada, substituir a estimativa da posição, preservando o histórico. Divergências exigem revisão. Uma previsão não gera partidas, pagamentos ou uma compra adicional.

### Compra completa e revisão do ciclo · [UX-34](../ux/34-primeira-fatura.md) aprovada em 31/12/2026

Manter PreviewRemainingInstallments para importações incompletas. Para compra com total e quantidade conhecidos, Financial oferece as chamadas abaixo. A prévia não grava compra nem movimenta saldo.

| Método ou mensagem | Campos numerados | Regra |
|---|---|---|
| PreviewInstallmentPurchase | 1 · workspace_id e 2 · card_id strings UUID, 3 · purchase_date CivilDate, 4 · total Money positivo, 5 · count int32 maior que um, 6 · processed_on CivilDate opcional, 7 · first_cycle CivilDate opcional, 8 · issuer_schedule lista opcional de PurchaseInstallment | Validar acesso ao cartão e à conta de crédito. Representar o ciclo pela data de referência do calendário da conta. Não confundir fechamento e vencimento. |
| PurchaseInstallment | 1 · position int32 positiva, 2 · cycle_date CivilDate, 3 · amount Money, 4 · due_on CivilDate opcional | Preservar o cronograma comprovado. Validar posições únicas de 1 até a quantidade, moeda e soma. Divergências exigem revisão. |
| PreviewInstallmentCycleChange | 1 · workspace_id e 2 · plan_id strings UUID, 3 · expected_version int64 positiva, 4 · first_cycle CivilDate | Recarregar compra e condições originais. Permitir ajustar somente previsões. Encaminhar divergência de cobrança efetiva à [UX-09](../ux/09-fatura.md). |
| PurchaseSchedulePreview | 1 · preview_id string UUID, 2 · expires_at Timestamp, 3 · installments lista de PurchaseInstallment, 4 · basis enum, 5 · alternative_cycle CivilDate opcional | Indicar origem pelo emissor, calendário ou escolha manual. Mostrar primeira e última faturas, valores e impacto por vencimento conforme a [PB-13](13-projecoes.md). |
| ConfirmInstallmentPurchase e ConfirmInstallmentCycleChange | 1 · context [WriteContext](06-operacoes.md), 2 · preview_id string UUID | Vincular prévia ao método, usuário, espaço, cartão, calendário, plano e versões afetadas. Retornar 1 · plan_id string UUID e 2 · version int64 positiva. |

- Priorizar condições validadas do emissor. Caso contrário, usar processamento ou, na ausência dele, a data da compra e o calendário. Se o fechamento for ambíguo, indicar a previsão e o ciclo alternativo. Sem calendário suficiente nem escolha, solicitar o ciclo antes de confirmar. Não inventar vencimentos.
- Com parcelas iguais e sem valores individuais, repartir unidades mínimas pelas primeiras posições conforme o [ADR-037](../adr/ADR-037.md). Recalcular a prévia ao mudar o primeiro ciclo. Preservar preço, data original e valores individuais. Separar encargos comprovados. Uma previsão não comprova cobrança ou pagamento.
- Revalidar autorização e versões na confirmação. Se chegar fatura nova ou expirar a prévia, exigir nova revisão. Verificar períodos fechados. Persistir operação, plano e parcelas na criação. Em ajuste, reutilizar o plano e as posições existentes. Atualizar o cronograma e todas as composições afetadas na mesma transação da intenção e do evento. Não mover parcelas liquidadas nem criar despesa adicional. Recuperar o recibo autorizado pela [PB-01](01-gravacoes.md) sem repetir efeitos.
- Verificar a distribuição de R$ 1.000 em três cobranças de R$ 333,34, R$ 333,33 e R$ 333,33. Trocar maio por junho antes de salvar, conferir o fim em agosto e simular revisão concorrente do emissor. Verificar a recusa de mover parcela paga.

### Persistência e verificações previstas

Em financial.installment_plans, permitir total contratado ausente para planos incompletos. Em financial.installments, vincular origem e estado da estimativa à posição única por plano. Preservar a versão da evidência. Em financial.installment_projection_previews, usar id UUID primário, workspace_id, user_id e evidence_id UUID obrigatórios, versão BIGINT positiva, posições propostas e expires_at TIMESTAMPTZ indexado para descarte.

Simular a chegada da cobrança 08/12 entre a prévia e a confirmação. Exigir nova revisão somente das posições ainda elegíveis. Revogar o acesso à conta e verificar a recusa sem expor os dados da fatura.

Recusar a projeção e conferir que a cobrança 07/12 permanece. Aceitar em outro cenário e reimportar a mesma linha sem duplicar posições. Após revisar e confirmar a parcela 08/12 de R$ 105, conferir que restam quatro estimativas de R$ 100 e uma cobrança de R$ 105, sem pagamento presumido.
