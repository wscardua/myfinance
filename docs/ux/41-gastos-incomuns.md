# UX-41 — Alertas de gastos incomuns

**Opção B aprovada** · v1.1 · 31/12/2026 · [Etapa 9](INDEX.md)

## Decisão de personalização

Como identificar uma despesa que merece atenção na [análise comportamental](../features/FEATURE-23.md) e nos [alertas pessoais](../features/FEATURE-24.md)? A escolha determina quando o sistema pode usar o histórico para avisar o usuário.

| Opção | Disparo | Benefício e risco |
|---|---|---|
| A · Limite manual | Avisar quando uma compra ultrapassar o valor definido pelo usuário para a categoria e moeda. | Funciona desde a primeira compra. Exige que o usuário mantenha os limites atualizados. |
| B · Limite manual e comparação opcional | Preservar o limite manual e oferecer comparação com o histórico pessoal da categoria, desativada por padrão. | Pode identificar uma mudança mesmo abaixo do teto escolhido. Pode gerar avisos pouco úteis quando o contexto de compra muda. |

**Opção B aprovada em 31/12/2026.** Permitir escolher cada critério por usuário e espaço. Se ambos forem atingidos pela mesma compra, emitir um aviso com os dois motivos. Explicar a comparação e permitir desativá-la. Não apresentar uma diferença de valor como indício comprovado de fraude.

## Regras aprovadas

- Usar despesas efetivamente reconhecidas uma vez por compra. Excluir transferências próprias, previsões, simulações e pagamentos de faturas já representados pelas compras. Não somar moedas diferentes nem repetir o aviso a cada parcela.
- Para o critério histórico, Analytics compara apenas operações anteriores autorizadas da mesma categoria, moeda e contexto comparável. Respeitar as [exclusões pessoais](../contracts/36-aprendizado.md), a [suspensão do aprendizado](../adr/ADR-105.md) e a [parcela individual confirmada](../adr/ADR-111.md) de compras compartilhadas autorizadas. Não reutilizar padrões descartados ou bloqueados.
- Usar como referência a mediana de compras comparáveis, excluindo a própria compra avaliada. Exigir amostra suficiente e diferença relevante em valor e proporção. Versionar e validar janela, amostra mínima e limites antes de ativar a comparação. Sem base adequada, omitir o motivo histórico e manter o critério manual configurado.
- Automation revalida acesso e relevância antes da entrega e da abertura. Usar [avisos privados](21-alertas.md), sem enviar dados financeiros a modelos externos. Nenhum aviso corrige, bloqueia ou movimenta dinheiro.

A [PB-37](../contracts/37-alertas.md) detalha configuração e entrega. Os parâmetros estatísticos permanecem pendentes de calibração. O exemplo não fixa um limite padrão.

## Exemplo fictício

Uma compra de R$ 320 ultrapassa um limite manual de R$ 300. Se o histórico autorizado também indicar desvio, mostrar os dois motivos na mesma ocorrência. Se a comparação estiver desligada ou não houver histórico suficiente, mostrar somente o limite ultrapassado. Os valores são ilustrativos.
