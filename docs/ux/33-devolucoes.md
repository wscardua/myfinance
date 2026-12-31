# UX-33 — Devoluções de transferências em trânsito

**Pendente de aprovação** · v1.0 · 31/12/2026 · [Etapa 9](INDEX.md)

## Decisão sobre a confirmação do crédito

Uma [transferência própria](../features/FEATURE-04.md) já saiu da origem. Antes de chegar ao destino, parte ou todo o valor voltou à conta de origem. O usuário conferiu o crédito no banco, mas ainda não importou o extrato. Como registrar a devolução?

| Opção | Quando permitir a baixa | Consequência |
|---|---|---|
| A · Exigir extrato | Aguardar o crédito importado e confirmar o vínculo com a transferência. | Reduz erros de digitação. O saldo da origem pode ficar desatualizado até a importação. |
| B · Aceitar confirmação manual | Aceitar o crédito verificado pelo usuário com valor, moeda, conta e data efetiva. Permitir conciliar o extrato depois. | Atualiza o saldo antes da importação. Exige evitar duplicidade e distinguir o crédito de um aviso de rejeição. |

**Recomendação para validação · opção B.** Aplicar a devoluções integrais e parciais na moeda de origem, sem nova conversão. Preservar a possibilidade de confirmar a partir do extrato. A [PB-28](../contracts/28-transferencias.md) já permite confirmar manualmente a saída em um caso específico. Esta proposta trata do retorno à origem após débito confirmado.

## Fluxo proposto

- Mostrar o débito original, o valor recebido no destino, devoluções anteriores e o saldo ainda em trânsito. Informar o impacto da devolução antes de confirmar. Um aviso de rejeição, cancelamento ou sugestão da IA não comprova o crédito.
- Exigir confirmação explícita de que o crédito ocorreu. Validar acesso às duas contas, moeda, data, versão e valor positivo até o residual. Em caso de conversão ou diferença sem explicação, manter a divergência para revisão conforme o [ADR-039](../adr/ADR-039.md). Não presumir tarifa nem devolver encargos sem comprovação.
- Financial baixa apenas o valor confirmado contra a conta de origem, com data própria. Preservar o histórico liquidado e o custo proporcional aplicável conforme a [RN-01.02](../business-rules/01-nucleo-financeiro.md). O principal devolvido não gera receita. Não executar transferência bancária.
- Gravar intenção, efeitos e vínculo atomicamente. Em conflito com recebimento ou devolução concorrente, atualizar o residual e pedir nova revisão. Se o extrato chegar depois, [conciliar](../adr/ADR-025.md) com o crédito existente. Exigir revisão em situações ambíguas ou parciais. Corrigir erro de lançamento pelo [ADR-024](../adr/ADR-024.md).

## Exemplo fictício

Uma transferência de R$ 500 sem tarifas teve R$ 300 recebidos no destino. O usuário confirma o retorno de R$ 150 à origem. Restam R$ 50 em trânsito. Importar depois o crédito de R$ 150 não altera novamente o saldo. Recusar uma nova devolução de R$ 60 sem outra mudança no residual.
