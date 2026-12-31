# FEATURE 26 — PERSONALIZAÇÃO E APRENDIZADO CONTÍNUO

**V1.0 · escopo funcional aprovado** · v1.32 · 31/12/2026 · [Índice](../INDEX.md)

A [UX-40](../ux/40-memorias.md) permite excluir juntos apenas padrões pessoais inferidos do próprio usuário no espaço atual. Exigir seleção explícita e prévia do conjunto. Revalidar todas as fontes e versões antes de confirmar. Uma mudança invalida a revisão inteira. Bloquear novas sugestões somente por escolha explícita nos contextos mostrados. Preservar as ações individuais e as exclusões de compras da [PB-36](../contracts/36-aprendizado.md).

A [UX-18](../ux/18-personalizacao.md) reúne sugestões proativas e aprendizado pessoal no mesmo painel. Mostrar o espaço atual e, para cada controle, estado, efeito e ação independente de pausa ou retomada. Explicar que as atividades abrangidas pela suspensão do aprendizado permanecem excluídas após a retomada.

**Aprendizado pessoal · [PB-36](../contracts/36-aprendizado.md).** Exibir a seleção exata antes da confirmação conjunta. A escolha afeta somente o solicitante no espaço atual. Desfazer por compra, respeitando suspensões e a autorização pessoal para compras compartilhadas.

DIFERENCIAL INTELIGENTE CONFIRMADO.

- Construção progressiva de perfil. A [MD-15](../data-model/15-memorias.md) registra os vínculos entre cada versão da memória e suas fontes em intelligence.memory_sources. Revalidar a autorização antes de usar ou explicar o padrão. A perda de acesso bloqueia imediatamente o uso das inferências dependentes, mesmo antes da reavaliação em segundo plano.
- Preferências. Uma [escolha diferente no pedido atual](../adr/ADR-077.md) preserva a preferência salva, salvo solicitação explícita de mudança.
- O [destaque do cartão preferido](../adr/ADR-078.md) exige preferência explícita e acesso à memória e ao cartão no workspace atual.
- Hábitos.
- Prioridades.
- Objetivos.
- Histórico de decisões.
- Recomendações aceitas ou rejeitadas.
- Aprendizado com correções.
- Adaptação da comunicação.
- [Minhas Memórias](../adr/ADR-098.md) com pesquisa, filtros por categoria, estado e escopo, consulta de origem autorizada, validade, correção e exclusão.

O sistema deverá aprender continuamente com cada usuário.

Não queremos uma inteligência genérica ou estática.

O [ADR-091](../adr/ADR-091.md) permite sugestões explicáveis e descartáveis de baixo impacto. Aceitar uma sugestão para um item mantém a escolha restrita a ele. Salvar uma regra permanente exige autorização explícita separada. O [ADR-092](../adr/ADR-092.md) define os critérios de confiança por tarefa. O [ADR-093](../adr/ADR-093.md) exige reavaliar padrões afetados por mudanças ou vencimento. O [ADR-094](../adr/ADR-094.md) permite estender orientações de apresentação à conversa por solicitação explícita. O [ADR-095](../adr/ADR-095.md) permite um padrão pessoal global com exceções de apresentação por workspace. O [ADR-096](../adr/ADR-096.md) permite compartilhar regras de classificação mediante publicação explícita. O [ADR-097](../adr/ADR-097.md) permite salvar uma preferência pessoal para o mesmo conflito mediante aceite separado. O [ADR-098](../adr/ADR-098.md) reúne a gestão das memórias na central e nos controles contextuais. O [ADR-099](../adr/ADR-099.md) permite bloquear sugestões automáticas por finalidade e contexto ao excluir uma memória. Remover o bloqueio em Minhas Memórias preserva a exclusão. O [ADR-100](../adr/ADR-100.md) permite atender ao pedido explícito para um item e exige informar que o bloqueio continua ativo. O [ADR-101](../adr/ADR-101.md) define prioridade e desempate por tarefa para as memórias opcionais que couberem após reservar espaço para os dados indispensáveis. O [ADR-102](../adr/ADR-102.md) exige aguardar um intervalo por tipo antes de repetir a mesma sugestão ignorada pelo usuário no mesmo workspace e contexto. O [ADR-103](../adr/ADR-103.md) limita a apresentação a uma sugestão proativa opcional por interação, sem iniciar intervalos para propostas ocultas. O [ADR-104](../adr/ADR-104.md) permite pausar sugestões proativas por usuário e workspace até a retomada manual, sem acumular propostas. O [ADR-105](../adr/ADR-105.md) permite suspender o aprendizado pessoal por workspace independentemente das sugestões. As atividades do período continuam excluídas das inferências após a retomada. O [ADR-106](../adr/ADR-106.md) exclui a compra do aprendizado se a ocorrência ou o primeiro registro no workspace cair na suspensão. O [ADR-107](../adr/ADR-107.md) usa o primeiro registro efetivo de cada compra importada e preserva essa data na conciliação e na reimportação. O [ADR-108](../adr/ADR-108.md) permite excluir uma compra do aprendizado pessoal, reavaliar os padrões afetados e desfazer a escolha. O [ADR-109](../adr/ADR-109.md) permite revisar essas exclusões em Minhas Memórias e no lançamento, com aviso sobre restrições que permanecerão após a reversão. O [ADR-110](../adr/ADR-110.md) exige uma escolha explícita e privada de cada membro para incluir uma compra compartilhada no próprio aprendizado. O [ADR-111](../adr/ADR-111.md) restringe o uso monetário à parte individual confirmada e autorizada. Sem ela, somente dados não monetários podem orientar hábitos pessoais. O [ADR-112](../adr/ADR-112.md) exige explicar a cobertura das médias pessoais com contagens e percentual quando as bases forem autorizadas e comparáveis. O [ADR-113](../adr/ADR-113.md) condiciona a variação entre médias pessoais à comparabilidade das bases e à suficiência das evidências. O proprietário aprovou a [revisão das 23 decisões da ARQ-07](../architecture/ARQ-07-review.md).

[Catálogo](INDEX.md)
