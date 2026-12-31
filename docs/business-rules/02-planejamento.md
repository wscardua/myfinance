# Bloco 2 — Planejamento

**Planejamento · RN-02.01 e RN-02.02 aprovadas** · v1.4 · 31/12/2026 · [Etapa 6](INDEX.md)

## Regras vigentes

Conforme o [ADR-045](../adr/ADR-045.md), o motor financeiro fornece saldos, compromissos, baixas e reservas autorizados. Planning usa os contratos públicos e preserva as permissões de cada recurso nos resultados derivados.

- Comparar orçamento e custos do projeto por competência. O [acúmulo por categoria](../features/FEATURE-12.md) é opcional e transfere apenas margem positiva. Essa margem não gera entrada prevista.
- Na [UX-44](../ux/44-orcamentos-recorrentes.md), a exceção substitui a base do período. Somar ao valor aplicável a margem positiva transportada e o saldo líquido dos remanejamentos. Subtrair despesas reconhecidas para obter a margem restante. Recalcular o transporte opcional enquanto houver efeito, inclusive após o fim da mudança de base.
- No [fluxo projetado](../features/FEATURE-13.md), o compromisso substitui a estimativa correspondente. Após baixa parcial, projetar apenas o residual. Contar parcelas incluídas em faturas uma vez.
- Medir o avanço da [meta](../features/FEATURE-14.md) pelo seu alvo e a cobertura do [projeto](../features/FEATURE-15.md) pelo orçamento. O vínculo não duplica reservas.
- Manter [simulações](../features/FEATURE-16.md) separadas dos fatos realizados. Comparar cenários sem somá-los. Preservar moeda, precisão decimal e histórico liquidado.

## RN-02.01 — Compromissos vencidos no fluxo projetado

Como tratar valores confirmados ainda em aberto, sem nova data prevista, quando o vencimento já passou?

| Opção | Tratamento no cenário provável | Risco |
|---|---|---|
| A · Aguardar nova data | Listar pagamentos e recebimentos vencidos separadamente até informar uma data. | O saldo projetado pode ocultar uma falta imediata de caixa. |
| B · Priorizar pagamentos vencidos | Projetar as saídas vencidas no primeiro dia da projeção. Mostrar entradas vencidas à parte até haver nova previsão de recebimento. | Pode antecipar uma saída que será renegociada. |

### Decisão aprovada · 30/12/2026

**Opção B.** Partir do caixa realizado no corte. Usar o [saldo livre](../adr/ADR-041.md) como indicador separado para evitar deduções duplicadas. Sem nova data prevista, incluir o residual vencido a pagar uma vez no primeiro dia da projeção e mostrar o residual vencido a receber à parte, fora do saldo. Identificar a hipótese na [composição do saldo](../adr/ADR-244.md). Usar a nova data prevista quando informada, sem modificar o vencimento original. Recalcular após baixas e cancelamentos. A projeção não efetua pagamentos nem altera o livro financeiro.

**Exemplo de verificação.** Com R$ 2.000 em caixa, R$ 700 a pagar e R$ 500 a receber, ambos vencidos sem nova data, o cenário provável começa com R$ 1.300 após a saída projetada. Se o usuário prever o recebimento para sexta, o saldo projetado sobe para R$ 1.800 nessa data, sem outros movimentos.

**Baixa parcial.** Se o usuário já pagou R$ 200 dos R$ 700 e o caixa passou a R$ 1.800, restam R$ 500 a projetar. Antes da entrada prevista, o saldo projetado continua em R$ 1.300.

## RN-02.02 — Cenários para despesas variáveis

A [FEATURE 07](../features/FEATURE-07.md) permite estimativa manual ou média das três últimas ocorrências comparáveis. O [ADR-242](../adr/ADR-242.md) permite comparar cenários. A regra abaixo define como variar a estimativa histórica de despesa entre eles.

| Opção | Regra | Consequência |
|---|---|---|
| A · Variação manual | Repetir a média nos três cenários até o usuário informar valores alternativos. | Evita influência automática de extremos, mas exige ajustes para diferenciar as projeções. |
| B · Faixa histórica | Usar o menor gasto no otimista, a média no provável e o maior no pessimista. | Permite comparar cenários de imediato, mas um mês atípico pode ampliar a faixa. |

### Decisão aprovada · 30/12/2026

**Opção B.** Usar as três últimas ocorrências comparáveis, integralmente liquidadas e autorizadas da mesma série e moeda. Aplicar o mínimo no otimista, a média aritmética no provável e o máximo no pessimista. Identificar a faixa como histórico observado, sem atribuir probabilidades. O motor financeiro fornece os valores e Planning compõe cada cenário separadamente.

Na [UX-35](../ux/35-criacao-recorrencias.md), incluir no histórico apenas vínculos confirmados. Ordenar pela posição original, contar cada ocorrência uma vez e revalidar a autorização ao recalcular. Com menos de três ocorrências elegíveis, solicitar valor manual sem revelar o motivo de exclusão de dados privados.

Preservar estimativas manuais e ajustes individuais nos três cenários. Se faltarem dados para a média, solicitar valor manual. Ao confirmar o compromisso, substituir a estimativa correspondente em todos os cenários e projetar apenas o residual. Manter simulações e lançamentos efetivos separados.

**Exemplo de verificação.** Com despesas de R$ 180, R$ 210 e R$ 270, projetar R$ 180 no otimista, R$ 220 no provável e R$ 270 no pessimista. Uma cobrança confirmada de R$ 230 ainda em aberto substitui os três valores. Após uma baixa de R$ 80, restam R$ 150 em cada cenário.

Com apenas duas ocorrências elegíveis, solicitar a estimativa manual sem preencher a terceira com zero. Um ajuste individual de R$ 200 prevalece nos três cenários até a confirmação da cobrança, mesmo após recálculo da série.
