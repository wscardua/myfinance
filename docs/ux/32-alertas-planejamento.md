# UX-32 — Alertas de orçamento, metas e projetos

**Pendente de aprovação** · v1.0 · 31/12/2026 · [Etapa 9](INDEX.md)

## Decisão de produto

Quando avisar que o planejamento pode sair do previsto? A [FEATURE 24](../features/FEATURE-24.md) inclui orçamento comprometido e desvios de metas e projetos. As duas alternativas mantêm os avisos de desvios confirmados. A decisão reúne os três fluxos para o usuário controlar a frequência dos avisos.

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Desvio confirmado | Avisar quando os fatos registrados indicarem o desvio. Manter a previsão na consulta do planejamento. | Menos notificações. Pode haver pouco tempo para reagir. |
| B · Previsão e confirmação | Oferecer aviso antecipado opcional por tipo, inicialmente desligado. Se o desvio se confirmar, atualizar o mesmo alerta com a mudança de situação. | Permite agir antes do prazo. Uma previsão pode mudar sem que o desvio se concretize. |

**Recomendação para validação · opção B.** Separar “Risco previsto” de “Desvio confirmado” no texto e nos valores. A preferência do usuário vale por espaço. Manter os canais e a privacidade da [UX-21](21-alertas.md). O aviso não altera limites, reservas ou compromissos.

## Condições propostas

| Fluxo | Risco previsto, se habilitado | Desvio confirmado |
|---|---|---|
| [Orçamento](../features/FEATURE-12.md) | O cenário provável aponta despesa acima do limite efetivo da categoria até o fim do período. | A despesa reconhecida ultrapassou o limite efetivo. |
| [Meta](../features/FEATURE-14.md) | O cenário provável indica valor inferior ao alvo na data da meta. | O prazo terminou com valor confirmado inferior ao alvo. |
| [Projeto](../features/FEATURE-15.md) | O custo provável supera o orçamento aprovado do projeto. | O custo realizado superou o orçamento aprovado. |

Planning fornece a comparação autorizada com base nas regras do motor financeiro. Respeitar a moeda, o período e a versão do plano. Não contar compromissos liquidados duas vezes, misturar simulações ou projetar valores ausentes como zero. Se faltar uma projeção válida, continuar verificando os fatos disponíveis. Sem alvo ou limite definido, não inferir um.

Automation revalida acesso ao espaço e ao recurso antes da avaliação e da entrega. Reavaliar após mudanças relevantes e na passagem de prazo no fuso financeiro do espaço. Manter uma ocorrência por destinatário, recurso, condição e período enquanto o desvio persistir. Uma mudança de previsto para confirmado gera nova revisão pela [PB-37](../contracts/37-alertas.md), mesmo se o aviso anterior já tiver sido lido. Encerrar ao normalizar. Dados ausentes não comprovam normalização. Manter independente o alerta de saldo projetado da [RN-04.01](../business-rules/04-documentos-automacoes.md).

## Exemplo fictício

Uma categoria tem limite de R$ 1.000, despesas reconhecidas de R$ 850 e previsão total de R$ 1.080. Com a opção B habilitada, mostrar risco de excesso de R$ 80. Se o realizado chegar a R$ 1.020, atualizar para excesso confirmado de R$ 20. Se o usuário tiver desativado os avisos antecipados, exibir apenas o excesso confirmado.
