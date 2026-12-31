# UX-10 — Pausa e encerramento de recorrências

**Opção B aprovada** · v1.1 · 31/12/2026 · [Etapa 9](INDEX.md)

## Decisão de experiência

O usuário quer retirar janeiro e fevereiro das previsões de uma mensalidade da [FEATURE 07](../features/FEATURE-07.md). Como definir o fim da pausa sem confundir a suspensão temporária com o encerramento da série?

| Opção | Escolha | Benefício e risco |
|---|---|---|
| A · Última ocorrência suspensa | Selecionar janeiro até fevereiro, inclusive. | Funciona bem para quem conhece o período de ausência. É preciso conferir quando a previsão volta. |
| B · Primeira ocorrência de volta | Selecionar janeiro como início da pausa e março como retorno. | Explicita a retomada. Exige identificar uma ocorrência futura válida. |

![Pausa da mensalidade de janeiro e fevereiro com retomada em março](10-recorrencias.png)

**Opção B aprovada em 31/12/2026.** No [exemplo](10-recorrencias.svg), mostrar as duas previsões suspensas e a retomada em 10 de março. Se o usuário escolher “Encerrar série”, pedir a primeira ocorrência que deixará de ser prevista e informar que não haverá retomada automática. Pausar ou encerrar no MyFinance não cancela contratos ou cobranças externas.

## Fluxo e contrato aprovados

- Na [PB-27](../contracts/27-recorrencias.md), usar PreviewRecurringScheduleChange com espaço, série, versão esperada, ação PAUSE ou END, posição inicial inclusiva e posição de retorno exclusiva da pausa. Exigir retorno posterior ao início e dentro da série para PAUSE. Omitir retorno para END. Se não houver retorno válido, explicar o motivo e oferecer encerramento sem selecioná-lo automaticamente.
- Usar as posições originais e apresentar os vencimentos ajustados pelo [calendário](../business-rules/01-nucleo-financeiro.md). Exibir previsões afetadas, exceções, compromissos preservados e próxima ocorrência elegível. Permitir revisão por teclado e anunciar o intervalo também em texto.
- Conforme o [ADR-026](../adr/ADR-026.md), preservar fatos realizados, exceções confirmadas, cancelamentos individuais e compromissos assumidos. Resolver conflitos antes da confirmação. Retomar pela regra vigente, inclusive reajustes ocorridos durante a pausa.
- ConfirmRecurringScheduleChange deve revalidar acesso, versão e prévia antes da gravação idempotente. Conferir que a reposição da janela não recria previsões suspensas e que a projeção virtual respeita o mesmo intervalo. Testar alteração concorrente, série finita, compromisso confirmado no intervalo e encerramento sem retorno.

**Histórico · 31/12/2026.** Aprovada a opção B. A posição de retorno já participa da previsão quando elegível. A pausa não desloca o calendário da série.
