# ARQ-07 — Memória e personalização

**Aprovada conceitualmente · 23 de 23 decisões** · v1.29 · 31/12/2026 · [Índice](../INDEX.md)

## Ponto de partida aprovado

A [ARQ-04, seção 9.4](ARQ-04-data.md) estabelece memória estruturada e evolutiva, com origem, escopo e estados como inferida, confirmada, corrigida e descartada. A [FEATURE 26](../features/FEATURE-26.md) prevê aprendizado com correções, adaptação da comunicação e possibilidade de corrigir e excluir memórias. A [ARQ-06](ARQ-06-review.md) foi aprovada conceitualmente em 27/12/2026.

- Conforme as [REV-03 e REV-04](REVIEW.md), Intelligence responde pela memória e pelo contexto. Analytics fornece indicadores e padrões. Identity participa da autorização. As consultas usam os contratos públicos dos domínios. Preferências pessoais pertencem ao usuário. Memórias derivadas de dados financeiros permanecem no contexto autorizado do workspace e dos recursos de origem, inclusive em tarefas de segundo plano.
- A [MD-15](../data-model/15-memorias.md) registra os vínculos entre cada versão da memória e suas fontes em intelligence.memory_sources. Revalidar a autorização antes de usar ou explicar o padrão. A perda de acesso bloqueia imediatamente o uso das inferências dependentes, mesmo antes da reavaliação em segundo plano.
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

O [ADR-092](../adr/ADR-092.md) define os fatores de confiança. Nas duas opções, verificar o acesso atual antes de usar ou explicar o padrão, respeitar descartes e omitir sugestões sem evidência válida.

| Opção | Momento da reavaliação | Consequência |
|---|---|---|
| A · Sob demanda | Recalcular a confiança quando o assistente precisar do padrão. | Evita trabalho para padrões sem uso, mas pode aumentar a espera em consultas frequentes. |
| B · Por mudança e validade | Sinalizar padrões afetados por mudanças e reavaliar quando necessário ou quando a validade expirar. Conferir a situação antes de cada uso. | Pode reduzir cálculos repetidos. Exige rastrear dependências e impedir o uso de resultados desatualizados. |

### Decisão aprovada · [ADR-093](../adr/ADR-093.md)

**Opção B.** Marcar o padrão para revisão quando houver novas evidências relevantes, correções, exclusões ou alteração dos critérios. Reavaliar ao expirar a validade, mesmo sem novos registros. Bloquear imediatamente o uso de evidências e resultados derivados cujo acesso foi revogado. Antes de sugerir, verificar versões, validade e permissões atuais. Se não for possível demonstrar que o padrão continua válido, recalcular com as fontes autorizadas ou omitir a sugestão. Uma reavaliação não reativa padrões descartados nem altera preferências confirmadas.

Por exemplo, se uma compra foi importada em duplicidade e depois corrigida, reavaliar os padrões que usaram essa operação antes da próxima sugestão. Os critérios de validade por tarefa, os prazos e os mecanismos de atualização ficam para especificação.

## ARQ-07.04 — Por quanto tempo uma instrução temporária deve valer?

Uma [escolha pontual](../adr/ADR-077.md) preserva a preferência permanente. A questão é se o usuário pode estender uma orientação de apresentação a vários pedidos na mesma conversa sem alterar o perfil.

| Opção | Duração | Consequência |
|---|---|---|
| A · Somente o pedido | Encerrar toda orientação temporária ao concluir o pedido. | Limita a influência sobre respostas seguintes, mas exige repetir a orientação em cada consulta. |
| B · Pedido ou conversa por escolha explícita | Aplicar ao pedido por padrão. Estender à conversa atual apenas quando o usuário pedir. | Evita repetições. Exige indicar o escopo ativo, permitir revogação e separar conversas e workspaces. |

### Decisão aprovada · [ADR-094](../adr/ADR-094.md)

**Opção B.** Aplicar a orientação ao pedido por padrão. Se o usuário pedir “Nesta conversa, responda de forma resumida”, manter essa orientação de apresentação para os pedidos seguintes do mesmo usuário, conversa e workspace. Permitir consultar e remover a orientação. Uma exceção como “Explique esta resposta em detalhes” vale para o pedido atual. Em outra conversa ou workspace, voltar às preferências aplicáveis. Salvar uma preferência permanente exige escolha explícita.

O alcance aprovado limita-se à apresentação. Cada pedido continua sujeito às permissões atuais, aos [guardrails](../adr/ADR-089.md) e à [validade das referências por pedido](../adr/ADR-068.md). A orientação não transfere escolhas de conta, cartão, autorização ou confirmação financeira entre pedidos. O encerramento técnico e a retenção das conversas permanecem para especificação.

## ARQ-07.05 — Uma preferência pessoal de apresentação pode variar por workspace?

A [ARQ-04](ARQ-04-data.md) atribui as preferências pessoais ao usuário. O [ADR-094](../adr/ADR-094.md) permite uma orientação temporária por conversa. A questão agora é se o usuário pode salvar uma exceção pessoal de apresentação para determinado workspace, válida em conversas futuras.

| Opção | Preferência permanente | Consequência |
|---|---|---|
| A · Padrão pessoal único | Usar o mesmo formato em todos os espaços, com exceções temporárias por pedido ou conversa. | Simplifica a configuração. Pode exigir repetir a orientação em cada nova conversa de um espaço. |
| B · Padrão pessoal com exceções por espaço | Permitir ao usuário salvar um formato próprio para cada workspace, mantendo o padrão geral para os demais. | Evita repetições. Exige indicar qual configuração está ativa e permitir remover a exceção. |

### Decisão aprovada · [ADR-095](../adr/ADR-095.md)

**Opção B.** Permitir exceções pessoais permanentes por workspace. Para cada aspecto da apresentação, aplicar primeiro a instrução do pedido, depois a orientação da conversa, a preferência pessoal salva para o workspace e, por fim, o padrão pessoal geral. Ao salvar uma preferência, esclarecer o alcance quando houver ambiguidade. Remover a exceção local restaura o padrão geral sem afetar os outros membros.

Por exemplo, o usuário pode preferir resumos em geral e pedir “Neste espaço familiar, sempre mostre as despesas em tabela”. Nas próximas conversas desse espaço, apenas ele receberia o formato salvo. Uma instrução para usar texto corrido em uma resposta continuaria valendo só para aquele pedido.

A decisão trata apenas de apresentação. Dados financeiros, padrões derivados, documentos e permissões permanecem sujeitos ao escopo autorizado de origem. A preferência local não concede acesso a recursos nem modifica o padrão dos demais usuários.

## ARQ-07.06 — Os membros podem compartilhar regras de classificação no workspace?

O [ADR-095](../adr/ADR-095.md) mantém a apresentação individual. Esta questão trata de regras que orientam [sugestões de categoria](../features/FEATURE-21.md) para despesas compartilhadas. A [REV-10](REVIEW.md) exige separar regras e personalizações e impedir a publicação automática de dados privados.

| Opção | Alcance | Consequência |
|---|---|---|
| A · Regras individuais | Cada membro salva suas próprias regras no espaço. | Simplifica a privacidade, mas pode exigir que várias pessoas configurem a mesma sugestão. |
| B · Compartilhamento explícito | Manter as regras individuais por padrão e permitir criar uma regra compartilhada mediante autorização específica. | Facilita a consistência entre membros. Exige controlar quem pode publicar, alterar, consultar e desativar regras. |

### Decisão aprovada · [ADR-096](../adr/ADR-096.md)

**Opção B.** Manter regras individuais privadas por padrão. Permitir que um membro autorizado revise e publique somente a condição e a categoria sugerida, usando recursos compartilháveis no workspace. Manter privados o histórico que originou a sugestão, as conversas e as inferências pessoais. Exigir acesso atual à regra e aos recursos envolvidos. Registrar autoria e alterações e permitir desativação.

Por exemplo, no espaço familiar, sugerir “Moradia” para contas de energia. Respeitar a escolha explícita do pedido e preservar as regras individuais. Em caso de conflito sem escolha clara, pedir esclarecimento. Compartilhar uma regra não altera lançamentos existentes nem autoriza aplicação em lote, conforme o [ADR-091](../adr/ADR-091.md).

## ARQ-07.07 — Como tratar conflitos recorrentes entre regras de classificação?

O [ADR-096](../adr/ADR-096.md) exige esclarecer a escolha quando regras aplicáveis divergem. A escolha para o item atual e a preferência para futuras ocorrências do mesmo conflito são decisões separadas.

| Opção | Tratamento | Consequência |
|---|---|---|
| A · Resolver por ocorrência | Pedir a escolha sempre que o conflito reaparecer sem indicação explícita. | Mantém cada decisão restrita ao item, mas pode repetir perguntas em despesas recorrentes. |
| B · Oferecer exceção pessoal | Após esclarecer a categoria, oferecer separadamente a opção de salvar uma preferência para o mesmo conflito no workspace. | Evita repetições, mas exige delimitar a exceção e revalidá-la quando as regras mudarem. |

### Decisão aprovada · [ADR-097](../adr/ADR-097.md)

**Opção B.** Oferecer uma preferência pessoal opcional para o mesmo conflito. Por exemplo, a regra familiar sugere Moradia para a companhia de energia e a pessoal sugere Serviços. Perguntar qual categoria usar nesta conta. Se o usuário escolher Serviços, oferecer salvar essa escolha como sugestão pessoal para futuros conflitos entre essas regras. Sem aceite separado, manter a decisão apenas no lançamento atual.

Vincular a exceção ao usuário, ao workspace e às condições das regras envolvidas. Permitir consultá-la e removê-la. Se uma regra mudar ou perder validade, reavaliar o conflito antes de sugerir. Respeitar sempre a escolha explícita atual. Preservar a regra compartilhada e as sugestões dos demais membros, sem reclassificar lançamentos antigos.

## ARQ-07.08 — Como o usuário poderá consultar e gerenciar as memórias?

A [FEATURE 26](../features/FEATURE-26.md) já prevê corrigir e excluir memórias. A questão é como encontrar e revisar informações que influenciam o assistente, inclusive quando não apareceram nas conversas recentes.

| Opção | Acesso | Consequência |
|---|---|---|
| A · Controles no contexto | Permitir consultar, corrigir e excluir memórias na conversa e nas telas de origem. | Facilita ajustes imediatos, mas exige procurar em vários lugares para revisar o conjunto. |
| B · Central de memórias e controles no contexto | Manter os atalhos e reunir as memórias autorizadas em uma área de consulta e gestão. | Facilita revisar o que está ativo. Exige filtrar fontes, explicações e ações por permissão. |

### Decisão aprovada · [ADR-098](../adr/ADR-098.md)

**Opção B.** Criar a central Minhas Memórias com busca, consulta, correção e exclusão, mantendo os controles na conversa e nas telas de origem. Permitir filtrar por tipo, estado e escopo, distinguindo preferências pessoais globais das vinculadas ao workspace atual. Mostrar o que foi salvo ou inferido, o motivo, a última validação, a validade quando aplicável e as ações disponíveis. Exibir a origem apenas se o acesso continuar autorizado, conforme a [REV-04](REVIEW.md).

A [UX-40](../ux/40-memorias.md) permite excluir juntos apenas padrões pessoais inferidos do próprio usuário no espaço atual. Exigir seleção explícita e prévia do conjunto. Revalidar todas as fontes e versões antes de confirmar. Uma mudança invalida a revisão inteira. Bloquear novas sugestões somente por escolha explícita nos contextos mostrados. Manter fora do lote preferências globais, memórias confirmadas e regras compartilhadas. Uma tarefa iniciada antes da exclusão deve conferir o estado atual antes de entregar sugestões e explicações.

Por exemplo, o usuário poderia localizar e remover uma [preferência de classificação](../adr/ADR-097.md) sem procurar a conversa em que a salvou. Indicar o efeito antes da remoção. Preservar as regras originais, os lançamentos financeiros, os documentos e as preferências de outros membros. A apresentação das telas fica para a ARQ-11 e a política de retenção e exclusão para detalhamento com a ARQ-10.

## ARQ-07.09 — O usuário pode impedir novas sugestões semelhantes após excluir uma memória?

O [ADR-098](../adr/ADR-098.md) permite excluir memórias pessoais. O [ADR-093](../adr/ADR-093.md) impede que uma reavaliação reative um padrão descartado. A questão é como tratar novas evidências independentes que, no futuro, possam sustentar uma sugestão semelhante.

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Excluir apenas a memória | Interromper o uso da memória removida. Permitir novas sugestões com base em evidências posteriores suficientes. | Simplifica a exclusão, mas o usuário pode voltar a receber sugestões que não deseja. |
| B · Oferecer bloqueio adicional | Além da exclusão simples, permitir bloquear sugestões para uma finalidade e um contexto específicos. | Dá controle sobre sugestões futuras. Exige delimitar e permitir remover o bloqueio. |

### Decisão aprovada · [ADR-099](../adr/ADR-099.md)

**Opção B.** Por exemplo, ao excluir um padrão de classificação de supermercado, oferecer separadamente “Não sugerir categorias para este fornecedor neste espaço”. Sem essa escolha, exigir novas evidências posteriores à exclusão conforme o [ADR-092](../adr/ADR-092.md). Em nenhuma opção reutilizar o mesmo histórico para recriar o padrão descartado.

Enquanto o bloqueio estiver ativo, omitir sugestões automáticas no escopo escolhido mesmo com evidências novas. Guardar apenas a configuração necessária para aplicá-lo, sem copiar o conteúdo excluído. Permitir consultá-lo e removê-lo em Minhas Memórias. Remover o bloqueio não restaura a memória excluída. Preservar o lançamento manual e as escolhas dos demais membros.

## ARQ-07.10 — Como atender um pedido pontual durante um bloqueio de sugestões?

Um usuário bloqueou sugestões de categoria para um fornecedor e depois perguntou “Qual categoria você sugere para esta compra?”. O [ADR-099](../adr/ADR-099.md) impede sugestões automáticas. O pedido direto se refere a uma única compra.

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Exigir desbloqueio | Orientar o usuário a remover o bloqueio na central antes de sugerir. | Simplifica a aplicação do bloqueio, mas obriga o usuário a reconfigurá-lo para voltar a evitar sugestões automáticas. |
| B · Atender somente ao pedido explícito | Sugerir apenas para o item solicitado e informar que o bloqueio continua ativo. | Preserva a preferência e exige distinguir um pedido direto de uma simples menção à compra. |

### Decisão aprovada · [ADR-100](../adr/ADR-100.md)

**Opção B.** Aplicar a [escolha explícita atual](../adr/ADR-077.md) somente ao item indicado. Informar que o bloqueio continua ativo. A simples menção de outra compra não autoriza nova sugestão. Usar os dados autorizados do pedido, sem recuperar a memória excluída nem reconstruir o padrão descartado. Se houver ambiguidade, [pedir esclarecimento](../adr/ADR-066.md). Manter a [prévia e a confirmação](../adr/ADR-046.md) para qualquer mudança financeira.

## ARQ-07.11 — Como escolher entre memórias relevantes quando o contexto é limitado?

Depois de aplicar a [matriz de privacidade](../adr/ADR-067.md) e reservar espaço para os dados indispensáveis, pode faltar espaço para todas as memórias opcionais pertinentes. Os [limites da tarefa](../adr/ADR-063.md) continuam valendo. O servidor aplica permissões, bloqueios e escolhas explícitas independentemente do espaço disponível para personalização.

| Opção | Critério | Consequência |
|---|---|---|
| A · Ordem fixa | Usar a mesma ordem de prioridade entre tipos de memória em todas as tarefas. | Facilita a validação, mas uma preferência genérica pode ocupar o espaço de uma mais útil para o pedido. |
| B · Prioridade por tarefa | Definir por tarefa quais memórias opcionais têm prioridade e como resolver empates. | Adapta a seleção à finalidade, mas exige manter e testar critérios para cada tarefa. |

### Decisão aprovada · [ADR-101](../adr/ADR-101.md)

**Opção B.** Definir critérios de prioridade e desempate no perfil versionado de cada tarefa. Por exemplo, ao revisar uma compra, priorizar uma preferência de classificação aplicável ao fornecedor. Ao resumir o mês, priorizar a preferência de apresentação do resumo. Considerar apenas memórias válidas, autorizadas e necessárias à etapa. Omitir personalização opcional quando faltar espaço. Se faltarem dados indispensáveis, seguir o ADR-067 e interromper a chamada.

## ARQ-07.12 — Quando repetir uma sugestão que o usuário ignorou?

O assistente oferece salvar uma preferência de classificação. O usuário segue para outra compra sem responder. O silêncio não confirma a preferência, não descarta o [padrão](../adr/ADR-091.md) e não ativa um [bloqueio pessoal](../adr/ADR-099.md).

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Repetir na próxima oportunidade | Reapresentar a sugestão quando os critérios voltarem a ser atendidos. | Dispensa controlar intervalos, mas pode interromper várias vezes quem registra compras em sequência. |
| B · Aguardar antes de repetir | Adiar a mesma sugestão proativa por um intervalo definido por tipo, para aquele usuário e contexto. | Reduz repetições, mas pode adiar uma dica útil e exige registrar a última exibição. |

### Decisão aprovada · [ADR-102](../adr/ADR-102.md)

**Opção B.** Contar o intervalo definido por tipo a partir da última exibição ao usuário. Durante a espera, omitir apenas a repetição da mesma sugestão opcional no mesmo espaço e contexto. Preservar pedidos diretos, esclarecimentos necessários e confirmações financeiras. Ao final, revalidar permissões, bloqueios e pertinência antes de voltar a sugerir. A duração dos intervalos fica para especificação.

## ARQ-07.13 — Como apresentar várias sugestões opcionais na mesma interação?

Ao concluir um pedido, o assistente identifica duas sugestões pertinentes, como salvar uma preferência de classificação e ajustar o formato do resumo. Ambas atendem aos critérios de confiança e aos [intervalos de repetição](../adr/ADR-102.md). A [prioridade das memórias](../adr/ADR-101.md) trata da seleção de contexto. Aqui a questão é quantas propostas apresentar ao usuário.

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Agrupar | Mostrar juntas as sugestões elegíveis, com ações independentes. | Dá visibilidade imediata às opções, mas pode desviar a atenção da tarefa principal. |
| B · Priorizar uma | Mostrar no máximo uma sugestão proativa opcional por interação, conforme a relevância para o pedido. | Reduz interrupções, mas pode adiar uma sugestão útil. |

### Decisão aprovada · [ADR-103](../adr/ADR-103.md)

**Opção B.** Apresentar no máximo uma sugestão proativa opcional por interação, escolhendo a mais relevante para o pedido entre as elegíveis. Em uma classificação de compra, priorizar a oferta de salvar a preferência para aquele fornecedor. Reavaliar as demais apenas em oportunidades pertinentes, sem iniciar o intervalo das propostas que ficaram ocultas. Preservar pedidos explícitos de várias sugestões, esclarecimentos necessários e confirmações financeiras.

## ARQ-07.14 — O usuário pode pausar as sugestões proativas no workspace atual?

Ao registrar várias compras em sequência, o usuário ainda pode receber uma sugestão diferente a cada interação, mesmo com o [limite por interação](../adr/ADR-103.md) e os [intervalos por sugestão](../adr/ADR-102.md).

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Manter os controles atuais | Aplicar os intervalos, o limite por interação e os bloqueios específicos. | Exige menos configurações, mas o usuário pode continuar recebendo dicas distintas enquanto trabalha. |
| B · Permitir pausa pessoal | Suspender por escolha explícita todas as sugestões proativas opcionais do assistente naquele espaço até o usuário retomá-las. | Evita interrupções em sequência, mas o usuário pode esquecer a pausa e deixar de receber dicas úteis. |

### Decisão aprovada · [ADR-104](../adr/ADR-104.md)

**Opção B.** Permitir que o usuário pause as sugestões proativas opcionais no workspace atual até reativá-las manualmente. Mostrar que a pausa está ativa e oferecer a retomada no mesmo local. Preservar as memórias, os bloqueios específicos, as preferências dos demais membros e os outros espaços. Manter disponíveis pedidos diretos, esclarecimentos necessários, confirmações financeiras e alertas configurados. Na retomada, reavaliar a pertinência das sugestões sem apresentar uma lista acumulada.

## ARQ-07.15 — O usuário pode impedir que novas atividades alimentem padrões pessoais?

A [pausa das sugestões](../adr/ADR-104.md) controla o que o assistente apresenta. Um usuário que registra despesas excepcionais de uma viagem pode querer preservar as dicas baseadas nas preferências existentes e impedir que essas compras influenciem seus hábitos inferidos.

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Manter os controles existentes | Continuar avaliando atividades autorizadas pelos critérios atuais. Permitir revisar e descartar padrões na [central](../adr/ADR-098.md). | Simplifica a gestão das evidências, mas o usuário pode precisar corrigir inferências depois. |
| B · Oferecer controle separado por workspace | Permitir suspender o uso de novas atividades para criar ou reforçar padrões pessoais naquele espaço. | Evita incorporar períodos atípicos, mas exige controlar quais evidências podem ser usadas em reavaliações futuras. |

### Decisão aprovada · [ADR-105](../adr/ADR-105.md)

**Opção B.** Permitir ao usuário suspender o uso de novas atividades para criar ou reforçar padrões pessoais no workspace atual. Excluir as atividades desse período das inferências pessoais futuras, inclusive após a retomada e em tarefas de segundo plano. Preservar os registros financeiros, os cálculos, as análises solicitadas e as preferências salvas explicitamente. Manter as [verificações de validade e acesso](../adr/ADR-093.md) dos padrões existentes. A escolha é independente da pausa das sugestões.

A [UX-18](../ux/18-personalizacao.md) reúne sugestões proativas e aprendizado pessoal no mesmo painel. Mostrar o espaço atual e, para cada controle, estado, efeito e ação independente de pausa ou retomada. Explicar que as atividades abrangidas pela suspensão do aprendizado permanecem excluídas após a retomada.

## ARQ-07.16 — Como tratar compras registradas fora da data de ocorrência?

Uma compra feita durante a suspensão pode ser [importada](../features/FEATURE-17.md) após a retomada. Também é possível registrar durante a suspensão uma compra anterior. A [ARQ-05](ARQ-05-financial.md) distingue a data da compra da data de processamento. A questão aqui é a elegibilidade para aprendizado pessoal.

| Opção | Critério | Consequência |
|---|---|---|
| A · Data da compra | Excluir compras ocorridas durante a suspensão, mesmo se registradas depois. | Preserva o histórico anterior, mas uma compra antiga inserida durante a pausa pode influenciar os padrões. |
| B · Data da compra e primeiro registro | Excluir se a compra ocorreu ou foi registrada pela primeira vez no workspace durante a suspensão. | Cobre os dois casos, mas pode excluir compras habituais de um extrato antigo importado durante a pausa. |

### Decisão aprovada · [ADR-106](../adr/ADR-106.md)

**Opção B.** Excluir a compra do aprendizado pessoal se a ocorrência ou o primeiro registro no workspace cair em um período de suspensão do usuário. Preservar a data do primeiro registro em reprocessamentos. Se faltar informação para determinar a elegibilidade, manter a compra fora do aprendizado até esclarecer as datas. Preservar os valores, as datas financeiras e os relatórios.

## ARQ-07.17 — Qual etapa da importação define o primeiro registro de uma compra?

Uma compra anterior à suspensão aparece na [prévia de importação](../features/FEATURE-17.md) durante a pausa. O usuário confirma o lote após retomar o aprendizado. A escolha da data do primeiro registro muda o resultado do [filtro de suspensão](../adr/ADR-106.md).

| Opção | Data de referência | Consequência |
|---|---|---|
| A · Primeira prévia | Para uma compra posteriormente registrada, usar a data da primeira prévia que a identificou. | Abrange a revisão feita durante a pausa, mas exige vincular versões da prévia ao registro final. |
| B · Primeiro registro efetivo | Usar a data em que a compra confirmada entrou pela primeira vez nos registros financeiros do workspace. | Evita que rascunhos determinem a data, mas uma compra antiga revisada na pausa pode ficar elegível após a retomada. |

### Decisão aprovada · [ADR-107](../adr/ADR-107.md)

**Opção B.** Usar a data do primeiro registro efetivo de cada compra confirmada no workspace. Ignorar linhas rejeitadas ou canceladas. Ao conciliar ou reimportar uma compra já identificada, preservar o primeiro registro original. A prévia isolada não alimenta padrões e uma compra ocorrida durante a pausa continua excluída.

## ARQ-07.18 — O usuário pode excluir uma compra específica do aprendizado pessoal?

Um usuário compra um eletrodoméstico para um familiar. Quer manter a despesa nos relatórios e evitar que ela influencie seus hábitos inferidos, sem [suspender o aprendizado](../adr/ADR-105.md) das demais compras.

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Manter os controles existentes | Permitir suspender o aprendizado por período e revisar padrões na [central](../adr/ADR-098.md). | Simplifica o controle das evidências, mas uma compra isolada pode influenciar vários padrões. |
| B · Permitir exclusão individual | Oferecer a ação pessoal “Não usar esta compra para aprender meus hábitos”. | Preserva o aprendizado das demais compras, mas exige identificar e reavaliar os padrões afetados. |

### Decisão aprovada · [ADR-108](../adr/ADR-108.md)

**Opção B.** Permitir excluir uma compra específica do aprendizado pessoal pelo lançamento. Aplicar a escolha apenas ao usuário e à compra naquele workspace. [Reavaliar os padrões dependentes](../adr/ADR-093.md) e preservar a escolha ao reimportar a mesma compra identificada. Permitir desfazer a exclusão individual sem anular o [filtro de suspensão](../adr/ADR-106.md) ou as permissões vigentes. Manter intactos o lançamento, os saldos, os orçamentos, os relatórios e as preferências dos demais membros.

A [PB-36](../contracts/36-aprendizado.md) permite confirmar juntas exclusões individuais da seleção explícita no mesmo espaço. Bloquear imediatamente o uso direto e indireto das compras pelo aprendizado pessoal, inclusive na entrega de resultados já preparados. Preservar a revisão e a reversão por item.

## ARQ-07.19 — Onde revisar as compras excluídas individualmente do aprendizado?

O [ADR-108](../adr/ADR-108.md) permite desfazer a exclusão no lançamento. Meses depois, o usuário pode querer rever suas escolhas sem lembrar a data ou o fornecedor de cada compra.

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Revisar no lançamento | Consultar e desfazer a escolha ao abrir a compra. | Simplifica a interface, mas exige localizar cada lançamento. |
| B · Revisar também na central | Reunir as exclusões individuais do usuário no workspace atual em [Minhas Memórias](../adr/ADR-098.md), com acesso ao lançamento e reversão por item. | Facilita a revisão, mas exige revalidar o acesso a cada compra na listagem e nas ações. |

### Decisão aprovada · [ADR-109](../adr/ADR-109.md)

**Opção B.** Reunir em Minhas Memórias as exclusões individuais do usuário no workspace atual, com acesso ao lançamento original e reversão por item. Mostrar apenas compras ainda autorizadas, sem revelar itens restritos por meio de filtros ou contagens. Antes da reversão, indicar quando a [suspensão por período](../adr/ADR-106.md) continuará impedindo o uso daquela compra. Manter a mesma escolha disponível no lançamento.

## ARQ-07.20 — Quando uma compra compartilhada pode influenciar hábitos pessoais?

Em um workspace familiar, uma pessoa pode importar o extrato de uma conta conjunta com compras de vários membros. A [permissão de consulta](REVIEW.md) e a autoria da importação, por si sós, não identificam quem consumiu cada item.

| Opção | Critério | Consequência |
|---|---|---|
| A · Usar apenas nas análises do espaço | Manter compras de contas compartilhadas fora das inferências sobre hábitos individuais. | Evita atribuições indevidas, mas deixa de considerar compras que o próprio usuário reconhece como suas. |
| B · Permitir indicação pessoal explícita | Permitir que o usuário indique quais compras compartilhadas podem contribuir para seus próprios hábitos. | Aumenta a cobertura da personalização, mas exige uma escolha adicional e controle de acesso por compra. |

### Decisão aprovada · [ADR-110](../adr/ADR-110.md)

**Opção B.** Na ausência de uma indicação pessoal, manter a compra compartilhada fora das inferências individuais. A escolha é explícita, privada e independente por membro e por compra no workspace atual. Respeitar as [exclusões individuais](../adr/ADR-108.md), os [períodos de suspensão](../adr/ADR-106.md) e os [critérios de confiança](../adr/ADR-092.md). Preservar o lançamento, o rateio financeiro e os relatórios autorizados do espaço.

## ARQ-07.21 — Qual valor de uma compra compartilhada pode orientar hábitos pessoais?

Um membro [incluiu explicitamente](../adr/ADR-110.md) no aprendizado uma compra de R$ 300 feita em conjunto. Essa indicação, por si só, não informa quanto do gasto corresponde a ele.

| Opção | Critério | Consequência |
|---|---|---|
| A · Usar apenas dados não monetários | Considerar, por exemplo, categoria e frequência, sem usar o valor da compra nas inferências pessoais. | Evita atribuições monetárias incorretas, mas perde informação mesmo quando a parte individual é conhecida. |
| B · Usar somente a parte individual confirmada | Considerar o valor pessoal apenas quando houver uma parte individual confirmada e autorizada nos registros financeiros. Na ausência dela, seguir a opção A. | Permite reconhecer padrões de valor, mas exige verificar a origem e reavaliar alterações na divisão. |

### Decisão aprovada · [ADR-111](../adr/ADR-111.md)

**Opção B.** Usar apenas a parte individual confirmada e autorizada. Se o motor financeiro informar uma parte individual confirmada de R$ 120, usar somente esse valor para os padrões monetários do membro. Sem essa informação, considerar apenas dados não monetários autorizados, sem presumir divisão igual ou atribuir o total. Reavaliar os padrões afetados por alterações na divisão. Preservar os R$ 300 no relatório do espaço. A decisão mantém os cálculos no [motor financeiro](ARQ-05-financial.md) e não cria um novo fluxo de rateio.

A [UX-41](../ux/41-gastos-incomuns.md) combina um limite manual por categoria e moeda com comparação histórica opcional, desligada por padrão. Emitir um aviso por compra com os motivos válidos. Sem base comparável, preservar a avaliação manual. Não repetir por parcela ou pagamento de fatura. A comparação respeita a inclusão explícita das compras compartilhadas, a parte individual confirmada, as exclusões de aprendizado e os bloqueios pessoais.

## ARQ-07.22 — Como explicar que um padrão monetário abrange apenas parte das compras?

Um usuário incluiu dez compras compartilhadas no aprendizado pessoal. Todas podem orientar a frequência, mas somente seis têm [parte individual confirmada](../adr/ADR-111.md). Como indicar a diferença ao apresentar uma média pessoal?

| Opção | Apresentação | Consequência |
|---|---|---|
| A · Aviso geral | Informar que a média considera apenas compras com valor individual confirmado. | Mantém a resposta curta, mas deixa o usuário sem saber quantas compras sustentam a média. |
| B · Aviso com contagem | Informar quantas compras contribuíram para a média em relação às compras elegíveis para frequência no mesmo período e contexto. | Facilita interpretar a média, mas exige conferir se as duas contagens são comparáveis e autorizadas. |

### Decisão aprovada · [ADR-112](../adr/ADR-112.md)

**Opção B.** Informar contagens e percentual de cobertura. Por exemplo, “A média considera 6 das 10 compras elegíveis para frequência neste período (60%). As outras 4 não têm valor individual confirmado disponível.” Usar somente contagens autorizadas e comparáveis fornecidas pelos domínios responsáveis. Se não for possível comparar com segurança, usar o aviso geral. Preservar os [critérios de confiança](../adr/ADR-092.md) e omitir o padrão quando faltar evidência suficiente.

## ARQ-07.23 — Como comparar médias pessoais de períodos com coberturas diferentes?

Em janeiro, 9 de 10 compras contribuíram para a média pessoal. Em fevereiro, foram 6 de 10. Uma diferença entre as médias pode refletir quais compras tinham valor individual disponível. O [ADR-112](../adr/ADR-112.md) define como apresentar a cobertura de cada período. O [ADR-085](../adr/ADR-085.md) trata de atualizações do mesmo período.

| Opção | Critério | Consequência |
|---|---|---|
| A · Exibir os períodos separadamente | Sempre que as coberturas diferirem, mostrar apenas as médias válidas e suas respectivas coberturas. | Evita comparações frágeis, mas pode omitir variações úteis mesmo quando as bases são compatíveis. |
| B · Comparar após validação | Apresentar a variação somente se o servidor verificar a comparabilidade das bases e a suficiência das evidências. | Permite comparações úteis, mas exige critérios verificáveis para avaliar o efeito das compras ausentes. |

### Decisão aprovada · [ADR-113](../adr/ADR-113.md)

**Opção B.** Exigir bases comparáveis e evidências suficientes para apresentar a variação. Conferir permissões, período, moeda, filtros, método e composição das compras consideradas. Se a ausência de valores puder distorcer a conclusão e não houver como avaliar o efeito, apresentar os resultados válidos separadamente e explicar a limitação. Quando a comparação for válida, solicitar a variação ao motor financeiro e indicar a cobertura de cada período. Evitar inferir mudança de hábito apenas pela diferença entre duas médias.

## Encerramento aprovado

A [revisão das 23 decisões](ARQ-07-review.md) reúne as decisões aprovadas, os riscos e as verificações propostas. Em 27/12/2026, o proprietário aprovou o encerramento conceitual e autorizou a abertura da [ARQ-08](ARQ-08-documents.md). A implementação aguarda a conclusão da arquitetura e da especificação.
