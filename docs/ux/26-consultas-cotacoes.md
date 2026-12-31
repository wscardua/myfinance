# UX-26 — Limites para consultas adicionais de cotações

**Pendente de aprovação** · v1.0 · 31/12/2026 · [Etapa 9](INDEX.md)

## Decisão de custo e disponibilidade

Quando uma cotação pública de [câmbio](../features/FEATURE-29.md) ou [criptoativo](../features/FEATURE-32.md) varia de forma atípica, a [PB-31](../contracts/31-cotacoes.md) prioriza uma observação independente já disponível. Se faltar essa observação, como proteger a capacidade da [coleta diária](../adr/ADR-087.md) ao consultar outra fonte autorizada?

| Opção | Controle no portal | Consequência |
|---|---|---|
| A · Limite compartilhado | Usar o saldo geral autorizado da fonte para a coleta e a conferência. | Menos configuração. Muitas variações simultâneas podem consumir a capacidade da próxima coleta. |
| B · Limite separado | O administrador geral define um teto para consultas extras dentro da cota da fonte e reserva capacidade para a coleta programada. | Preserva a capacidade reservada. Mais casos podem aguardar revisão quando o teto for atingido. |

**Recomendação para validação · opção B.** Sem teto adicional configurado, permitir a conferência com informações já disponíveis. Encaminhar casos inconclusivos ao administrador geral. A coleta programada mantém sua política.

## Fluxo proposto para B

1. Em [Administração](../features/FEATURE-31.md), exibir fonte, período de renovação, unidade de cobrança, limite geral, consumo, reservas, teto adicional e saldo efetivo. Mostrar a vigência antes de confirmar. Versionar a política conforme a [MD-20](../data-model/20-configuracoes.md) e auditar a mudança. Reduzir o teto preserva consumo e reservas anteriores.
2. Financial verifica a comparabilidade e a independência. Na ausência de comparação elegível, Automation só consulta a fonte se licença, orçamento e limites permitirem. Reservar o consumo atomicamente antes da chamada, descontando a capacidade comprometida com a coleta programada. Aplicar também limites globais quando várias rotinas compartilham o mesmo contrato. Uma repetição da mesma solicitação não pode duplicar a reserva. Em resultado incerto, reconciliar antes de repetir.
3. Se faltar capacidade, exibir “Aguardando revisão” com motivo e horário no portal. Reutilizar a decisão individual da PB-31. Manter agentes e MCPs sem poder de aprovação. Não enviar posições privadas. No desktop, seguir as [regras de validade](../business-rules/01-nucleo-financeiro.md) e preservar valores históricos. Não disparar alertas com cotações pendentes ou defasadas.

## Exemplo e verificações

Exemplo fictício com uma unidade por consulta. De 100 unidades no período, 80 foram consumidas, incluindo 8 extras. Há 15 reservadas para coletas e o teto adicional é 10. Restam 5 livres no total e 2 para conferências. Se três pedidos chegarem juntos, no máximo dois podem consultar a fonte, mesmo com workers concorrentes. O terceiro segue para revisão se não puder reutilizar uma observação elegível.

Conferir teto zero, esgotamento do limite geral antes do adicional, mudança de período, repetição após falha e consulta já coberta por dados existentes. A aprovação desta proposta não contrata fontes nem fixa valores. Detalhar campos da política, reservas e reconciliação antes da implementação. Provedores, licenças, preços, tolerâncias e janelas de comparação continuam pendentes.
