# FEATURE 09 — CARTÕES DE CRÉDITO

**V1.0 · escopo funcional aprovado** · v1.10 · 31/12/2026 · [Índice](../INDEX.md)

A [UX-34](../ux/34-primeira-fatura.md) prevê a primeira fatura pelo calendário do cartão, priorizando a data de processamento disponível. Permitir ajustar o ciclo e mostrar o cronograma completo antes de confirmar. Sem calendário suficiente, pedir a primeira fatura. Preservar condições comprovadas pelo emissor e parcelas liquidadas. Aplicar a [PB-30](../contracts/30-parcelamentos.md) para rever previsões posteriores.

A [UX-09](../ux/09-fatura.md) destaca inclusões, remoções, alterações de itens e vencimento mesmo com total idêntico. Manter acesso à composição completa e distinguir total vigente, pagamentos e saldo restante. Se outra revisão surgir durante o registro, interromper a confirmação e pedir nova conferência.

**Parcelamentos em andamento · [PB-30](../contracts/30-parcelamentos.md).** Quando o total for desconhecido, oferecer uma prévia das parcelas restantes. Preservar cobranças e pagamentos já registrados.

**Arquivamento · [PB-25](../contracts/25-arquivamento.md).** Permitir arquivar o cartão quando as parcelas existentes continuarem visíveis e pagáveis pela conta de crédito ativa. Bloquear se uma cobrança futura exigir o cartão.

- Cartões físicos e virtuais.
- Limites individuais e compartilhados.
- Fechamento e vencimento.
- Compras à vista e parceladas.
- Compras internacionais.
- Gestão de faturas.
- Pagamento integral ou parcial.
- Antecipação de parcelas.
- Estornos e créditos.
- Projeção de faturas futuras.
- Importação e conciliação.
- Acompanhamento do limite comprometido.

O pagamento de uma fatura não pode duplicar as despesas
já reconhecidas nas compras.

A [PB-12](../contracts/12-antecipacao.md) permite usar a seleção de parcelas e o desconto simulado como rascunho. Preservar o registro manual independente. Exigir nova conferência das condições do emissor e confirmação explícita antes de alterar o cronograma.

**[Questão 8 aprovada · 30/12/2026](PENDING.md).** Permitir [simular antecipações totais ou parciais](FEATURE-16.md) com desconto informado pelo emissor. Registrar a antecipação apenas após confirmação do usuário, preservando o histórico. A cobrança antecipada não comprova pagamento nem gera outra despesa.

A [PB-09](../contracts/09-liquidacoes.md) exige a revisão vigente da fatura e a versão do compromisso ao registrar um pagamento. Se alguma mudar, interromper a gravação e solicitar nova conferência. Preservar pagamentos anteriores e evitar repetir a despesa das compras.

A [MD-10](../data-model/10-faturas.md) mantém uma fatura por conta de crédito e ciclo, com versões completas e imutáveis da composição. Somente uma versão pode estar vigente. As revisões preservam o compromisso e os pagamentos já registrados. Reimportar a mesma composição não cria outra revisão.

[Catálogo](INDEX.md)
