# PB-30 — Projeção de parcelamentos importados em andamento

**Opção B aprovada** · v1.1 · 30/12/2026 · [Etapa 8](INDEX.md)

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

### Persistência e verificações previstas

Em financial.installment_plans, permitir total contratado ausente para planos incompletos. Em financial.installments, vincular origem e estado da estimativa à posição única por plano. Preservar a versão da evidência. Em financial.installment_projection_previews, usar id UUID primário, workspace_id, user_id e evidence_id UUID obrigatórios, versão BIGINT positiva, posições propostas e expires_at TIMESTAMPTZ indexado para descarte.

Simular a chegada da cobrança 08/12 entre a prévia e a confirmação. Exigir nova revisão somente das posições ainda elegíveis. Revogar o acesso à conta e verificar a recusa sem expor os dados da fatura.

Recusar a projeção e conferir que a cobrança 07/12 permanece. Aceitar em outro cenário e reimportar a mesma linha sem duplicar posições. Após revisar e confirmar a parcela 08/12 de R$ 105, conferir que restam quatro estimativas de R$ 100 e uma cobrança de R$ 105, sem pagamento presumido.
