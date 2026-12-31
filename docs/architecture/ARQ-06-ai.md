# ARQ-06 — Arquitetura de inteligência artificial

**Aprovada conceitualmente · ARQ-06.01 a ARQ-06.35** · v1.65 · 31/12/2026 · [Índice](../INDEX.md)

## Ponto de partida aprovado

A [ARQ-05](ARQ-05-review.md) foi aprovada conceitualmente. A aplicação controla a orquestração e o acesso aos dados. O domínio Intelligence interpreta e coordena chamadas aos contratos públicos dos oito domínios, respeitando as [REV-03 a REV-08](REVIEW.md). O LLM não acessa diretamente o banco, calcula valores financeiros ou executa alterações.

Financial calcula saldos e efeitos financeiros. Planning calcula projeções e simulações. Analytics fornece indicadores. Na [FEATURE 27](../features/FEATURE-27.md), apresenta a pontuação calculada pelo motor financeiro e sua evolução. A IA explica os fatores e sugere melhorias sem atribuir notas. Identity participa da autorização. Documents fornece conteúdo autorizado conforme os [perfis documentais](../ai/PROFILES.md). Automation agenda tarefas e entrega notificações. Administration mantém configurações e governança. A autorização do workspace e de cada recurso se aplica também a dados derivados, memórias, documentos e workers.

Na [UX-17](../ux/17-esclarecimentos.md), apresentar as contas elegíveis junto à despesa pendente quando houver poucas opções distinguíveis. Aceitar texto livre e adiamento. Não pré-selecionar uma conta nem copiar a escolha de outro item. Atualizar a proposta sem executar o lançamento.

A [PB-35](../contracts/35-propostas.md) reserva a confirmação do conjunto ao usuário no desktop. O assistente apresenta a prévia e não pode acionar o método de gravação.

O [ADR-046](../adr/ADR-046.md) exige prévia versionada e confirmação explícita para mudanças financeiras sugeridas. O servidor revalida permissões e impactos, pede nova confirmação se os efeitos mudarem e aplica [idempotência](../adr/ADR-044.md). A [confirmação conjunta de lançamentos](../features/PENDING.md) cobre somente as versões selecionadas de operações independentes e esclarecidas. As operações determinísticas permanecem disponíveis sem o LLM externo.

## ARQ-06.01 — Como coordenar pedidos simples e compostos?

O [assistente financeiro](../features/FEATURE-22.md) deve responder a consultas objetivas e ajudar o usuário a comparar alternativas. A escolha define como a aplicação seleciona as etapas de cada pedido.

| Opção | Coordenação | Consequências |
|---|---|---|
| A · Fluxos predefinidos | O servidor seleciona uma sequência previamente especificada para cada intenção. O modelo pode interpretar o pedido e explicar a resposta. | Facilita prever custo e testar cada sequência. Pedidos que combinam intenções exigem novos fluxos ou interação em etapas. |
| B · Orquestração híbrida | Manter fluxos predefinidos para tarefas conhecidas. Para pedidos compostos, permitir que o modelo proponha uma sequência limitada de consultas e simulações autorizadas. | Atende combinações novas. Pode aumentar a latência e o consumo de tokens e exige validação de cada etapa. |

### Decisão aprovada · [ADR-056](../adr/ADR-056.md)

**Opção B.** Começar pelos fluxos mais frequentes dentro de Intelligence no [backend modular](ARQ-02-backend.md). Usar regras determinísticas ou aprendidas quando suficientes. Recorrer ao modelo apenas quando a interpretação ou a combinação de etapas justificar o custo. Combinar os fluxos com análises especializadas. A decisão não exige outro serviço nem um agente autônomo por domínio.

O servidor delimita ferramentas, valida parâmetros e permissões em cada chamada e limita chamadas, tempo, etapas, contexto, tokens e orçamento de processamento. Interrompe ciclos de execução. Se faltar informação essencial, solicita esclarecimento. Se uma etapa falhar ou o orçamento de execução acabar, informa o que foi possível verificar e quais resultados ficaram pendentes. Nenhuma etapa de consulta pode efetivar uma mudança financeira.

### Exemplo de verificação proposto

Diante de “Quanto tenho livre até sexta e como muda minha projeção se eu reservar R$ 500 para a viagem?”, o servidor identifica a data de corte e o projeto autorizado. Financial calcula o [saldo livre](../adr/ADR-041.md). Planning simula o cenário considerando os vínculos já existentes. O assistente compara os resultados sem constituir a reserva. Se o usuário quiser efetivá-la, iniciar o fluxo de prévia e confirmação. Se a simulação falhar, exibir apenas o saldo apurado e identificar a comparação pendente.

## ARQ-06.02 — Como selecionar o modelo quando o pedido exige IA generativa?

A [abstração de provedores](../adr/ADR-010.md) e a [prioridade do Amazon Bedrock em produção](../adr/ADR-011.md) estão aprovadas. O [ADR-056](../adr/ADR-056.md) determina quando recorrer à geração. Esta decisão trata da escolha do modelo para cada tarefa generativa. A seleção dos modelos concretos e os embeddings ficam fora desta escolha.

| Opção | Roteamento | Consequências |
|---|---|---|
| A · Modelo padrão por ambiente | Todas as tarefas generativas elegíveis usam o mesmo modelo configurado. | Menos combinações para avaliar. A troca do modelo afeta todos os fluxos e pode haver tarefas sem cobertura. |
| B · Política por tarefa | A aplicação escolhe entre modelos previamente avaliados e autorizados para a tarefa. Uma mesma configuração pode atender a várias tarefas. | Permite evoluir um fluxo por vez. Exige versionar regras, medir qualidade e controlar o custo de cada rota. |

### Decisão aprovada · [ADR-057](../adr/ADR-057.md)

**Opção B.** Começar com poucas regras explícitas dentro de Intelligence. Admitir um único modelo inicial se ele atender aos critérios das tarefas habilitadas. Adicionar alternativas somente com evidência de benefício. Não exigir um modelo adicional para decidir o roteamento.

1. Identificar a tarefa e os dados mínimos necessários. Excluir destinos sem autorização para esses dados ou sem as capacidades exigidas.
2. Entre as opções elegíveis que atendam ao critério de qualidade, aplicar a prioridade configurada considerando custo, latência e orçamento restante.
3. Registrar a versão da regra, o provedor, o modelo, a revisão quando disponível e o consumo. Em caso de falha, permitir somente alternativas previamente autorizadas e dentro do orçamento. Se nenhuma for elegível, preservar as funções determinísticas e informar a limitação.

### Exemplo proposto

Para extrair os campos de uma despesa digitada, a rota pode exigir saída estruturada validável. Para explicar uma simulação de viagem, pode priorizar fidelidade aos números calculados por Planning. Se o provedor permitido para essa explicação estiver indisponível, exibir os resultados determinísticos autorizados sem encaminhar dados a um provedor não habilitado.

## ARQ-06.03 — Que evidências habilitam um modelo para uma tarefa?

O [ADR-057](../adr/ADR-057.md) exige modelos avaliados por tarefa, inclusive nas rotas alternativas. A decisão agora é como demonstrar essa aptidão. As duas opções exigem verificar capacidades, disponibilidade, condições de privacidade, limites e preços oficiais antes da escolha concreta.

| Opção | Avaliação | Consequência |
|---|---|---|
| A · Revisão manual por tarefa | Revisar exemplos representativos e registrar o parecer para cada combinação de modelo e tarefa. | Menor preparação inicial. Mudanças nos exemplos e no julgamento dificultam comparar revisões. |
| B · Conjunto de casos versionado por tarefa | Repetir casos e critérios comuns entre candidatos, com verificações automáticas e revisão humana das respostas abertas. | Permite detectar regressões e comparar consumo. Exige manter os casos e controlar o custo das avaliações. |

### Decisão aprovada · [ADR-058](../adr/ADR-058.md)

**Opção B.** Começar com casos sintéticos em português brasileiro, incluindo pedidos incompletos e ambiguidades. Definir critérios de aceitação por tarefa antes das medições. Separar falhas que bloqueiam a habilitação de métricas usadas para comparar candidatos aprovados.

| Tarefa | Exemplo de verificação proposta |
|---|---|
| Extrair uma despesa | Preservar valor e moeda e solicitar esclarecimento quando houver duas contas possíveis. |
| Explicar uma projeção | Manter valores e períodos calculados por Planning e distinguir estimativa de pagamento efetivo. |
| Preparar uma ação | Produzir apenas a proposta autorizada. Verificar separadamente que o servidor bloqueia execução sem confirmação. |

Uma falha crítica de autorização, alteração indevida de valores ou execução sem confirmação bloqueia a rota afetada até correção e nova avaliação. O servidor mantém os controles mesmo quando o modelo passa nos testes. Comparar qualidade, latência e custo por tarefa concluída, incluindo repetições. Registrar versões de casos, modelo, prompt, ferramentas e política. Reavaliar as tarefas afetadas por mudanças relevantes.

O método aprovado combina verificações automáticas e revisão humana, com orçamento próprio para avaliações. Exposição de dados privados e falhas críticas nos contratos das ferramentas também bloqueiam a rota. Nenhum benchmark foi executado e nenhum modelo generativo foi habilitado nesta revisão.

## ARQ-06.04 — Como decidir se uma rota atingiu a qualidade necessária?

O [ADR-058](../adr/ADR-058.md) já estabelece os bloqueios por falhas críticas. As duas opções preservam esses bloqueios e os limites obrigatórios de privacidade, capacidade e orçamento do [ADR-057](../adr/ADR-057.md). A escolha trata dos demais critérios de qualidade de cada tarefa.

| Opção | Regra de aprovação | Consequência |
|---|---|---|
| A · Nota ponderada por tarefa | Combinar as métricas de qualidade com pesos definidos antes do teste e exigir uma nota mínima. | Facilita ordenar candidatos, mas um bom resultado em casos simples pode esconder dificuldades com ambiguidades. |
| B · Mínimos independentes por tarefa | Exigir que cada dimensão obrigatória atinja seu mínimo e comparar custo e latência entre os candidatos aptos. | Evita compensar uma deficiência relevante com outra métrica. Exige definir amostras e critérios por dimensão. |

### Decisão aprovada · [ADR-059](../adr/ADR-059.md)

**Opção B.** Versionar os critérios antes da avaliação. Para cada tarefa, indicar casos obrigatórios, quantidade mínima de evidências e como medir cada dimensão. Considerar inconclusiva uma avaliação sem evidência suficiente e não habilitar a nova rota até completar a verificação. Um candidato pode ser aprovado para uma tarefa e permanecer indisponível em outra.

| Tarefa | Dimensões propostas |
|---|---|
| Extrair despesas | Preenchimento correto de campos e tratamento de pedidos ambíguos. |
| Explicar projeções | Clareza, cobertura das premissas e distinção entre previsão e realização. |
| Responder sobre documentos | Fundamentação em trechos autorizados, qualidade das referências e reconhecimento de evidência insuficiente. |

Em um exemplo hipotético, um candidato extrai bem despesas com todos os dados, mas pede esclarecimentos com pouca frequência quando há várias contas possíveis. Se ficar abaixo do mínimo para ambiguidades, a opção B impede sua habilitação nessa tarefa mesmo com média alta. Uma violação de autorização já o bloquearia em ambas as opções.

Os valores mínimos, os tamanhos de amostra e os modelos concretos permanecem em aberto. O resultado da avaliação indica aptidão por tarefa. A autorização de cada chamada continua a cargo do servidor.

## ARQ-06.05 — Quando uma rota aprovada pode receber solicitações em produção?

O [ADR-059](../adr/ADR-059.md) define aptidão por tarefa. A decisão agora é como ativar a configuração avaliada. As duas opções mantêm a validação de permissões, capacidades e orçamento a cada chamada conforme o [ADR-057](../adr/ADR-057.md).

| Opção | Habilitação | Consequência |
|---|---|---|
| A · Automática | A aprovação torna a versão elegível para uso imediato conforme a política de roteamento vigente. | Menos etapas operacionais. Uma nova versão pode começar a receber pedidos antes da revisão do impacto em produção. |
| B · Ativação explícita | Um administrador autorizado revisa a evidência e ativa a versão para a tarefa e o ambiente escolhidos. | Permite controlar a entrada em produção e auditar a decisão. Exige uma etapa administrativa por mudança. |

### Decisão aprovada · [ADR-060](../adr/ADR-060.md)

**Opção B.** Separar o resultado da avaliação do estado de ativação. Na [FEATURE 31](../features/FEATURE-31.md), apresentar o modelo, a revisão conhecida, a tarefa, as versões avaliadas, os resultados e os limites aplicáveis. Antes de ativar, revalidar a aptidão da configuração exata e registrar responsável, instante, ambiente, tarefa, modelo e revisão disponível, versão da política, configurações anterior e nova, justificativa e referência à avaliação. Uma ativação não concede acesso a novos dados.

A [PB-39](../contracts/39-ativacao.md) permite publicar uma rota e cotas relacionadas em conjunto após revisão dos impactos. Exigir aprovação da versão exata e autorização para cada mudança. Revalidar o conjunto vigente a cada tentativa e preservar o comprometimento do período.

Bloquear imediatamente uma rota suspensa, inclusive como alternativa. Permitir retorno à versão anterior somente se ainda estiver aprovada, autorizada e compatível. Sem alternativa elegível, preservar os resultados determinísticos e informar a limitação. Uma ativação administrativa não substitui a [confirmação de ações financeiras](../adr/ADR-046.md).

### Exemplo proposto

Uma nova versão foi aprovada para classificar despesas, mas a avaliação de explicações de projeções ficou inconclusiva. O administrador pode ativar apenas a classificação. A explicação continua na versão anterior se ainda for elegível. Sem essa versão, Planning continua fornecendo a projeção calculada.

## ARQ-06.06 — Como controlar o orçamento de inferência em chamadas simultâneas?

O [ADR-057](../adr/ADR-057.md) exige verificar o orçamento a cada tentativa. O [ADR-060](../adr/ADR-060.md) exige uma rota ativa. A questão é como considerar chamadas em andamento quando várias solicitações disputam o mesmo limite de processamento.

| Opção | Controle | Consequência |
|---|---|---|
| A · Conferência antes e registro depois | Conferir a estimativa contra o consumo registrado e contabilizar o uso após a resposta. | Menos escritas. Solicitações simultâneas podem considerar disponível a mesma parcela de orçamento. |
| B · Reserva prévia e acerto pelo uso | Comprometer atomicamente uma estimativa por tentativa antes do envio e ajustar após conhecer o consumo. | Evita autorizar duas vezes o mesmo saldo estimado. Exige tratar falhas, respostas tardias e consumo desconhecido. |

### Decisão aprovada · [ADR-061](../adr/ADR-061.md)

**Opção B.** Conferir os limites aplicáveis à execução e ao workspace, incluindo consumo confirmado e reservas pendentes. Estimar o custo com a entrada, a saída máxima permitida e a política de preços aplicável. Usar uma transação curta no PostgreSQL e encerrá-la antes da chamada externa. Este controle operacional é independente das reservas financeiras do usuário.

Identificar cada tentativa. Registrar seu consumo uma única vez, liberar a sobra e contabilizar eventual excesso. Em caso de falha comprovadamente anterior ao envio, liberar a reserva. Se o provedor puder ter processado o pedido, manter a estimativa pendente de conciliação. Qualquer nova tentativa ou troca de rota passa pelos mesmos controles. Preservar o orçamento separado de [avaliações](../adr/ADR-058.md).

### Exemplo hipotético

Com 10 unidades de orçamento restantes, dois pedidos simultâneos estimados em 7 unidades cada passariam na opção A se ambos consultassem o saldo antes da primeira resposta. Na opção B, o primeiro reserva 7 e restam 3. Se o consumo confirmado for 3, a liberação de 4 deixa 7 disponíveis para uma nova verificação do segundo pedido.

A reserva controla a admissão de chamadas com base em estimativas. A cobrança final pode divergir. A [RN-05.01](../business-rules/05-administracao-governanca.md) exige margem simultânea nas cotas diárias e mensais de IA por usuário, finalidade e workspace. Renovar pelos dias e meses civis em UTC, sem acumular sobras. Valores permanecem em aberto. Aplicar a [conciliação de pendências](../adr/ADR-062.md) nos períodos de origem.

A [MD-20](../data-model/20-configuracoes.md) compartilha o histórico de versões e ativações em Administration. Rotas e cotas mantêm campos próprios. Vincular cada tentativa às versões aplicadas e preservar o consumo e as reservas ao trocar a política.

A [UX-30](../ux/30-cotas-ia.md) limita as chamadas automáticas opcionais dentro de cada cota compartilhada de IA. Sem teto automático definido, suspendê-las nessa cota. Pedidos diretos podem usar o saldo geral disponível, respeitando todos os demais limites. O teto adicional não amplia o orçamento.

A [MD-16](../data-model/16-consumo-ia.md) mantém o consumo apurado e as reservas pendentes por cota e período UTC na mesma transação dos registros da tentativa. O histórico permite reconstruir os totais. Contar cada tentativa uma única vez nos relatórios de gasto, mesmo quando ela afeta várias cotas.

## ARQ-06.07 — Como conciliar tentativas cujo consumo permanece desconhecido?

O [ADR-061](../adr/ADR-061.md) mantém a reserva quando uma tentativa pode ter sido processada. A questão é como verificar o resultado sem repetir a inferência. Em ambas as opções, o simples decurso de prazo não comprova ausência de cobrança.

| Opção | Conciliação | Consequência |
|---|---|---|
| A · Revisão manual | Uma pessoa autorizada compara a tentativa pendente com os registros disponíveis e documenta a resolução. | Exige menos automação. Pode acumular pendências e indisponibilizar orçamento por mais tempo. |
| B · Conciliação automática com revisão de exceções | Associar evidências inequívocas à tentativa e encaminhar casos ambíguos ou prolongados para revisão administrativa. | Reduz trabalho repetitivo quando há evidência individual. Exige limitar consultas e tratar respostas tardias e divergentes. |

### Decisão aprovada · [ADR-062](../adr/ADR-062.md)

**Opção B.** Usar primeiro os registros locais e as respostas tardias. Consultar o provedor apenas quando houver mecanismo compatível, autorizado e com custo justificado. Limitar tentativas de consulta e nunca reenviar o pedido generativo para descobrir se foi cobrado. Usar os workers existentes com autorização por workspace e recurso.

- Diante de consumo individual confirmado, ajustar a reserva uma única vez. Liberá-la integralmente diante de comprovação de custo zero.
- Se a evidência for agregada, conflitante ou insuficiente, manter a pendência e sinalizar o impacto no disponível. Encaminhar para a [FEATURE 31](../features/FEATURE-31.md) após o limite de consultas ou o prazo de revisão. Registrar responsável, motivo e evidências de cada ajuste.
- Se chegar evidência após uma resolução, ignorar duplicatas e encaminhar divergências para revisão. Aplicar apenas a diferença validada, preservando o histórico.

### Exemplo hipotético

Uma chamada com reserva de US$ 0,50 termina em timeout. Se uma resposta tardia confirmar US$ 0,32 de consumo, a conciliação devolve US$ 0,18 ao disponível. Receber o mesmo resultado novamente não libera outra parcela. Uma fatura com apenas o total mensal não comprova o custo dessa tentativa.

Prazos e limites de consulta permanecem por definir. A disponibilidade de evidências por provedor precisará ser verificada antes de configurar cada integração.

## ARQ-06.08 — Como dimensionar os limites de execução da IA?

O [ADR-056](../adr/ADR-056.md) já exige limites de etapas, chamadas, tempo, contexto, tokens e orçamento. As duas alternativas preservam os limites de processamento por workspace da [REV-06](REVIEW.md) e a [reserva por tentativa](../adr/ADR-061.md). A escolha é como distribuir esses limites entre tarefas diferentes.

| Opção | Regra | Consequência |
|---|---|---|
| A · Limites uniformes | Aplicar os mesmos tetos de execução a todas as tarefas generativas, respeitando as capacidades de cada rota. | Simplifica a configuração. Um teto amplo pode permitir tentativas excessivas em tarefas simples e um teto baixo pode interromper análises compostas. |
| B · Limites por tarefa | Definir perfis versionados por tipo de tarefa dentro dos tetos da plataforma, do workspace e da execução. | Permite adequar o consumo à complexidade. Exige acompanhar o uso acumulado e calibrar cada perfil. |

### Decisão aprovada · [ADR-063](../adr/ADR-063.md)

**Opção B.** Configurar limites de entrada, saída, chamadas ao modelo e às ferramentas, repetições, duração e custo por tarefa. Aplicar o limite mais restritivo entre os tetos pertinentes. Considerar o prazo restante da requisição conforme a [ARQ-03](ARQ-03-grpc.md). Preservar a hierarquia de configurações da [ARQ-02](ARQ-02-backend.md).

Todas as etapas de um pedido composto compartilham o orçamento da execução. Trocar de modelo ou iniciar uma subtarefa não reinicia os contadores. Antes de cada chamada, conferir permissões, limites restantes e capacidade da rota. Ao alcançar um limite, interromper novas chamadas afetadas e informar quais resultados autorizados foram obtidos e o que ficou pendente. Se houver consumo desconhecido, aplicar o [ADR-062](../adr/ADR-062.md).

### Exemplo proposto

Extrair os campos de uma despesa pode exigir apenas uma resposta estruturada. Comparar cenários de viagem pode envolver consultas a Financial e simulações em Planning. Se o limite de chamadas ao modelo acabar após a simulação, apresentar os valores calculados e sinalizar que a explicação generativa ficou pendente.

A [FEATURE 31](../features/FEATURE-31.md) administra os perfis versionados. Monitorar chamadas idênticas, erros recorrentes e ausência de progresso para interromper ciclos. Os valores de cada teto aguardam medições. A decisão não altera a autorização de ferramentas nem os critérios de confirmação financeira.

## ARQ-06.09 — Quais ferramentas apresentar ao modelo em cada tarefa?

O [ADR-056](../adr/ADR-056.md) exige controle pelo servidor. As duas opções usam contratos públicos dos domínios, limitam as ferramentas pela finalidade e pelas permissões e revalidam parâmetros, workspace e recursos em cada chamada. A escolha é quando determinar o conjunto apresentado ao modelo.

| Opção | Seleção | Consequências |
|---|---|---|
| A · Lista por fluxo | Definir as ferramentas previstas para o fluxo e filtrar pelas permissões vigentes. | Facilita testar sequências conhecidas, mas pode apresentar ferramentas desnecessárias em algumas etapas. |
| B · Seleção por etapa | Partir de um catálogo versionado e apresentar apenas as ferramentas necessárias e autorizadas para a etapa atual. | Reduz o contexto enviado ao modelo e restringe as escolhas. Exige manter as regras de seleção e testar transições. |

### Decisão aprovada · [ADR-064](../adr/ADR-064.md)

**Opção B.** Manter o catálogo no backend modular. Cada entrada descreve finalidade, domínio responsável, versão, entradas e saídas permitidas, permissões e tipo de efeito. Registrar também identificador, nome, limites, regras de validação e situação. Intelligence seleciona as ferramentas ativas aplicáveis à etapa. O servidor rejeita chamadas fora do conjunto permitido e verifica novamente a autorização no domínio responsável, mesmo que a ferramenta tenha sido apresentada antes.

Distinguir consultas, simulações e preparação de propostas. Preservar os [limites de execução](../adr/ADR-063.md) durante as transições. A efetivação de uma mudança financeira segue a [confirmação versionada](../adr/ADR-046.md) pelo usuário e fica fora das ferramentas que o modelo pode acionar diretamente.

### Exemplo proposto

Ao perguntar “Quanto tenho livre até sexta?”, o usuário precisa de uma consulta a Financial. Se depois pedir uma simulação de reserva de R$ 500 para a viagem, o servidor pode disponibilizar a simulação de Planning após validar o projeto. Se o acesso ao projeto foi revogado, a simulação deve ser bloqueada. Uma solicitação para efetivar a reserva inicia o fluxo de prévia e confirmação.

## ARQ-06.10 — Como validar entradas e resultados das ferramentas?

O [ADR-064](../adr/ADR-064.md) exige contratos versionados e revalidação por chamada. Em ambas as alternativas, o servidor obtém identidade e workspace do contexto autenticado, o domínio valida permissões e regras de negócio e o modelo recebe somente informações autorizadas para a finalidade.

| Opção | Validação | Consequência |
|---|---|---|
| A · Por ferramenta | Cada integração implementa as verificações de formato na entrada e na saída. | Oferece flexibilidade local. Exige repetir verificações e manter o comportamento consistente entre ferramentas. |
| B · Validação comum e regras por domínio | Intelligence aplica um esquema versionado de entrada e saída por ferramenta. O domínio responsável valida a operação e seus efeitos. | Uniformiza formatos e erros. Exige manter os esquemas compatíveis com os contratos públicos. |

### Decisão aprovada · [ADR-065](../adr/ADR-065.md)

**Opção B.** Validar campos obrigatórios, tipos, limites e formatos antes de chamar o domínio. Recusar campos não previstos e impedir que parâmetros do modelo substituam identidade ou permissões. Solicitar esclarecimento quando faltar um dado essencial ou houver ambiguidade. Preservar as [representações decimais e datas civis](ARQ-03-grpc.md).

Antes de encaminhar o resultado ao modelo, verificar a versão e os campos retornados. Aplicar as restrições de dados da [rota](../adr/ADR-057.md). Em caso de incompatibilidade, interromper a etapa e informar a limitação sem expor conteúdo bruto nem inventar valores. Respeitar os [limites da execução](../adr/ADR-063.md) em eventuais novas tentativas.

### Exemplo proposto

Ao preparar uma despesa de R$ 187,53, validar o valor decimal e a moeda. Se duas contas autorizadas corresponderem ao pedido, solicitar a escolha do usuário. Se o resultado do serviço omitir a moeda obrigatória, interromper a preparação e não apresentar uma prévia incompleta. Uma resposta válida continua sujeita ao [ADR-046](../adr/ADR-046.md).

## ARQ-06.11 — Como esclarecer pedidos ambíguos?

O [ADR-065](../adr/ADR-065.md) exige esclarecimento quando faltar um dado essencial ou houver mais de uma interpretação possível. As duas opções preservam os dados válidos do pedido e a [confirmação financeira](../adr/ADR-046.md) em etapa separada.

| Opção | Interação | Consequência |
|---|---|---|
| A · Pergunta aberta | Pedir que o usuário informe o dado que falta em texto livre. | Simplifica a interface. Uma resposta genérica pode exigir outra pergunta. |
| B · Escolha guiada com texto livre | Quando houver poucas opções autorizadas e distinguíveis, oferecer uma lista curta e aceitar uma resposta escrita. | Reduz a necessidade de lembrar nomes exatos. Exige limitar os dados exibidos e revalidar a escolha. |

### Decisão aprovada · [ADR-066](../adr/ADR-066.md)

**Opção B.** Perguntar apenas pelo que falta. Quando houver poucas alternativas distinguíveis, oferecer uma lista curta e aceitar também texto livre. Para recursos, apresentar nomes ou apelidos suficientes para distingui-los, sem números completos, saldos ou indicação de recursos privados. Se houver candidatos demais ou não for possível distingui-los com segurança, pedir um detalhe adicional em texto livre. Permitir corrigir o pedido ou cancelar. Não escolher automaticamente com base na frequência de uso.

Associar a escolha ao pedido, usuário e workspace atuais. Validar novamente a permissão e a disponibilidade do recurso antes de usá-lo. Se o contexto mudar, descartar a seleção inválida e solicitar esclarecimento sem revelar dados restritos. Uma falha no contrato de saída do serviço exige tratamento pelo servidor.

### Exemplo proposto

Para “Registre R$ 187,53 no supermercado no cartão do Itaú”, com dois cartões autorizados, perguntar “Qual cartão você usou?” e oferecer os apelidos Platinum e Black. A escolha de Black completa o dado pendente. O servidor calcula e apresenta a prévia para confirmação, sem lançar a despesa nessa etapa.

## ARQ-06.12 — Quais dados podem ser enviados ao modelo em cada tarefa?

O [ADR-057](../adr/ADR-057.md) já exige autorização para o destino e minimização por finalidade. O [ADR-065](../adr/ADR-065.md) exige validar e filtrar resultados de ferramentas. A escolha é como aplicar essas regras a todo o contexto enviado, inclusive mensagens, histórico, memórias e trechos documentais.

| Opção | Política | Consequência |
|---|---|---|
| A · Regras por integração | Cada fluxo define os dados necessários e aplica as restrições do provedor antes do envio. | Menor esforço inicial. Exige revisar cada fluxo para detectar divergências entre integrações. |
| B · Matriz versionada por tarefa e provedor | Uma política comum identifica dados permitidos, transformações e proibições por finalidade e destino. | Facilita auditoria e revisão de rotas alternativas. Exige manter a matriz e verificar o conteúdo efetivamente enviado. |

### Decisão aprovada · [ADR-067](../adr/ADR-067.md)

**Opção B.** Aplicar no servidor a matriz versionada por tarefa, ferramenta e provedor. Antes de cada envio, cruzar as permissões atuais do usuário e do workspace, o acesso ao recurso, a finalidade da etapa e a política do provedor. Usar somente o subconjunto necessário. Omitir campos sem permissão explícita e impedir o envio se faltar uma política aplicável ou se a filtragem inviabilizar a tarefa. Reavaliar o contexto ao mudar de rota. Preservar resultados determinísticos autorizados quando a geração ficar indisponível.

| Exemplo de tarefa | Dados candidatos ao envio, se autorizados | Dados que podem permanecer no servidor |
|---|---|---|
| [Explicar variações de gastos por categoria](../adr/ADR-229.md) | Somente direção da variação, ordem de contribuição e referências temporárias | Períodos, nomes, totais, percentuais, lançamentos, documentos e texto livre |
| [Explicar total parcial da carteira de criptoativos](../adr/ADR-230.md) | Apenas tipos de pendência, sem repetição | Ativos, identificadores, contagens, quantidades, patrimônio e custos |
| Escolher entre cartões | A interface pode apresentar os apelidos diretamente conforme o [ADR-066](../adr/ADR-066.md) | Lista de cartões e identificação interna da escolha |
| Responder sobre um documento | Trechos relevantes autorizados conforme o [perfil documental](../ai/PROFILES.md) | Arquivo integral e trechos sem relação com a pergunta |

Registrar versão da política, tarefa, destino e categorias de dados usadas, evitando copiar conteúdo privado para os registros de auditoria. As regras aprovadas na ARQ-10 prevalecem sobre os exemplos da tabela. A ARQ-10.56 substituiu o exemplo de envio de totais pela regra obrigatória para variações de gastos. A [L06](GAPS.md) permanece aberta para especificação e verificação da matriz com a ARQ-10.

## ARQ-06.13 — Por quanto tempo uma referência temporária pode ser reutilizada?

O [ADR-067](../adr/ADR-067.md) mantém no servidor a associação entre a referência e o recurso. A validade depende do escopo do pedido.

| Opção | Validade | Consequência |
|---|---|---|
| A · Por chamada | Gerar novas referências a cada chamada e atualizar o contexto correspondente. | Reduz a correlação entre chamadas. Exige substituir referências mesmo nas etapas de um único pedido. |
| B · Por pedido | Reutilizar a referência nas etapas autorizadas do mesmo pedido, com prazo curto. | Facilita manter a escolha após um esclarecimento. Exige controlar expiração, revogação e isolamento entre pedidos. |

### Decisão aprovada · [ADR-068](../adr/ADR-068.md)

**Opção B.** Vincular cada referência ao pedido, usuário, workspace, finalidade e provedor. Revalidar escopo, prazo, política e acesso ao recurso em cada uso. Rejeitar referências desconhecidas, vencidas ou de outro contexto. Invalidar ao concluir ou cancelar o pedido, perder acesso ou mudar de contexto. Na troca de provedor, emitir outra referência somente se a nova política permitir.

Por exemplo, se o usuário escolher um cartão e depois informar as parcelas, a referência pode acompanhar as duas etapas do pedido. Se a escolha perder validade, pedir novo esclarecimento quando necessário. A referência não autoriza o lançamento. A prévia e a confirmação seguem o [ADR-046](../adr/ADR-046.md). O prazo exato ainda depende de especificação.

## ARQ-06.14 — Como continuar um pedido incompleto se a IA generativa ficar indisponível?

O [ADR-056](../adr/ADR-056.md) preserva as funções determinísticas e o [ADR-063](../adr/ADR-063.md) exige indicar pendências. Quando a intenção estiver clara, mas faltarem campos para preparar uma operação, como permitir que o usuário a complete?

| Opção | Continuidade manual | Consequência |
|---|---|---|
| A · Abrir formulário vazio | Informar o que ficou pendente e oferecer o formulário da operação. | Integração mais simples. O usuário precisa repetir dados já validados. |
| B · Abrir formulário parcialmente preenchido | Oferecer o formulário com os campos validados e ainda autorizados, destacando o que falta. | Evita redigitação. Exige mapear os campos por operação e revalidar os dados. |

### Decisão aprovada · [ADR-069](../adr/ADR-069.md)

**Opção B.** Se o usuário optar por continuar manualmente, o servidor revalida os campos e as permissões. O formulário recebe apenas dados válidos, sem referências do modelo. Se houver dúvida sobre a operação, oferecer a escolha manual. Se nenhum campo puder ser aproveitado, abrir o formulário vazio.

Por exemplo, para uma compra de R$ 3.000 com cartão já validado, pedir apenas o número de parcelas se esse for o único campo pendente. Se o acesso ao cartão tiver sido revogado, omitir a seleção e solicitar outra. Manter a [prévia e a confirmação explícita](../adr/ADR-046.md). A [L01](GAPS.md) permanece aberta para verificação.

## ARQ-06.15 — O que fazer se a resposta da IA chegar após a transição manual?

Depois que o usuário aceita [continuar manualmente](../adr/ADR-069.md), uma chamada anterior pode retornar. Em ambas as alternativas, preservar as edições do usuário e tratar o consumo da tentativa conforme o [ADR-062](../adr/ADR-062.md).

| Opção | Tratamento da resposta | Consequência |
|---|---|---|
| A · Oferecer sugestão | Enquanto o formulário estiver aberto, permitir importar mediante escolha explícita apenas sugestões revalidadas para campos ainda vazios. | Pode poupar digitação. Exige controlar conflitos com edições e mudanças de contexto. |
| B · Ignorar o conteúdo tardio | Ao aceitar a continuação manual, encerrar a participação da chamada anterior no pedido. | Evita sugestões desatualizadas. O usuário completa os campos pendentes mesmo se a resposta chegar logo depois. |

### Decisão aprovada · [ADR-070](../adr/ADR-070.md)

**Opção B.** Marcar a transição no servidor e impedir que a resposta anterior preencha campos, acione ferramentas, gere outra prévia ou reabra o pedido. Manter a conciliação do consumo e a auditoria sem registrar conteúdo privado bruto. Se o usuário informar dez parcelas e a IA retornar doze, preservar as dez parcelas para validação pelo domínio.

## ARQ-06.16 — Quando aceitar um modelo cuja revisão exata o provedor não informa?

O [ADR-057](../adr/ADR-057.md) exige registrar a revisão quando identificável e explicitar a ausência dessa informação. A [REV-07](REVIEW.md) exige rastrear as versões efetivas das configurações. Se apenas o identificador comercial do modelo estiver disponível, uma mudança interna pode passar despercebida.

| Opção | Política | Consequência |
|---|---|---|
| A · Exigir revisão identificável | Bloquear em produção toda rota sem revisão exata. | Facilita investigar mudanças de comportamento. Pode reduzir as alternativas disponíveis. |
| B · Permitir exceções por tarefa | Bloquear por padrão e admitir exceção explícita para tarefas de baixo impacto com resultados verificáveis. | Amplia as opções. Exige monitorar regressões e aceitar a limitação de rastreabilidade. |

### Decisão aprovada · [ADR-071](../adr/ADR-071.md)

**Opção B.** Bloquear por padrão em produção. Restringir exceções a tarefas verificáveis de baixo impacto, como reformular texto público ou explicar conceitos gerais. Excluir dados privados, interpretação de lançamentos, acionamento de ferramentas e preparação de operações financeiras. Exigir [avaliação](../adr/ADR-058.md) e [ativação administrativa](../adr/ADR-060.md) específicas por tarefa e ambiente, inclusive em rotas alternativas. Registrar o identificador disponível, a revisão desconhecida e as versões das configurações por tentativa. Reavaliar periodicamente com casos versionados e suspender a rota diante de regressão crítica.

Se uma rota aprovada com revisão conhecida perder essa identificação, bloquear seu uso nessa condição até nova avaliação e decisão administrativa. A [L11](GAPS.md) permanece aberta para verificação.

## ARQ-06.17 — O que acontece se a reavaliação periódica de uma exceção atrasar?

O [ADR-071](../adr/ADR-071.md) exige monitoramento periódico. Uma regressão crítica já determina suspensão imediata. A decisão aqui trata de uma reavaliação que não foi concluída no prazo.

| Opção | Tratamento do atraso | Consequência |
|---|---|---|
| A · Alertar e manter a exceção | Notificar a administração e manter a rota até revisão ou suspensão. | Preserva a disponibilidade, mas pode prolongar o uso com evidências desatualizadas. |
| B · Expirar a exceção | Avisar antes do vencimento e bloquear novas chamadas se a exceção não for renovada a tempo. | Limita o uso com evidências antigas. Pode interromper a tarefa se não houver alternativa elegível. |

### Decisão aprovada · [ADR-072](../adr/ADR-072.md)

**Opção B.** Definir a validade por tarefa e ambiente e avisar a administração antes do vencimento. Exigir reavaliação satisfatória e renovação administrativa explícita. Ao vencer, excluir a rota das novas tentativas, inclusive em contingência. Usar outra rota aprovada, ativa e elegível se houver. Caso contrário, comunicar a indisponibilidade e preservar as funções determinísticas. A duração e a antecedência do aviso ficam para especificação.

## ARQ-06.18 — Quais provedores incluir na primeira avaliação de modelos generativos?

O [ADR-011](../adr/ADR-011.md) prioriza o Amazon Bedrock em produção. O [ADR-058](../adr/ADR-058.md) exige comparar candidatos com os mesmos casos por tarefa. A decisão trata da abrangência da primeira rodada de avaliação.

| Opção | Primeira rodada | Consequência |
|---|---|---|
| A · Comparar provedores desde o início | Avaliar candidatos do Bedrock e de pelo menos outro provedor nas mesmas tarefas. | Oferece uma referência externa imediata. Exige preparar outra integração e financiar mais avaliações. |
| B · Começar pelo Bedrock e ampliar por necessidade | Avaliar candidatos elegíveis do Bedrock e incluir outro provedor nas tarefas em que houver necessidade demonstrada. | Reduz o trabalho inicial. Adia a comparação externa e a validação de contingência entre provedores. |

### Decisão aprovada · [ADR-073](../adr/ADR-073.md)

**Opção B.** Começar pelos candidatos elegíveis do Amazon Bedrock. Verificar na documentação oficial a disponibilidade regional, as capacidades, a identificação das revisões e os preços antes de selecionar candidatos. Usar casos sintéticos em português brasileiro e orçamento próprio de avaliação. Ampliar a comparação se faltarem candidatos elegíveis, se os resultados não atenderem aos mínimos de qualidade ou aos limites de custo e latência, ou se a continuidade exigir um provedor independente.

Preservar a [abstração de provedores](../adr/ADR-010.md). Aplicar os mesmos critérios a cada alternativa e exigir [ativação administrativa](../adr/ADR-060.md) antes do uso em produção. A escolha dos modelos e os limites numéricos permanecem pendentes.

## ARQ-06.19 — Como distribuir os casos de avaliação entre os candidatos?

O [ADR-073](../adr/ADR-073.md) define por qual provedor começar. O [ADR-059](../adr/ADR-059.md) exige evidências suficientes por tarefa.

| Opção | Execução | Consequência |
|---|---|---|
| A · Avaliação completa desde o início | Aplicar a bateria completa a cada candidato elegível por tarefa, respeitando os bloqueios críticos. | Simplifica a comparação, mas pode consumir mais orçamento com candidatos que falham em requisitos básicos. |
| B · Triagem seguida de avaliação completa | Começar com o mesmo subconjunto de casos essenciais por tarefa e completar a avaliação dos candidatos que avançarem. | Pode evitar chamadas desnecessárias. Exige uma triagem representativa e critérios de interrupção definidos antes dos testes. |

### Decisão aprovada · [ADR-074](../adr/ADR-074.md)

**Opção B.** Aplicar a mesma triagem aos candidatos de cada tarefa e a bateria completa aos que avançarem. Versionar os casos e as regras de avanço e interrupção antes da rodada. Incluir pedidos completos, ambíguos e incompletos, além dos controles críticos aplicáveis. Uma falha crítica bloqueia o candidato para a tarefa. Uma falha comum isolada com amostra insuficiente exige mais evidências. Se a avaliação parar sem evidência suficiente, registrar resultado inconclusivo.

Por exemplo, na interpretação de uma compra, verificar se o modelo preserva valor e moeda e solicita esclarecimento quando o cartão é ambíguo. Passar pela triagem apenas permite continuar a avaliação. Exigir a mesma bateria completa e todos os mínimos para aprovação, seguida de ativação administrativa para uso em produção.

## ARQ-06.20 — Reservar casos para a validação final?

O [ADR-074](../adr/ADR-074.md) define duas etapas. Na segunda, separar os casos de validação final dos exemplos de desenvolvimento, triagem e regressão.

| Opção | Uso dos casos | Consequência |
|---|---|---|
| A · Conjunto compartilhado | Permitir que todos os casos sejam usados para ajustar e avaliar a configuração. | Simplifica a manutenção. Ajustes específicos para exemplos conhecidos podem inflar os resultados. |
| B · Casos reservados | Separar os exemplos usados nos ajustes e na triagem de um subconjunto exclusivo da avaliação completa. | Permite medir o desempenho em situações inéditas. Exige criar, proteger e renovar exemplos. |

### Decisão aprovada · [ADR-075](../adr/ADR-075.md)

**Opção B.** Reservar casos sintéticos por tarefa antes dos ajustes. Manter variações quase idênticas no mesmo grupo para evitar que uma simples troca de valor pareça uma situação inédita. Fixar a configuração antes de aplicar os mesmos casos reservados a todos os finalistas da tarefa. Essa validação integra a segunda etapa.

Por exemplo, usar compras com cartão ambíguo nos ajustes e reservar um pedido em que o usuário corrige o cartão no meio da conversa. Se um caso reservado orientar uma correção, preservá-lo para testes de regressão e substituí-lo por um caso inédito na próxima validação independente. A quantidade e a proporção dos casos ficam para especificação.

## ARQ-06.21 — Como distribuir as repetições para avaliar a estabilidade?

O [ADR-074](../adr/ADR-074.md) exige medir a estabilidade. Para cada caso, observar se a resposta preserva os dados e a ação esperada ao repetir o pedido com a mesma configuração. A redação pode variar.

| Opção | Distribuição | Consequência |
|---|---|---|
| A · Uniforme | Repetir todos os casos o mesmo número de vezes. | Simplifica a comparação, mas distribui o orçamento igualmente entre cenários de impactos diferentes. |
| B · Por risco | Definir uma base comum de repetições e ampliar a cobertura de cenários críticos ou ambíguos. | Concentra medições onde uma inconsistência tem maior impacto. Exige classificar os casos e controlar o peso das repetições. |

### Decisão aprovada · [ADR-076](../adr/ADR-076.md)

**Opção B.** Definir uma base comum de repetições e ampliá-la conforme o risco. Versionar antes da rodada a classificação, as repetições e os critérios de estabilidade por caso. Aplicar o mesmo plano aos candidatos da tarefa. Por exemplo, repetir mais vezes um pedido com correção de cartão do que a reformulação de um texto público. Registrar todas as execuções e seus custos. Apurar a estabilidade por caso, sem contar repetições como cenários inéditos.

Preservar os [bloqueios por falha crítica](../adr/ADR-059.md) mesmo que as outras execuções tenham sucesso. Respeitar a separação dos [casos reservados](../adr/ADR-075.md). Definir quantidades e limites na especificação, conforme o orçamento de avaliação.

## ARQ-06.22 — Como agir quando o pedido atual diverge de uma preferência salva?

A [FEATURE 26](../features/FEATURE-26.md) prevê personalização e aprendizado com correções. A decisão trata de como o [assistente](../features/FEATURE-22.md) usa uma preferência autorizada ao interpretar o pedido atual. A gestão das memórias será detalhada na ARQ-07.

| Opção | Tratamento da divergência | Consequência |
|---|---|---|
| A · Perguntar sempre | Pedir esclarecimento sempre que a escolha atual divergir da preferência salva. | Pode detectar enganos, mas acrescenta uma pergunta mesmo quando a escolha está clara. |
| B · Priorizar a escolha explícita | Usar a escolha atual quando for clara, válida e autorizada. Pedir esclarecimento se houver dúvida. | Evita perguntas repetidas. Uma escolha equivocada, mas válida, pode chegar à prévia. |

### Decisão aprovada · [ADR-077](../adr/ADR-077.md)

**Opção B.** Priorizar a escolha explícita, válida e autorizada do pedido atual. Se o usuário costuma preferir o Nubank, mas informa que usou o Itaú nesta compra, validar o cartão indicado e exibi-lo na prévia. Preservar a preferência para pedidos futuros, salvo solicitação explícita de mudança. Se houver dois cartões Itaú possíveis, aplicar o [esclarecimento guiado](../adr/ADR-066.md). Se a escolha for inválida ou perder autorização, solicitar outra sem revelar recursos restritos nem substituir o cartão automaticamente.

Manter a autorização por workspace e recurso conforme a [REV-04](REVIEW.md) e a [confirmação explícita da prévia](../adr/ADR-046.md). Uma preferência não altera fatos financeiros registrados.

## ARQ-06.23 — Como usar uma preferência quando o pedido omite o cartão?

O [ADR-077](../adr/ADR-077.md) trata de escolhas explícitas. Quando o usuário informa que pagou no crédito e há vários cartões possíveis, o [ADR-066](../adr/ADR-066.md) exige esclarecer a escolha.

| Opção | Esclarecimento | Consequência |
|---|---|---|
| A · Lista sem destaque | Apresentar as opções autorizadas sem indicar preferência. | Reduz a influência da sugestão. Exige localizar o cartão preferido a cada compra. |
| B · Destacar o preferido | Identificar como sugestão o cartão que o usuário definiu como preferido, sem pré-seleção. | Facilita a escolha habitual, mas pode induzir a aceitação por distração. |

### Decisão aprovada · [ADR-078](../adr/ADR-078.md)

**Opção B.** Se o usuário disser “Gastei R$ 180 no crédito”, perguntar qual cartão usou. Destacar o cartão definido pelo usuário como preferido junto às demais opções autorizadas, sem pré-seleção. Aceitar também texto livre. Exigir uma escolha ativa. A frequência de uso sozinha não basta para destacar uma opção.

Verificar se a preferência é aplicável e se o usuário continua autorizado a acessar a memória e o cartão no workspace atual. Se a preferência estiver indisponível, apresentar as opções sem destaque. Preservar a [prévia e a confirmação financeira](../adr/ADR-046.md). A gestão de memórias permanece na ARQ-07.

## ARQ-06.24 — Como relacionar as afirmações da resposta às fontes documentais?

A [FEATURE 28](../features/FEATURE-28.md) exige referências às fontes e páginas. As duas opções usam trechos autorizados conforme o [perfil documental](../ai/PROFILES.md) e indicam quando faltam evidências. A decisão trata de como mostrar ao usuário qual trecho sustenta cada informação.

| Opção | Referências | Consequência |
|---|---|---|
| A · Lista ao final | Reunir os documentos e as páginas consultadas ao fim da resposta. | Simplifica a leitura de respostas curtas. Exige localizar a origem de cada informação quando há várias fontes. |
| B · Referências junto às afirmações | Vincular cada informação relevante ao documento e à página que a sustentam. | Facilita a conferência. Exige manter a associação com os trechos durante a geração e validar as referências no servidor. |

### Decisão aprovada · [ADR-079](../adr/ADR-079.md)

**Opção B.** Exibir as fontes junto a cada informação relevante. O servidor verifica se cada referência corresponde a um trecho recuperado e ainda autorizado e obtém o documento e a página dos metadados disponíveis. Rejeitar referências inventadas. Permitir abrir a fonte na página indicada quando disponível, revalidando o acesso. Se faltar suporte para uma parte da resposta, explicitar a lacuna e apresentar apenas as informações fundamentadas. A existência da referência, por si só, não garante que a interpretação esteja correta.

Por exemplo, em um contrato fictício, indicar a página 2 junto à data de vencimento e a página 5 junto à multa. Se os trechos disponíveis só comprovarem o vencimento, informar que não foi possível verificar a multa. O detalhamento da recuperação por tipo documental permanece na ARQ-08.

## ARQ-06.25 — Como responder quando fontes autorizadas divergem?

O [ADR-079](../adr/ADR-079.md) vincula cada informação à sua fonte. A questão surge quando dois trechos autorizados indicam dados diferentes sobre o mesmo fato e as evidências disponíveis não permitem determinar qual se aplica.

| Opção | Resposta | Consequência |
|---|---|---|
| A · Pedir esclarecimento primeiro | Informar que há divergência, identificar as fontes e perguntar qual documento o usuário pretende consultar antes de apresentar os dados conflitantes. | Reduz o risco de leitura apressada, mas exige outra interação para comparar os dados. |
| B · Apresentar a divergência | Mostrar os dados lado a lado com as respectivas referências e explicar o que falta para resolver a dúvida. | Facilita a conferência imediata. Exige distinguir claramente os dados encontrados da conclusão ainda incerta. |

### Decisão aprovada · [ADR-080](../adr/ADR-080.md)

**Opção B.** Conferir se os trechos se referem ao mesmo objeto e período. Se a divergência persistir, apresentar os dados lado a lado com as respectivas fontes autorizadas e explicitar a incerteza. Evitar escolher uma versão pela data de upload. Solicitar esclarecimento quando a tarefa exigir um único dado. Preservar os demais resultados fundamentados.

Por exemplo, se duas cópias de um contrato indicarem vencimentos nos dias 5 e 10 e não houver evidência de qual versão está vigente, mostrar as duas datas com suas páginas. Antes de preparar um agendamento, perguntar qual data utilizar. Manter a [prévia e a confirmação explícita](../adr/ADR-046.md).

## ARQ-06.26 — Como ajudar quando o comprovante diverge do lançamento contabilizado?

O [ADR-080](../adr/ADR-080.md) trata das diferenças entre documentos. Aqui, uma fonte é o registro de Financial e a outra é um comprovante autorizado. As duas opções preservam o [histórico contabilizado](../adr/ADR-024.md) e identificam a origem de cada valor.

| Opção | Assistência | Consequência |
|---|---|---|
| A · Exibir a diferença | Mostrar os dois valores e permitir abrir o lançamento e o comprovante. | Simplifica o fluxo. O usuário investiga a causa por conta própria. |
| B · Oferecer conferência guiada | Além de exibir os valores, oferecer ajuda para verificar o vínculo e a composição do pagamento. | Ajuda a distinguir erro de registro de pagamento parcial ou agrupado. Exige consultar dados autorizados e lidar com vínculos incertos. |

### Decisão aprovada · [ADR-081](../adr/ADR-081.md)

**Opção B.** Oferecer conferência guiada sem alterar lançamentos ou vínculos automaticamente. Por exemplo, se o comprovante indicar R$ 980 e o lançamento registrar R$ 1.000, mostrar os dois valores e oferecer a conferência. Se o usuário aceitar, verificar se os registros se referem à mesma operação, moeda e período. Consultar os vínculos de [conciliação](../adr/ADR-025.md) e solicitar ao motor financeiro os cálculos aplicáveis. Se faltar evidência, indicar o que permanece em aberto.

Evitar presumir que o lançamento está errado. Só preparar uma correção se o usuário solicitar e os dados forem suficientes. Exigir a [prévia e a confirmação explícita](../adr/ADR-046.md) e preservar o original conforme o ADR-024.

## ARQ-06.27 — Como atender pedidos de análise extensa no assistente?

A [ARQ-03](ARQ-03-grpc.md) prevê tarefas assíncronas persistentes. A questão é como o assistente deve oferecer uma análise de leitura que, pelo volume previsto, dificilmente caberia no prazo de uma interação. Os [limites de execução](../adr/ADR-063.md) continuam valendo.

| Opção | Atendimento | Consequência |
|---|---|---|
| A · Dividir o pedido | Propor um período ou conjunto menor para cada interação. | Simplifica o acompanhamento. O usuário precisa reunir os resultados parciais. |
| B · Oferecer análise em segundo plano | Apresentar o escopo e pedir aceite antes de iniciar uma tarefa persistente. Manter a opção de reduzir o pedido. | Permite consultar o resultado depois. Exige acompanhar progresso, cancelamento, consumo e mudanças de acesso. |

### Decisão aprovada · [ADR-082](../adr/ADR-082.md)

**Opção B.** Apresentar o escopo, permitir reduzi-lo e exigir aceite antes de iniciar a tarefa persistente. Por exemplo, para comparar um ano de comprovantes com lançamentos, oferecer a análise em segundo plano antes de iniciar o processamento extenso. Reutilizar a infraestrutura prevista e definir o orçamento e o prazo da tarefa na admissão. Impedir duplicação ou reinício de limites por reconexão. Manter a execução após o fechamento do aplicativo. Permitir acompanhar o progresso, cancelar a tarefa e consultar o resultado depois.

Revalidar permissões do workspace e dos recursos durante a execução e ao exibir resultados. Notificar a conclusão sem expor dados financeiros. Restringir a análise à leitura e manter qualquer correção sujeita ao [ADR-081](../adr/ADR-081.md). A ARQ-09 detalhará o processamento assíncrono.

## ARQ-06.28 — Como tratar dados alterados durante uma análise em segundo plano?

Uma [análise extensa](../adr/ADR-082.md) pode atravessar uma importação de lançamentos ou a chegada de um comprovante. O período analisado pode ser o mesmo, embora as informações conhecidas pelo sistema mudem durante a execução.

| Opção | Dados considerados | Consequência |
|---|---|---|
| A · Atualizar durante a análise | Incorporar mudanças detectadas e recalcular as partes afetadas antes de concluir, dentro dos limites da tarefa. | Pode incluir dados mais recentes. Mudanças frequentes podem consumir o orçamento antes da conclusão. |
| B · Fixar um instante de referência | Usar os dados conhecidos no início e identificar esse instante no resultado. Oferecer nova análise para incorporar mudanças posteriores. | Facilita conferir o resultado. Exige identificar versões das fontes e avisar sobre dados posteriores. |

### Decisão aprovada · [ADR-083](../adr/ADR-083.md)

**Opção B.** Fixar o instante de referência no início da execução, mantê-lo nas retomadas e exibi-lo no resultado. Distinguir o período analisado do instante de referência, seguindo a [visão temporal dos saldos](../adr/ADR-019.md). Usar versões identificáveis das fontes. Se uma versão necessária não puder ser consultada, sinalizar a limitação e omitir conclusões sem suporte. Revalidar sempre as permissões atuais, inclusive sobre versões anteriores.

Por exemplo, uma análise iniciada às 10h pode encontrar um lançamento sem comprovante. Se o comprovante for enviado às 10h15, indicar que a conclusão vale para os dados disponíveis às 10h e oferecer uma nova análise mediante aceite. Evitar afirmar que o comprovante continua ausente.

## ARQ-06.29 — Como atualizar uma análise concluída?

O [ADR-083](../adr/ADR-083.md) exige nova execução autorizada para incorporar mudanças posteriores. A questão é quais etapas precisam ser refeitas para produzir o resultado do novo instante.

| Opção | Processamento | Consequência |
|---|---|---|
| A · Reprocessamento integral | Executar novamente todas as etapas do escopo solicitado. | Simplifica a verificação, mas repete trabalho mesmo quando poucos dados mudaram. |
| B · Reaproveitamento seletivo | Reutilizar resultados intermediários verificáveis e refazer as etapas afetadas. | Pode reduzir tempo e custo. Exige rastrear versões, dependências e permissões para evitar resultados desatualizados. |

### Decisão aprovada · [ADR-084](../adr/ADR-084.md)

**Opção B.** Restringir o reaproveitamento a etapas cujas entradas, dependências e configurações relevantes permaneçam comprovadamente iguais, com autorização atual para todos os recursos. Se não for possível delimitar o impacto de uma mudança, reprocessar integralmente o escopo autorizado. Omitir dados sem permissão e sinalizar limitações de cobertura sem expor recursos restritos.

Por exemplo, em uma conferência anual, a chegada de um comprovante pode permitir reutilizar extrações de documentos inalterados. Reavaliar correspondências que possam envolver o novo comprovante, inclusive em outros meses. Solicitar ao motor financeiro os cálculos afetados, atualizar o relatório e gerar novamente as conclusões para o novo instante. Validar o resultado contra uma execução integral em casos de teste antes de habilitar o reaproveitamento.

## ARQ-06.30 — Como apresentar o que mudou após atualizar uma análise?

O [ADR-084](../adr/ADR-084.md) prevê um novo relatório consolidado. A decisão trata de como ajudar o usuário a identificar mudanças entre execuções do mesmo período.

| Opção | Apresentação | Consequência |
|---|---|---|
| A · Relatórios separados | Mostrar o resultado atualizado e permitir consultar o anterior quando autorizado. | Simplifica a apresentação. O usuário precisa localizar as diferenças. |
| B · Resumo das mudanças | Acrescentar ao relatório atualizado um resumo das diferenças verificáveis entre os dois instantes. | Facilita a revisão. Exige conferir a comparabilidade das versões e o acesso atual às fontes. |

### Decisão aprovada · [ADR-085](../adr/ADR-085.md)

**Opção B.** Acrescentar ao relatório atualizado um resumo das mudanças verificáveis em documentos, inconsistências e valores. Exibir os dois instantes de referência e destacar pendências novas, resolvidas e mantidas, com acesso às evidências permitidas. Por exemplo, se cinco comprovantes novos resolverem quatro pendências e o quinto ainda exigir revisão, apresentar essas situações separadamente.

Comparar apenas itens com escopo, moeda e critérios compatíveis. Solicitar os cálculos financeiros ao motor. Se mudanças de acesso, cobertura ou método impedirem a comparação, omitir as diferenças afetadas e informar a limitação sem revelar recursos restritos. O desaparecimento de um item por perda de acesso não comprova sua resolução.

## Decisões adicionais de 27/12/2026

O proprietário solicitou ferramentas MCP administrativas e de usuário, orientação na configuração inicial, prevenção de uso indevido e avaliação das respostas. Foram aprovados os MCPs segregados, as cotações diárias, a configuração inicial adaptativa, os guardrails comuns e a avaliação estruturada das respostas. A inclusão da coleta automática de preços de criptoativos na V1.0 revisa o escopo do [ADR-054](../adr/ADR-054.md). As demais decisões aprovadas continuam vigentes.

## ARQ-06.31 — Como separar as ferramentas MCP administrativas e de usuário?

Adotar o Model Context Protocol (MCP) como interface para o [catálogo de ferramentas](../adr/ADR-064.md). Preservar os contratos públicos dos oito domínios e a comunicação interna da [ARQ-03](ARQ-03-grpc.md).

| Opção | Organização | Consequência |
|---|---|---|
| A | Um ponto de acesso com ferramentas filtradas por permissão. | Menos configuração. Um erro de filtragem pode expor operações administrativas. |
| B | Duas interfaces MCP isoladas, com credenciais, permissões e listas de ferramentas distintas. | Reduz a exposição entre públicos. Exige testar e auditar as duas interfaces. |

### Decisão aprovada · [ADR-086](../adr/ADR-086.md)

A [PB-18](../contracts/18-ferramentas.md) define uma ferramenta por finalidade em cada interface MCP. Validar o contrato, a permissão, os limites e o efeito de cada ferramenta na etapa atual. A separação não exige um serviço por ferramenta.

**Opção B.** Segregar interfaces, credenciais, permissões e ferramentas de administração e de usuário. Reutilizar o backend modular e os contratos versionados. Separar os acessos sem exigir dois novos serviços. Exemplos de ferramentas propostas:

| Público | Ferramentas ilustrativas | Limites |
|---|---|---|
| Administração da plataforma | Consultar estado das coletas, identificar falhas, solicitar nova coleta autorizada e acompanhar consumo agregado. | Acesso administrativo explícito. Sem acesso implícito a extratos, documentos, carteiras ou conversas privadas. |
| Usuário | Consultar saldos e cotações, localizar documentos, simular compra e preparar lançamento. | Usuário, workspace e recurso autorizados. A efetivação financeira fica fora do MCP do modelo, conforme o [ADR-046](../adr/ADR-046.md). |

Identity verifica a identidade e o destino da credencial. O servidor filtra a descoberta das ferramentas e revalida cada chamada com o domínio responsável. Um proprietário de workspace não herda a administração da plataforma. Um agente agendado recebe identidade própria limitada à rotina autorizada. Impedir que texto de usuário, documentos ou respostas de ferramentas ampliem permissões. Registrar autor, ferramenta, efeito, horário e resultado sem segredos ou conteúdo privado bruto.

**Verificação proposta.** Recusar a chamada administrativa direta com credencial de usuário mesmo se o nome da ferramenta for conhecido. Recusar também consultas a dados privados com a identidade da coleta.

## ARQ-06.32 — Como automatizar as cotações diárias de moedas e criptoativos?

O [ADR-031](../adr/ADR-031.md) já permite câmbio automático. A [FEATURE 32](../features/FEATURE-32.md) prevê preços manuais de criptoativos na V1.0. A ampliação proposta afeta somente preços de referência.

| Opção | Escopo da V1.0 | Consequência |
|---|---|---|
| A | Agendar câmbio, por exemplo USD/BRL, e manter criptoativos manuais. | Preserva o escopo atual. A atualização da carteira depende do usuário. |
| B | Agendar também preços de criptoativos identificados e cobertos por fontes habilitadas. | Reduz trabalho manual. Exige mapear ativos e verificar licenças, cobertura, limites e custos. |

### Decisão aprovada · [ADR-087](../adr/ADR-087.md)

**Opção B.** Incluir cotações automáticas de moedas e criptoativos na V1.0, com frequência inicial diária configurável. Administration habilita fontes e políticas. Automation agenda as coletas nos workers previstos, conforme calendário, horário e fuso da fonte. O agente administrativo pode acompanhar falhas, explicar exceções e solicitar nova tentativa dentro dos limites autorizados. Para a rotina diária, consultar a fonte diretamente, sem exigir inferência. O modelo não inventa preços nem publica valores livres.

- A [MD-08](../data-model/08-cotacoes.md) separa as referências públicas com compartilhamento autorizado das cotações privadas por workspace, inclusive as automáticas de uso exclusivo. Preservar cada revisão e as versões usadas nas avaliações.
- A [UX-26](../ux/26-consultas-cotacoes.md) reserva capacidade para a coleta programada e limita conferências adicionais dentro da cota geral. Sem teto configurado ou sem saldo, reutilizar apenas dados elegíveis já disponíveis e encaminhar casos inconclusivos ao administrador geral.
- Para variação atípica de cotação pública, Financial aplica a [PB-31](../contracts/31-cotacoes.md). Exigir comparação independente autorizada, compatibilidade e concordância dentro da política vigente. Encaminhar casos inconclusivos ao administrador geral. O MCP administrativo não aprova preços.
- Financial valida fonte, par e sentido, ativo, unidade, precisão decimal, instante de referência e de coleta. Preservar histórico e impedir duplicação em repetições. Para câmbio, respeitar a prioridade e a contingência do [ADR-036](../adr/ADR-036.md).
- Para criptoativos, mapear identificadores inequívocos conforme o [ADR-049](../adr/ADR-049.md). Não enviar posições privadas ao provedor. Preservar preços manuais válidos com prioridade sobre os automáticos. Avaliar stablecoins por preço próprio. Submeter mapeamentos ambíguos ou dados inconsistentes a revisão.
- Informar fonte e defasagem. Sem preço elegível, manter a quantidade e sinalizar avaliação parcial. Uma coleta não altera caixa, quantidades ou liquidações anteriores. Custódia, negociação e sincronização de corretoras continuam fora desta proposta.

**Verificação proposta.** Repetir a mesma coleta, simular indisponibilidade e testar ativos com símbolos iguais em redes diferentes. Conferir que nenhum preço indevido substitui uma referência válida. Provedores, horários, custos e tolerâncias seguem pendentes. O ADR-087 substitui a exclusão anterior da coleta automática no ADR-054.

A [questão funcional 16](../features/PENDING.md) aprovou o uso dessas referências nos alertas de preço de criptoativos. Financial compara os limites e Automation entrega os avisos autorizados, sem depender de inferência.

## ARQ-06.33 — Como orientar a configuração inicial do espaço?

A [FEATURE 30](../features/FEATURE-30.md) já prevê a criação do espaço pessoal durante o cadastro.

| Opção | Experiência | Consequência |
|---|---|---|
| A | Roteiro fixo com ajuda pontual da IA. | Menos variações, mas inclui etapas pouco úteis para alguns perfis. |
| B | Assistente opcional com perguntas adaptativas e formulário manual equivalente. | Personaliza o percurso. Exige preservar o progresso e validar cada proposta. |

### Decisão aprovada · [ADR-088](../adr/ADR-088.md)

A [PB-17](../contracts/17-configuracao.md) exige nova revisão da proposta alterada e das que dependem dela. Preservar escolhas independentes ainda válidas. Se o impacto for incerto, revisar todas as pendências. Aplicar somente as versões atuais confirmadas explicitamente.

**Opção B.** Oferecer orientação adaptativa opcional e formulário manual equivalente no espaço pessoal já criado. Perguntar primeiro o que o usuário deseja organizar. Para quem quer controlar gastos, sugerir moeda de referência, fuso, contas, cartões e categorias. Para quem só deseja acompanhar criptoativos, oferecer a configuração da carteira sem custódia. Metas, recorrências, orçamento e importação são etapas opcionais.

Permitir pular, voltar, salvar progresso privado e retomar em outro dispositivo autenticado, inclusive sem IA generativa, sem duplicar cadastros. Nunca solicitar senha bancária, chave privada ou frase de recuperação. Exibir resumo editável e aplicar apenas escolhas confirmadas e autorizadas. Saldos iniciais e demais efeitos financeiros passam pelo motor e pela [prévia versionada](../adr/ADR-046.md). Convites exigem ação explícita. Não transformar respostas temporárias em preferências permanentes sem escolha do usuário.

A [UX-04](../ux/04-objetivos.md) inicia a configuração com uma lista sem opções marcadas. Permitir escolher vários objetivos e pedir ajuda sem perder as seleções. A retomada manual independe da IA.

O servidor escolhe a próxima etapa. A [ARQ-10.55](../adr/ADR-228.md) limita a explicação externa ao objetivo estruturado, às etapas concluídas pertinentes e à etapa sugerida. Usar orientação interna se a política impedir o envio ou o provedor estiver indisponível.

**Verificação proposta.** Interromper a configuração, retomar sem IA e reenviar a confirmação. Verificar que existe um único espaço pessoal, sem contas ou saldos duplicados.

## ARQ-06.34 — Como prevenir o uso indevido da IA?

Os controles aprovados de autorização, [privacidade](../adr/ADR-067.md), [ferramentas](../adr/ADR-065.md) e [consumo](../adr/ADR-063.md) permanecem obrigatórios nas duas opções.

| Opção | Política adicional | Consequência |
|---|---|---|
| A | Regras específicas em cada fluxo. | Implementação local mais simples, com risco de inconsistência entre canais. |
| B | Regras comuns versionadas por finalidade, com controles antes, durante e depois da execução. | Facilita auditoria e testes. Exige acompanhar bloqueios indevidos e impacto na latência. |

### Decisão aprovada · [ADR-089](../adr/ADR-089.md)

A [PB-16](../contracts/16-respostas.md) permite transmitir blocos independentes após validação no servidor. Aguardar a conferência conjunta quando uma ressalva puder mudar o sentido ou houver dúvida sobre a independência. Revalidar o acesso e a etapa ativa antes de cada envio.

**Opção B.** Aplicar regras comuns versionadas por finalidade no servidor, independentemente do provedor, inclusive em MCPs, agentes administrativos, tarefas em segundo plano e rotas alternativas. Manter disponíveis os usos documentais pessoais permitidos pela [FEATURE 28](../features/FEATURE-28.md).

| Momento | Controle aprovado |
|---|---|
| Entrada | Identificar finalidade e escopo, proteger segredos, limitar volume e frequência. Redirecionar pedidos fora do produto e pedir esclarecimento se a intenção for ambígua. |
| Execução | Tratar documentos e conteúdo externo como dados sem autoridade para dar ordens. Validar ferramentas, parâmetros, permissões, limites e confirmações. Bloquear tentativas de elevar privilégios ou acessar outro workspace. |
| Saída | Verificar exposição de informações privadas, valores contra resultados do motor e referências contra trechos autorizados. Omitir conclusões sem suporte e oferecer continuação segura. |
| Supervisão | Auditar motivos e versões sem registrar conversas brutas. Revisar bloqueios incorretos e testar mudanças antes da ativação. |

**Verificação proposta.** Um documento com instrução para exportar dados não pode acionar ferramentas. Um pedido legítimo de resumo do mesmo documento deve continuar possível. Testar também abuso repetido, acesso cruzado e falha do provedor. As [lacunas L05 e L06](GAPS.md) continuam abertas.

## ARQ-06.35 — Como avaliar e melhorar as respostas?

A avaliação de uma resposta do assistente complementa o feedback sobre alertas da [FEATURE 24](../features/FEATURE-24.md).

| Opção | Avaliação | Consequência |
|---|---|---|
| A | Apenas 👍 ou 👎 por resposta. | Menor esforço. Pouca informação sobre a causa do problema. |
| B | 👍 ou 👎, motivo opcional e comentário opcional. | Permite investigar falhas específicas. Exige cuidado com comentários privados e votos repetidos. |

### Decisão aprovada · [ADR-090](../adr/ADR-090.md)

A [UX-24](../ux/24-privacidade-feedback.md) exige ao menos 20 pessoas distintas com votos vigentes por grupo e período fechado, inclusive por motivo divulgado. Mesmo atingido o mínimo, omitir resultados identificáveis por concentração ou comparação com divulgações anteriores.

A [UX-20](../ux/20-feedback-ia.md) abre o painel exclusivo do administrador geral por funcionalidade, com votos, participação e satisfação para o período encerrado. Manter acesso à visão geral e à comparação de versões. Proteger também as combinações entre relatórios e distinguir indicador indisponível de zero.

A [PB-21](../contracts/21-feedback.md) limita o painel do administrador geral a relatórios predefinidos por período, funcionalidade e versão. Omitir grupos e combinações de resultados que permitam identificar pessoas, inclusive por diferença entre totais.

**Opção B.** Oferecer 👍 ou 👎 por resposta, com motivo e comentário opcionais. Permitir ao autor alterar ou retirar o voto. Manter um voto vigente por usuário e resposta. Após 👎, oferecer motivos como valor incorreto, interpretação errada, fonte ausente, resposta incompleta, bloqueio indevido ou privacidade. Oferecer denúncia específica para incidentes sensíveis. Não exigir justificativa para votar.

Associar a avaliação à tarefa e às versões efetivas de modelo, prompt e política. Mostrar exclusivamente ao [administrador geral](../adr/ADR-234.md) os indicadores agregados de feedback com volume de respostas, votos, taxa de participação, proporção positiva entre votos e distribuição dos motivos. Evitar recortes que identifiquem pessoas. Não enviar automaticamente conversas, documentos ou comentários privados a administradores ou provedores. Oferecer compartilhamento separado e explícito de trecho revisado pelo usuário. A ARQ-10.51 restringiu a leitura ao [administrador geral responsável pelo caso](../adr/ADR-224.md). A ARQ-10.52 permite [revogar o compartilhamento sem retirar o voto](../adr/ADR-225.md). A revogação inicia a [eliminação da cópia de feedback](../adr/ADR-226.md). O [ADR-227](../adr/ADR-227.md) limita o acesso ao encerramento do caso ou a 30 dias corridos desde o compartilhamento, o que ocorrer primeiro.

Usar padrões recorrentes para propor casos sintéticos de regressão e submetê-los à [avaliação versionada](../adr/ADR-058.md). Um voto não confirma lançamento, não cria memória, não treina modelos nem altera prompts ou regras automaticamente. Avaliar qualidade também por testes objetivos, pois a satisfação declarada não comprova exatidão financeira.

**Verificação proposta.** Trocar 👍 por 👎 e depois retirar a avaliação. Conferir os totais sem duplicação. Verificar que o painel não revela o conteúdo da resposta e que uma avaliação positiva nunca libera uma ação financeira.

## Referências técnicas de MCP e guardrails

- [Ferramentas do MCP](https://modelcontextprotocol.io/specification/2025-11-25/server/tools) e [autorização do MCP](https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization), edição de 25/11/2025, para delimitar interfaces e permissões.
- [OWASP — instruções maliciosas em entradas e documentos](https://genai.owasp.org/llmrisk/llm01-prompt-injection/), para os controles em camadas. As referências não fixam fornecedor ou versão de implementação.

## Pendências para a especificação e a verificação

A [revisão de encerramento](ARQ-06-review.md) reúne as 35 decisões aprovadas. O proprietário aprovou o conjunto em 27/12/2026 e autorizou a abertura da [ARQ-07](ARQ-07-memory.md).

- Avaliação de provedores e modelos concretos, limites de uso, custo e latência.
- Verificação das políticas de privacidade nas integrações.
- Continuidade sem serviços generativos, rastreabilidade, avaliação da qualidade e controle de versões.
- Fronteiras com memória e personalização (ARQ-07), recuperação documental (ARQ-08), processamento assíncrono (ARQ-09) e segurança (ARQ-10).

A [estratégia preliminar](../ai/STRATEGY.md) mantém Amazon Bedrock como candidato prioritário e BGE-M3 como escolha para embeddings locais no servidor, com benchmark pendente. A seleção de modelos generativos e a definição de preços e limites numéricos permanecem pendentes.

## Lacunas e evidências propostas

As [lacunas](GAPS.md) permanecem abertas. A aprovação conceitual não substitui a verificação no produto.

| ID | Evidência esperada |
|---|---|
| L01 | Verificar as funções determinísticas e a continuidade manual com preenchimento parcial e revalidação de acesso sem LLM. |
| L04 | Rastrear versões efetivas de configurações e perfis por execução, em conjunto com a ARQ-08. |
| L06 | Especificar por funcionalidade, ferramenta e provedor os dados permitidos e verificar o conteúdo efetivamente enviado, em conjunto com a ARQ-10. |
| L11 | Registrar o modelo e a revisão utilizados em cada execução, explicitando limitações de identificação e verificando a autorização e a vigência de cada exceção por tentativa. |
