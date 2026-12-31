# PB-12 — Antecipação de parcelas do cartão

**Opção B aprovada** · v1.1 · 30/12/2026 · [Etapa 8](INDEX.md)

## Base aprovada

A [questão funcional 8](../features/PENDING.md) permite simular antecipações totais e parciais na [FEATURE 16](../features/FEATURE-16.md) e registrar condições confirmadas pelo emissor na [FEATURE 09](../features/FEATURE-09.md). O [ADR-027](../adr/ADR-027.md) preserva a identidade das parcelas. A decisão trata de como aproveitar a simulação ao abrir o formulário de registro.

| Opção | Fluxo | Consequência |
|---|---|---|
| A · Preenchimento independente | Selecionar novamente as parcelas e digitar as condições efetivas do emissor. | Simplifica a integração entre os domínios. Exige repetir dados e conferir possíveis erros de digitação. |
| B · Preenchimento assistido | Permitir trazer a seleção e o desconto simulado para uma nova conferência. | Evita redigitação. Exige distinguir hipóteses de condições confirmadas e detectar alterações nas parcelas. |

## Decisão aprovada · 30/12/2026

**Opção B.** Oferecer “Usar como rascunho” e manter o registro manual independente. Identificar o desconto como hipótese até o usuário conferir as condições efetivas do emissor. A simulação permanece intacta. Abrir o formulário não altera faturas, limites, caixa ou cronograma e não envia pedidos ao emissor.

### Contratos aprovados

Chamadas unárias com os [tipos comuns](04-compatibilidade.md). Campos obrigatórios salvo indicação contrária. Planning compara os cenários e consulta Financial para calcular os efeitos nas parcelas e faturas. Financial valida e registra a antecipação.

| RPC ou mensagem | Campos numerados | Regra |
|---|---|---|
| SimulateInstallmentAdvance | 1 · workspace_id string UUID, 2 · selection AdvanceSelection, 3 · discount Money | Comparar a base e a hipótese. Salvar somente por solicitação conforme a [MD-11](../data-model/11-simulacoes.md). |
| AdvanceSelection | 1 · credit_account_id string UUID, 2 · installment_ids repeated string UUID, 3 · target_cycle string | Exigir ao menos uma parcela da conta indicada, sem repetição. Identificar o ciclo de destino. |
| AdvanceComparison | 1 · original Money, 2 · discount Money, 3 · net Money, 4 · savings Money, 5 · savings_percent string decimal, 6 · impacts repeated AdvanceImpact | Mostrar economia nominal e efeitos previstos nas faturas e no fluxo de caixa. |
| AdvanceImpact | 1 · cycle string, 2 · due_date CivilDate, 3 · before Money, 4 · after Money, 5 · kind enum | Distinguir fatura e projeção de caixa. Não somar as duas visões. |
| PreviewInstallmentAdvance | 1 · workspace_id string UUID, 2 · selection AdvanceSelection, 3 · issuer_discount Money, 4 · simulation_version_id string UUID opcional | Produzir nova conferência em Financial com as condições informadas pelo usuário. Devolver 1 · preview_id string UUID, 2 · version int64 positivo e 3 · comparison AdvanceComparison. |
| RecordInstallmentAdvance | 1 · context WriteContext, 2 · preview_id string UUID, 3 · version int64 positivo | Exigir confirmação explícita da prévia de Financial. Devolver o [recibo da operação](06-operacoes.md). Uma referência de simulação não autoriza escrita. |

- Ao usar um cenário salvo, revalidar acesso às fontes pelo contrato de Planning. Para cenário não salvo, transportar a seleção apenas em memória. Revalidar as parcelas em Financial nos dois caminhos. Sinalizar diferenças e impedir a inclusão automática de parcelas substitutas.
- Conferir elegibilidade, valores, desconto, permissões, [fechamento](../adr/ADR-042.md) e revisões das faturas envolvidas. Se houver mudança após a prévia, aplicar a [PB-02](02-conflitos.md) e exigir nova conferência. Em resposta perdida, consultar a [PB-01](01-gravacoes.md).
- Atualizar atomicamente o cronograma e as composições afetadas conforme a [MD-10](../data-model/10-faturas.md). Manter pagamentos anteriores, evitar duplicar a despesa e preservar as condições originais. Atualizar a projeção somente após o registro, considerando o desconto uma vez e sem repetir as parcelas incorporadas à fatura. O pagamento segue a [PB-09](09-liquidacoes.md).

### Correspondência física aprovada

Reutilizar as parcelas identificadas e versões de faturas da MD-10. Em financial.installment_advance_previews, exigir id UUID primário, workspace_id e author_id UUID, version BIGINT positiva, target_cycle TEXT, discount NUMERIC não negativo, currency_code TEXT e expires_at TIMESTAMPTZ. Garantir unicidade de (workspace_id, id) e indexar o vencimento para descarte. Vincular os identificadores e versões das parcelas e ciclos conferidos à prévia. Preservar o recibo após o descarte. Manter a versão da simulação opcional e independente do registro efetivo.

### Verificações previstas

Simular a antecipação de três parcelas de R$ 100 com desconto de R$ 15. Mostrar R$ 285 e economia de 5%. Se o emissor confirmar apenas R$ 12 de desconto, apresentar R$ 288 e economia de 4% antes de registrar. Preservar a simulação original. Se uma parcela já tiver sido paga, interromper a confirmação e revisar a seleção. Repetir o registro autorizado sem duplicar parcelas nem criar pagamento.

Descartar o rascunho sem confirmar e verificar que cronograma, projeção original e simulação salva permanecem intactos. Confirmar em outro teste e conferir que a cobrança antecipada não gera pagamento nem nova despesa.
