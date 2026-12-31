# ARQ-07 — Revisão de encerramento

**Conjunto aprovado conceitualmente · 23 decisões** · v1.1 · 27/12/2026 · [Estado do projeto](../PROJECT_STATUS.md)

A [arquitetura de memória e personalização](ARQ-07-memory.md) define quando o assistente pode aprender com atividades autorizadas, como o usuário controla esse aprendizado e como explicar as evidências. O servidor mantém as permissões por workspace e recurso. Os domínios preservam seus registros oficiais e o motor financeiro realiza os cálculos.

## Decisões por questão

| Questão | Decisão aprovada |
|---|---|
| ARQ-07.01 | [ADR-091 — Sugestões de baixo impacto com base em padrões inferidos](../adr/ADR-091.md) |
| ARQ-07.02 | [ADR-092 — Critérios de confiança por tipo de sugestão](../adr/ADR-092.md) |
| ARQ-07.03 | [ADR-093 — Reavaliação de padrões por eventos e validade temporal](../adr/ADR-093.md) |
| ARQ-07.04 | [ADR-094 — Orientações temporárias de apresentação por pedido ou conversa](../adr/ADR-094.md) |
| ARQ-07.05 | [ADR-095 — Preferências pessoais de apresentação por workspace](../adr/ADR-095.md) |
| ARQ-07.06 | [ADR-096 — Compartilhamento explícito de regras de classificação](../adr/ADR-096.md) |
| ARQ-07.07 | [ADR-097 — Preferência pessoal para conflitos recorrentes de classificação](../adr/ADR-097.md) |
| ARQ-07.08 | [ADR-098 — Central Minhas Memórias e controles na conversa](../adr/ADR-098.md) |
| ARQ-07.09 | [ADR-099 — Bloqueio pessoal de sugestões após excluir uma memória](../adr/ADR-099.md) |
| ARQ-07.10 | [ADR-100 — Sugestão pontual durante um bloqueio pessoal](../adr/ADR-100.md) |
| ARQ-07.11 | [ADR-101 — Prioridade das memórias opcionais por tarefa](../adr/ADR-101.md) |
| ARQ-07.12 | [ADR-102 — Intervalo por tipo para repetir sugestões ignoradas](../adr/ADR-102.md) |
| ARQ-07.13 | [ADR-103 — No máximo uma sugestão proativa opcional por interação](../adr/ADR-103.md) |
| ARQ-07.14 | [ADR-104 — Pausa pessoal das sugestões proativas por workspace](../adr/ADR-104.md) |
| ARQ-07.15 | [ADR-105 — Suspensão do aprendizado de padrões pessoais por workspace](../adr/ADR-105.md) |
| ARQ-07.16 | [ADR-106 — Data da compra e primeiro registro no aprendizado pessoal](../adr/ADR-106.md) |
| ARQ-07.17 | [ADR-107 — Primeiro registro efetivo de uma compra importada](../adr/ADR-107.md) |
| ARQ-07.18 | [ADR-108 — Exclusão individual de uma compra do aprendizado pessoal](../adr/ADR-108.md) |
| ARQ-07.19 | [ADR-109 — Revisão das exclusões individuais em Minhas Memórias](../adr/ADR-109.md) |
| ARQ-07.20 | [ADR-110 — Participação explícita de compras compartilhadas no aprendizado pessoal](../adr/ADR-110.md) |
| ARQ-07.21 | [ADR-111 — Parte individual confirmada nas inferências sobre compras compartilhadas](../adr/ADR-111.md) |
| ARQ-07.22 | [ADR-112 — Cobertura das médias pessoais de compras compartilhadas](../adr/ADR-112.md) |
| ARQ-07.23 | [ADR-113 — Comparação de médias pessoais entre períodos com coberturas diferentes](../adr/ADR-113.md) |

## Riscos e verificações propostas

| Área | Verificação antes do uso em produção |
|---|---|
| Padrões e preferências | Corrigir evidências, alterar permissões e trocar de workspace durante uma tarefa. Conferir que inferências inválidas e dados privados de terceiros ficam fora das respostas. |
| Controle pessoal | Pausar as sugestões e o aprendizado separadamente. Conferir que pedidos diretos continuam disponíveis e que a retomada preserva bloqueios e exclusões. |
| Importações | Reimportar uma compra já conciliada. Verificar o primeiro registro, a suspensão e a exclusão individual sem duplicar evidências ou alterar saldos. |
| Compras compartilhadas | Verificar escolhas independentes por membro. Sem parte individual confirmada, conferir que a compra fica fora da média monetária sem receber valor zero. |
| Comparações | Avaliar casos com coberturas iguais e diferentes, inclusive com fontes revogadas. Exigir justificativa para comparar e preservar resultados independentes autorizados. |

## Limites e próximos passos

A especificação detalhará os critérios de confiança, prioridade, desempate e comparabilidade, os intervalos de repetição e a persistência das escolhas. Os exemplos numéricos não definem limites de produção. As verificações acima são propostas para a futura implementação.

Aplicar a [revisão aprovada](REVIEW.md) às próximas arquiteturas. A ARQ-08 tratará dos perfis documentais e da recuperação de conteúdo. A ARQ-09 detalhará o processamento em segundo plano, a ARQ-10 as permissões, retenção e exclusão técnica, e a ARQ-11 a apresentação dos controles. As [lacunas](GAPS.md) seguem abertas.

**Aprovação** — Em 27/12/2026, o proprietário aprovou o encerramento conceitual da ARQ-07 e autorizou a abertura da [ARQ-08](ARQ-08-documents.md). A implementação permanece pendente até a conclusão da arquitetura e da especificação.
