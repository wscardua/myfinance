# FEATURE 08 — CONTAS A PAGAR E RECEBER

**V1.0 · escopo funcional aprovado** · v1.7 · 31/12/2026 · [Índice](../INDEX.md)

- Gestão de compromissos futuros.
- Calendário de vencimentos. Aplicar a [RN-01.01](../business-rules/01-nucleo-financeiro.md) somente às previsões recorrentes. Respeitar exceções manuais e priorizar o vencimento confirmado pelo emissor sem gerar nova ocorrência, baixa ou alteração automática de competência.
- Baixa total e parcial. Na [UX-08](../ux/08-diferenca.md), pedir primeiro o valor pago ou recebido. Se for inferior ao saldo em aberto, exigir escolha entre manter o restante pendente, aplicar desconto ou detalhar outra composição. Não pré-selecionar a resposta. Alterar o valor exige nova avaliação.
- Controle de atrasos.
- Juros, multas e descontos.
- Previsão de recebimentos.
- Lembretes.
- Renegociação de datas e valores.
- Impacto no fluxo de caixa.

A [PB-09](../contracts/09-liquidacoes.md) permite confirmação direta de baixas manuais simples. Exigir prévia do servidor para grupos, conversões, componentes adicionais, diferenças sem destinação, realocações e propostas da IA. Ambos os fluxos exigem confirmação explícita.

A [MD-09](../data-model/09-compromissos.md) reúne contas a pagar e a receber em financial.commitments. Cada pagamento ou recebimento permanece em financial.settlements. As alocações em financial.settlement_allocations exigem o mesmo workspace e a mesma direção nas duas referências. Uma realocação preserva o movimento de caixa.

[Catálogo](INDEX.md)

**[Questão 7 aprovada · 30/12/2026](PENDING.md).** O compromisso confirmado substitui a estimativa da ocorrência. Após cada baixa parcial, projetar apenas o saldo em aberto. O vencimento, por si só, não comprova pagamento.
