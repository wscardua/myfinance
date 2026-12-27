# ARQ-07 — Memória e personalização

**Em análise · ARQ-07.01 e ARQ-07.02 aprovadas · ARQ-07.03 pendente** · v1.2 · 27/12/2026 · [Índice](../INDEX.md)

## Ponto de partida aprovado

A [ARQ-04, seção 9.4](ARQ-04-data.md) estabelece memória estruturada e evolutiva, com origem, escopo e estados como inferida, confirmada, corrigida e descartada. A [FEATURE 26](../features/FEATURE-26.md) prevê aprendizado com correções, adaptação da comunicação e possibilidade de corrigir e excluir memórias. A [ARQ-06](ARQ-06-review.md) foi aprovada conceitualmente em 27/12/2026.

- Conforme as [REV-03 e REV-04](REVIEW.md), Intelligence responde pela memória e pelo contexto. Analytics fornece indicadores e padrões. Identity participa da autorização. As consultas usam os contratos públicos dos domínios. Preferências pessoais pertencem ao usuário. Memórias derivadas de dados financeiros permanecem no contexto autorizado do workspace e dos recursos de origem, inclusive em tarefas de segundo plano.
- Selecionar apenas o contexto necessário conforme a [matriz de privacidade](../adr/ADR-067.md). O histórico de conversa isolado não sustenta a memória financeira. Consultar o motor para obter dados e cálculos financeiros. Uma alteração financeira proposta pela IA exige [prévia e confirmação explícita](../adr/ADR-046.md).
- A [escolha explícita atual](../adr/ADR-077.md) prevalece sobre a preferência salva sem substituí-la. A frequência de uso é insuficiente para [destacar um cartão como preferido](../adr/ADR-078.md). Respostas temporárias da [configuração inicial](../adr/ADR-088.md) e [votos sobre respostas](../adr/ADR-090.md) não criam preferências permanentes automaticamente.

## ARQ-07.01 — Quando um padrão inferido pode orientar uma sugestão?

A [classificação inteligente](../features/FEATURE-21.md) prevê níveis de confiança e revisão de incertezas. A [análise comportamental](../features/FEATURE-23.md) identifica padrões. A questão é quando o assistente pode usar uma inferência em pedidos futuros, antes que o usuário a confirme como regra.

| Opção | Uso da inferência | Consequência |
|---|---|---|
| A · Confirmar antes de usar | Pedir autorização para adotar o padrão antes de personalizar sugestões futuras com ele. | Dá controle prévio sobre cada padrão, mas pode gerar perguntas repetidas. |
| B · Permitir sugestões de baixo impacto | Com evidência suficiente, apresentar uma sugestão identificada e descartável. Exigir escolha explícita para salvar uma preferência ou regra permanente. | Reduz interrupções, mas uma inferência equivocada pode influenciar o usuário. Exige explicar a origem e aceitar correções. |

### Decisão aprovada · [ADR-091](../adr/ADR-091.md)

**Opção B.** Permitir sugestões de baixo impacto com base em padrões inferidos. Separar o uso de um padrão para sugerir, a decisão sobre o item atual e a criação de uma regra permanente. Antes de sugerir, verificar se a evidência permanece válida, se atende ao critério de confiança da tarefa e se o usuário conserva acesso ao workspace e aos recursos de origem. Omitir a sugestão se a evidência for insuficiente ou conflitante. O usuário deve poder consultar o motivo, corrigir ou descartar o padrão.

Por exemplo, se o usuário costuma classificar compras de um mercado como alimentação, oferecer essa categoria para uma nova compra. Se a compra for de material de limpeza, permitir escolher outra categoria apenas para esse lançamento. Salvar uma regra para compras futuras requer uma decisão separada. A sugestão não altera o lançamento nem autoriza aplicar a categoria em lote.

### Verificações propostas

- Conferir que aceitar uma sugestão para uma compra não cria uma regra permanente.
- Rejeitar uma sugestão e descartar o padrão. Verificar que a mesma inferência descartada não volta a orientar sugestões.
- Mudar de workspace ou revogar acesso ao recurso de origem. Verificar que o padrão financeiro e sua justificativa não aparecem fora do contexto autorizado.

## ARQ-07.02 — Como avaliar se há evidência suficiente para sugerir?

O [ADR-091](../adr/ADR-091.md) exige confiança suficiente para a tarefa. A comparação abaixo considera apenas evidências válidas e autorizadas. Permanecem os bloqueios para padrões descartados ou conflitantes.

| Opção | Critério | Consequência |
|---|---|---|
| A · Frequência e volume | Exigir um número mínimo de observações distintas e uma proporção mínima de escolhas coincidentes. | É simples de explicar, mas um histórico antigo pode dominar o resultado mesmo após uma mudança de hábito. |
| B · Múltiplos critérios por tarefa | Combinar volume, consistência, atualidade, qualidade da origem e correções do usuário. | Permite reagir a mudanças e distinguir evidências independentes. Exige critérios versionados e testes por tarefa. |

### Decisão aprovada · [ADR-092](../adr/ADR-092.md)

**Opção B.** Aplicar critérios verificáveis e versionados por tipo de sugestão, combinando frequência, consistência, atualidade, volume, correções, contexto e qualidade da origem. Deduplicar evidências da mesma operação e distinguir escolhas do usuário de previsões do próprio sistema. Uma sugestão exibida sem resposta não conta como confirmação. Se os dados recentes divergirem do padrão histórico, suspender a sugestão para o contexto incerto e permitir escolha manual.

Por exemplo, um supermercado pode aparecer em muitos lançamentos antigos de alimentação. Se as compras recentes alternarem entre alimentação e limpeza, o nome do estabelecimento pode ser insuficiente para sugerir uma categoria. Uma exceção pontual, por si só, não cria uma nova regra.

Os mínimos e as janelas de tempo ficam para especificação e validação com casos representativos. A confiança não concede permissão para gravar preferências nem executar operações financeiras.

### Verificações propostas

- Importar a mesma compra por duas fontes e conferir que a duplicidade não aumenta a confiança.
- Repetir uma sugestão ignorada e verificar que o sistema não reforça a própria previsão.
- Comparar um padrão estável com um histórico recente conflitante e verificar se a explicação corresponde aos critérios aplicados.

## ARQ-07.03 — Quando reavaliar um padrão inferido?

**Pendente de aprovação.** O [ADR-092](../adr/ADR-092.md) define os fatores de confiança. Falta decidir quando recalculá-los. Nas duas opções, verificar o acesso atual antes de usar ou explicar o padrão, respeitar descartes e omitir sugestões sem evidência válida.

| Opção | Momento da reavaliação | Consequência |
|---|---|---|
| A · Sob demanda | Recalcular a confiança quando o assistente precisar do padrão. | Evita trabalho para padrões sem uso, mas pode aumentar a espera em consultas frequentes. |
| B · Por mudança e validade | Sinalizar padrões afetados por mudanças e reavaliar quando necessário ou quando a validade expirar. Conferir a situação antes de cada uso. | Pode reduzir cálculos repetidos. Exige rastrear dependências e impedir o uso de resultados desatualizados. |

### Recomendação para validação

**Opção B.** Marcar o padrão para revisão quando houver novas evidências relevantes, correções, exclusões ou alteração dos critérios. Considerar também a passagem do tempo, mesmo sem novos registros. Antes de sugerir, verificar versões, validade e permissões atuais. Se não for possível demonstrar que o padrão continua válido, recalcular com as fontes autorizadas ou omitir a sugestão. Uma reavaliação não reativa padrões descartados nem altera preferências confirmadas.

Por exemplo, se uma compra foi importada em duplicidade e depois corrigida, reavaliar os padrões que usaram essa operação antes da próxima sugestão. Os critérios de validade por tarefa, os prazos e os mecanismos de atualização ficam para especificação.

## Pauta proposta para as próximas decisões

- Separação entre contexto temporário, memória persistente e registros oficiais dos domínios.
- Resolução de conflitos entre padrões, preferências e correções.
- Visibilidade individual e compartilhada, correção, exclusão e tratamento de dados derivados.
- Seleção de contexto por tarefa, personalização proativa e limites de consumo.

As regras detalhadas, os limites numéricos e a forma de persistência ainda dependem de especificação. A abertura desta arquitetura não autoriza implementar software.
