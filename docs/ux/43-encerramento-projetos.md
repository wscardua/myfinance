# UX-43 — Encerramento de projetos com pendências

**Pendente de aprovação** · v1.0 · 31/12/2026 · [Etapa 9](INDEX.md)

## Decisão de produto

Uma viagem terminou, mas ainda há parcelas a pagar e dinheiro reservado. Quando o titular pode marcar o [projeto](../features/FEATURE-15.md) como concluído?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Aguardar a quitação | Exigir que os compromissos sejam resolvidos e as reservas revisadas antes de encerrar. | Simplifica a lista de projetos concluídos. Um projeto pode ficar ativo por meses após o fim das atividades. |
| B · Encerrar com pendências visíveis | Permitir concluir as atividades após revisar as pendências. Manter os compromissos e as reservas nos controles financeiros. | Reflete a data real de conclusão. Exige distinguir conclusão do projeto de quitação financeira. |

**Recomendação para validação · opção B.** Mostrar “Atividades concluídas” e indicar separadamente a situação financeira autorizada. Exigir confirmação do titular. O encerramento não libera dinheiro, cancela obrigações nem altera metas automaticamente.

## Fluxo proposto

- Apresentar orçamento e realizado, próximos vencimentos, reservas e vínculos com metas dentro das permissões atuais. Não revelar recursos privados, contagens ou diferenças que permitam inferi-los. Se a cobertura for insuficiente, não afirmar que o projeto está quitado.
- Revalidar titularidade, versões e vínculos na confirmação. Preservar a [restrição de edição](../adr/ADR-188.md) e o modo de leitura de projetos com [titularidade pendente](../adr/ADR-185.md). Se o impacto mudar durante a revisão, pedir nova confirmação.
- Encerrar o acompanhamento proativo de atividades do projeto. Manter vencimentos, projeções de caixa e avisos financeiros aplicáveis. Uma parcela futura continua vinculada à compra original e entra uma única vez na projeção.
- Preservar as [reservas virtuais](../adr/ADR-040.md) e a [meta associada](13-meta-projeto.md). Liberar ou realocar recursos exige ação separada, autorização e confirmação. Registrar liquidações posteriores no histórico, sem reabrir o projeto ou reconhecer uma nova despesa.

## Exemplo fictício

A viagem terminou com duas parcelas de R$ 300 e uma reserva de R$ 200. Na opção B, o titular conclui as atividades e continua vendo R$ 600 a pagar e R$ 200 reservados, se autorizado. O encerramento não altera o saldo livre. Cada pagamento posterior reduz a obrigação conforme o valor efetivamente liquidado.
