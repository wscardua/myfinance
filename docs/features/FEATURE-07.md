# FEATURE 07 — RECORRÊNCIAS

**V1.0 · escopo funcional aprovado** · v1.8 · 31/12/2026 · [Índice](../INDEX.md)

A [UX-35](../ux/35-criacao-recorrencias.md) permite criar a série com ou sem vínculos históricos. Mostrar candidatos autorizados sem seleção automática e exigir confirmação. Associar cada lançamento a uma única ocorrência. Preservar fatos e períodos fechados, sem gerar pendências retroativas para lacunas. A [PB-27](../contracts/27-recorrencias.md) permite corrigir o vínculo sem excluir o lançamento.

- Receitas e despesas recorrentes.
- Frequências configuráveis. Aplicar o [calendário aprovado na RN-01.01](../business-rules/01-nucleo-financeiro.md). Usar o último dia do mês quando faltar o dia escolhido e depois aplicar a preferência da série para fins de semana. Manter a data por padrão, com opções de antecipar para sexta ou adiar para segunda. Preservar o dia original da série. Feriados ficam fora do ajuste automático.
- Valores fixos e estimados.
- Data inicial e final.
- Geração de lançamentos previstos.
- Alteração de ocorrências individuais.
- Alteração de ocorrências futuras. Para receitas e despesas de valor fixo, mostrar o intervalo alterado e preservar o próximo reajuste agendado conforme a [PB-27](../contracts/27-recorrencias.md).
- Suspensão e cancelamento. Na [UX-10](../ux/10-recorrencias.md), selecionar a primeira ocorrência suspensa e a primeira de retorno. Mostrar o intervalo afetado e retomar pela regra vigente, preservando reajustes e exceções. Encerrar exige escolha explícita e não prevê retorno. Nenhuma ação cancela contratos externos.
- Identificação inteligente de assinaturas e recorrências.

[Catálogo](INDEX.md)

**[Questão 7 aprovada · 30/12/2026](PENDING.md).** Escolher por série o valor manual ou a média das três últimas ocorrências comparáveis integralmente liquidadas na mesma moeda. Contar cada ocorrência uma vez. Atualizar automaticamente quando o histórico autorizado mudar e preservar ajustes individuais. Solicitar estimativa manual quando faltarem dados.

**Cenários aprovados · 30/12/2026.** Conforme a [RN-02.02](../business-rules/02-planejamento.md), para despesas variáveis com estimativa histórica, Financial fornece mínimo, média aritmética e máximo das três últimas ocorrências comparáveis, autorizadas e integralmente liquidadas da mesma série e moeda. Planning aplica esses valores aos cenários otimista, provável e pessimista, respectivamente. Preservar ajustes manuais e substituir a previsão pelo residual confirmado em todos os cenários.
