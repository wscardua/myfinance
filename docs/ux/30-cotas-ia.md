# UX-30 — Disponibilidade do assistente e cotas de IA

**Pendente de aprovação** · v1.0 · 31/12/2026 · [Etapa 9](INDEX.md)

## Decisão de disponibilidade

Quando uma automação opcional e um pedido direto do usuário disputam a mesma cota de IA, quanto da margem pode ser consumido em segundo plano? A [RN-05.01](../business-rules/05-administracao-governanca.md) já exige saldo diário e mensal em UTC. Os [limites por tarefa](../adr/ADR-063.md) continuam aplicáveis nas duas opções.

| Opção | Regra dentro da cota compartilhada | Consequência |
|---|---|---|
| A · Ordem de chegada | Admitir qualquer pedido autorizado com margem suficiente. | Aproveita a cota com flexibilidade. Uma rotina pode esgotar o saldo antes de o usuário abrir o assistente. |
| B · Margem para o usuário | Limitar o consumo conjunto das automações opcionais a uma parte da cota. Pedidos diretos podem usar todo o saldo disponível. | Preserva margem para a conversa e a configuração inicial assistida. Algumas rotinas podem ficar pendentes e parte da cota pode expirar sem uso. |

**Recomendação para validação · opção B.** O administrador geral define o teto das automações dentro das cotas existentes. A proposta não aumenta orçamento ou garante atendimento se outro limite for atingido. Medir o uso antes de fixar valores conforme a [L15](../architecture/GAPS.md).

## Aplicação proposta

- Classificar a origem no servidor pela intenção autorizada. Uma ação direta mantém a origem ao passar por um worker ou retomar uma tarefa. Uma execução agendada continua automática mesmo se a rotina tiver sido criada pelo usuário. Rejeitar classificação fornecida pelo modelo ou cliente como prova de prioridade.
- No portal, exibir limites diário e mensal, consumo, reservas pendentes e margem para automações. Versionar a configuração na [MD-20](../data-model/20-configuracoes.md) e mostrar o impacto antes da [ativação](../contracts/39-ativacao.md). Sem teto automático definido para uma cota compartilhada, manter as chamadas opcionais automáticas suspensas nessa cota.
- Verificar e reservar todos os limites aplicáveis na mesma transação da [MD-16](../data-model/16-consumo-ia.md). Contar cada tentativa uma vez no gasto. A parcela automática integra o total. Manter o orçamento de avaliações separado. Preservar operações financeiras determinísticas, coletas de cotações sem inferência e backups.
- Se faltar margem, indicar o motivo e a próxima renovação aplicável, quando conhecida. Oferecer continuidade manual e preservar etapas confirmadas. Não reenviar automaticamente após a renovação. Não exibir consumo de terceiros.

## Exemplo fictício

Com uma cota diária de 100 unidades, teto automático de 70, consumo automático de 65 e consumo direto de 10, restam 25 no total. Uma rotina que exige 10 excede as 5 unidades restantes do teto automático. Um pedido direto de 10 ainda pode ser aceito se os outros limites permitirem. Os números não definem preços ou percentuais de produção.

Conferir pedidos concorrentes, troca de rota, redução de teto, resposta incerta e renovação diária com cota mensal esgotada. Validar que uma mesma tentativa não seja cobrada duas vezes nos relatórios.
