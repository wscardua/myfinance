# FEATURE 23 — ANÁLISE COMPORTAMENTAL

**V1.0 · escopo funcional aprovado** · v1.11 · 31/12/2026 · [Índice](../INDEX.md)

A [UX-41](../ux/41-gastos-incomuns.md) combina um limite manual por categoria e moeda com comparação histórica opcional, desligada por padrão. Emitir um aviso por compra com os motivos válidos. Sem base comparável, preservar a avaliação manual. Não repetir por parcela ou pagamento de fatura. Usar a [PB-37](../contracts/37-alertas.md) e revalidar permissões antes de exibir qualquer motivo.

**Aprendizado pessoal · [PB-36](../contracts/36-aprendizado.md).** Desconsiderar as compras selecionadas e seus efeitos indiretos nas inferências pessoais. Preservar relatórios e análises solicitadas. Revalidar resultados preparados antes da exclusão.

DIFERENCIAL INTELIGENTE CONFIRMADO.

- Padrões de consumo.
- Variações de gastos.
- Sazonalidade.
- Gastos atípicos.
- Mudanças comportamentais.
- Assinaturas e recorrências.
- Comparação com o próprio histórico.
- Oportunidades de economia.

A [suspensão do aprendizado pessoal](../adr/ADR-105.md) preserva as análises solicitadas. As atividades do período de suspensão e as [compras excluídas individualmente](../adr/ADR-108.md) permanecem fora das inferências pessoais futuras, inclusive em indicadores derivados usados para personalização.

Uma [compra compartilhada](../adr/ADR-110.md) só pode influenciar hábitos individuais mediante indicação explícita do próprio membro. Usar apenas a [parte individual confirmada e autorizada](../adr/ADR-111.md) para inferir padrões de valor. Sem ela, limitar a participação a dados não monetários e manter a compra fora das médias de valores pessoais. Preservar as análises autorizadas do espaço e a privacidade das escolhas pessoais.

Apresentar a [cobertura das médias pessoais](../adr/ADR-112.md) com contagens e percentual sobre as compras elegíveis para frequência. Se as bases não forem comparáveis ou autorizadas, limitar a explicação da média válida ao critério de inclusão.

Ao [comparar médias pessoais entre períodos](../adr/ADR-113.md), validar a composição das compras e o impacto dos dados ausentes. Se a comparação for inconclusiva, apresentar os resultados autorizados separadamente e explicar a limitação.

**[Questão 15 aprovada · 30/12/2026](PENDING.md).** No resumo semanal ou mensal, apresentar mudanças relevantes com base de comparação identificada. Respeitar as exclusões de aprendizado e omitir tendências sem evidência suficiente. Identificar possíveis assinaturas sobrepostas como hipótese.

[Catálogo](INDEX.md)
