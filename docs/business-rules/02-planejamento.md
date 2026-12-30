# Bloco 2 — Planejamento

**Em análise · RN-02.01 pendente** · v1.0 · 30/12/2026 · [Etapa 6](INDEX.md)

## Regras vigentes

Conforme o [ADR-045](../adr/ADR-045.md), o motor financeiro fornece saldos, compromissos, baixas e reservas autorizados. Planning usa os contratos públicos e preserva as permissões de cada recurso nos resultados derivados.

- Comparar orçamento e custos do projeto por competência. O [acúmulo por categoria](../features/FEATURE-12.md) é opcional e transfere apenas margem positiva. Essa margem não gera entrada prevista.
- No [fluxo projetado](../features/FEATURE-13.md), o compromisso substitui a estimativa correspondente. Após baixa parcial, projetar apenas o residual. Contar parcelas incluídas em faturas uma vez.
- Medir o avanço da [meta](../features/FEATURE-14.md) pelo seu alvo e a cobertura do [projeto](../features/FEATURE-15.md) pelo orçamento. O vínculo não duplica reservas.
- Manter [simulações](../features/FEATURE-16.md) separadas dos fatos realizados. Comparar cenários sem somá-los. Preservar moeda, precisão decimal e histórico liquidado.

## RN-02.01 — Compromissos vencidos no fluxo projetado

**Pendente de aprovação.** Como tratar valores confirmados ainda em aberto, sem nova data prevista, quando o vencimento já passou?

| Opção | Tratamento no cenário provável | Risco |
|---|---|---|
| A · Aguardar nova data | Listar pagamentos e recebimentos vencidos separadamente até informar uma data. | O saldo projetado pode ocultar uma falta imediata de caixa. |
| B · Priorizar pagamentos vencidos | Projetar as saídas vencidas no primeiro dia da projeção. Mostrar entradas vencidas à parte até haver nova previsão de recebimento. | Pode antecipar uma saída que será renegociada. |

### Recomendação para validação

**Opção B.** Partir do saldo de caixa realizado no corte, sem descontar novamente compromissos já considerados no [saldo livre](../adr/ADR-041.md). Identificar a hipótese na [composição do saldo](../adr/ADR-244.md). Usar a nova data prevista quando informada, sem modificar o vencimento original. Recalcular após baixas e cancelamentos. A projeção não efetua pagamentos nem altera o livro financeiro.

**Exemplo proposto.** Com R$ 2.000 em caixa, R$ 700 a pagar e R$ 500 a receber, ambos vencidos sem nova data, o cenário provável começa com R$ 1.300 após a saída projetada. Se o usuário prever o recebimento para sexta, o saldo projetado sobe para R$ 1.800 nessa data, sem outros movimentos.
