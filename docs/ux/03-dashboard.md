# UX-03 — Prioridade dos indicadores no dashboard

**Opção B aprovada** · v1.1 · 30/12/2026 · [Etapa 9](INDEX.md)

## Decisão de experiência

Que informação deve aparecer primeiro no [dashboard](../features/FEATURE-01.md) de quem ainda não personalizou os indicadores ou escolheu restaurar o padrão?

| Opção | Primeira informação | Benefício e risco |
|---|---|---|
| A · Resultado do mês | Receitas recebidas, despesas pagas e resultado realizado do período. | Facilita conferir o que aconteceu. Pode levar o usuário a interpretar o resultado do mês como dinheiro livre. |
| B · Saldo livre | Valor livre até o corte, composição e próximos vencimentos. Em seguida, resultado realizado. | Ajuda a avaliar compromissos antes de gastar. Exige destacar a data de corte e separar o saldo livre de uma projeção. |

![Comparação com os mesmos valores fictícios. A começa pelo resultado mensal de R$ 1.800 e B pelo saldo livre de R$ 2.350 até 31 de dezembro.](03-dashboard.png)

**Opção B aprovada em 30/12/2026.** Dar prioridade ao saldo livre e aos próximos vencimentos. Preservar o resultado do período, o gráfico integrado e os demais indicadores autorizados. A comparação mostra apenas o início do painel após o usuário revelar os valores. O [desenho vetorial](03-dashboard.svg) usa dados fictícios.

## Regras já aprovadas e estados da tela

- **Abertura.** Aplicar a [privacidade antes da primeira exibição](../adr/ADR-266.md). Em modo oculto, mascarar montantes sem sinal ou cor indicativa e ocultar escalas. Anunciar “Valor oculto”. A recuperação de preferências não revela dados.
- **Período.** Recuperar o [atalho inicial](../adr/ADR-365.md) por usuário e espaço. Sem escolha anterior, abrir em “Mês atual”. Adaptar o título do resultado ao período selecionado. Identificar separadamente a data de corte do [saldo livre](../adr/ADR-041.md). O exemplo usa fim do mês, sem estabelecer uma nova preferência.
- **Cálculo.** Financial fornece o saldo livre. No exemplo, R$ 4.000 disponíveis menos R$ 500 reservados e R$ 1.150 comprometidos, sem sobreposição, deixam R$ 2.350. Os dois vencimentos já integram os compromissos. Se houver cobertura comum, explicitar a parcela já reservada. O resultado de R$ 1.800 corresponde às entradas de R$ 6.400 menos as saídas de R$ 4.600 no exemplo. Não somar os dois indicadores.
- **Personalização.** Conservar a [ordem e visibilidade escolhidas](../adr/ADR-366.md). Redimensionar segue a ordem de leitura salva. Indicadores sem acesso ficam fora do painel e da personalização. Aplicar a [UX-02](02-densidade.md) às listas.
- **Falha parcial.** Manter seções independentes. Oferecer “Tentar novamente” no bloco indisponível. Se o servidor não conseguir reproduzir o corte, atualizar a visão inteira. Diferenciar zero confirmado, falta de dados e falha de consulta. Bloquear dados protegidos se a sessão ou o espaço não puderem ser validados.

## Complemento técnico da PB-22

Usar GetDashboard da [PB-22](../contracts/22-dashboard.md). O pedido conserva start e end para o resultado do período. Usar 8 · free_balance_cutoff CivilDate opcional, exigido ao solicitar o saldo livre. Vincular o corte a analytics.dashboard_contexts em free_balance_cutoff DATE anulável para consultas sem esse bloco. Qualquer mudança de corte inicia nova consulta. Não persistir valores financeiros nas preferências de apresentação.

Para o conteúdo tipado de DashboardSection, especificar FreeBalanceSummary com 1 · through_date CivilDate, 2 · available, 3 · reserved, 4 · committed, 5 · overlap e 6 · free, todos [Money](../contracts/04-compatibilidade.md) obrigatórios na mesma moeda quando o resultado for completo. Para o realizado, PeriodCashSummary contém 1 · received, 2 · paid e 3 · net Money, na mesma moeda e regime de caixa. Usar a referência temporal da seção. Em cobertura insuficiente, omitir o total não demonstrável e explicar a limitação. Os cálculos permanecem no servidor.

## Verificações previstas

Abrir sem preferências, testar “Restaurar padrão” com período personalizado e conferir que a ordem de outro usuário permanece intacta. Repetir uma seção após expiração da referência. Conferir saldo negativo, zero e uma reserva que cobre parte de um compromisso. Revalidar a ordem com zoom e leitor de tela.

**Vencimentos e preferências.** Seguir o [complemento da PB-22](../contracts/22-dashboard.md). Exibir “Ver mais vencimentos” quando houver próxima página. Preservar as linhas anteriores e oferecer nova tentativa em falha isolada. Quando a consulta completa não retornar itens, informar “Nenhum vencimento neste intervalo”. Exibir vencidos separadamente. Ao restaurar a ordem padrão, preservar período, privacidade e marcações de novidades.

**Histórico · 30/12/2026.** Opção B aprovada para a primeira abertura sem personalização e para “Restaurar padrão”. A figura mostra os valores após revelação. A abertura continua protegida.
