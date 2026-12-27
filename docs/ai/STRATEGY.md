# IA e personalização

**Diretrizes preliminares · ARQ-06 e ARQ-07 aprovadas conceitualmente · ARQ-08 em análise** · v1.90 · 27/12/2026 · [Índice](../INDEX.md)

A [orquestração híbrida](../adr/ADR-056.md) foi aprovada. O [roteamento por tarefa](../adr/ADR-057.md) foi aprovado. O [ADR-058](../adr/ADR-058.md) define a avaliação por casos versionados. O [ADR-059](../adr/ADR-059.md) exige mínimos independentes por tarefa. O [ADR-060](../adr/ADR-060.md) separa aptidão técnica e ativação em produção. O [ADR-061](../adr/ADR-061.md) define a reserva prévia do orçamento de inferência. O [ADR-062](../adr/ADR-062.md) define a conciliação de consumo pendente. O [ADR-063](../adr/ADR-063.md) define limites por tarefa. O [ADR-064](../adr/ADR-064.md) define a seleção das ferramentas por etapa. O [ADR-065](../adr/ADR-065.md) define a validação dos contratos de ferramentas. O [ADR-066](../adr/ADR-066.md) define o esclarecimento guiado de ambiguidades. O [ADR-067](../adr/ADR-067.md) exige filtrar o contexto a cada chamada conforme a matriz de privacidade. O [ADR-068](../adr/ADR-068.md) limita as referências temporárias ao pedido. O [ADR-069](../adr/ADR-069.md) prevê a continuidade manual com campos revalidados. O [ADR-070](../adr/ADR-070.md) descarta respostas tardias após o aceite da continuação manual e preserva a conciliação do consumo. O [ADR-071](../adr/ADR-071.md) restringe modelos sem revisão identificável a exceções explícitas de baixo impacto. O [ADR-072](../adr/ADR-072.md) exige expiração automática e renovação explícita dessas exceções. O [ADR-074](../adr/ADR-074.md) exige triagem seguida de avaliação completa por tarefa. O [ADR-075](../adr/ADR-075.md) reserva casos inéditos para a validação final. O [ADR-076](../adr/ADR-076.md) define repetições por risco na avaliação de estabilidade. O [ADR-077](../adr/ADR-077.md) prioriza a escolha explícita, válida e autorizada no pedido atual. O [ADR-078](../adr/ADR-078.md) permite destacar o cartão preferido sem pré-seleção. O [ADR-079](../adr/ADR-079.md) vincula cada afirmação documental relevante às suas fontes. O [ADR-080](../adr/ADR-080.md) orienta a apresentação de divergências entre fontes autorizadas. O [ADR-081](../adr/ADR-081.md) prevê a conferência guiada de comprovantes e lançamentos. O [ADR-082](../adr/ADR-082.md) prevê análises extensas de leitura em segundo plano após aceite. O [ADR-083](../adr/ADR-083.md) fixa o instante de referência no início de cada análise. O [ADR-084](../adr/ADR-084.md) define o reaproveitamento seletivo de resultados intermediários. O [ADR-085](../adr/ADR-085.md) acrescenta o resumo das mudanças verificáveis. O [ADR-086](../adr/ADR-086.md) separa as interfaces MCP administrativas e de usuário. O [ADR-087](../adr/ADR-087.md) prevê coleta diária direta e supervisão por agente administrativo. O [ADR-088](../adr/ADR-088.md) prevê configuração inicial adaptativa com alternativa manual. O [ADR-089](../adr/ADR-089.md) exige guardrails comuns por finalidade independentemente de provedor e modelo. O [ADR-090](../adr/ADR-090.md) define avaliação por resposta, indicadores agregados e revisão das melhorias. A [revisão de encerramento da ARQ-06](../architecture/ARQ-06-review.md) foi aprovada. O [ADR-091](../adr/ADR-091.md) permite sugestões de baixo impacto a partir de padrões inferidos. O [ADR-092](../adr/ADR-092.md) define os critérios de confiança por tarefa. O [ADR-093](../adr/ADR-093.md) exige reavaliar padrões afetados por mudanças ou vencimento. O [ADR-094](../adr/ADR-094.md) permite estender orientações de apresentação à conversa por solicitação explícita. O [ADR-095](../adr/ADR-095.md) permite um padrão pessoal global com exceções de apresentação por workspace. O [ADR-096](../adr/ADR-096.md) permite compartilhar regras de classificação mediante publicação explícita. O [ADR-097](../adr/ADR-097.md) permite salvar uma preferência pessoal para o mesmo conflito mediante aceite separado. O [ADR-098](../adr/ADR-098.md) reúne a gestão das memórias na central e nos controles contextuais. O [ADR-099](../adr/ADR-099.md) permite bloquear sugestões automáticas por finalidade e contexto ao excluir uma memória. Remover o bloqueio em Minhas Memórias preserva a exclusão. O [ADR-100](../adr/ADR-100.md) permite atender ao pedido explícito para um item e exige informar que o bloqueio continua ativo. O [ADR-101](../adr/ADR-101.md) define prioridade e desempate por tarefa para as memórias opcionais que couberem após reservar espaço para os dados indispensáveis. O [ADR-102](../adr/ADR-102.md) exige aguardar um intervalo por tipo antes de repetir a mesma sugestão ignorada pelo usuário no mesmo workspace e contexto. O [ADR-103](../adr/ADR-103.md) limita a apresentação a uma sugestão proativa opcional por interação, sem iniciar intervalos para propostas ocultas. O [ADR-104](../adr/ADR-104.md) permite pausar sugestões proativas por usuário e workspace até a retomada manual, sem acumular propostas. O [ADR-105](../adr/ADR-105.md) permite suspender o aprendizado pessoal por workspace independentemente das sugestões. As atividades do período continuam excluídas das inferências após a retomada. O [ADR-106](../adr/ADR-106.md) exclui a compra do aprendizado se a ocorrência ou o primeiro registro no workspace cair na suspensão. O [ADR-107](../adr/ADR-107.md) usa o primeiro registro efetivo de cada compra importada e preserva essa data na conciliação e na reimportação. O [ADR-108](../adr/ADR-108.md) permite excluir uma compra do aprendizado pessoal, reavaliar os padrões afetados e desfazer a escolha. O [ADR-109](../adr/ADR-109.md) permite revisar essas exclusões em Minhas Memórias e no lançamento, com aviso sobre restrições que permanecerão após a reversão. O [ADR-110](../adr/ADR-110.md) exige uma escolha explícita e privada de cada membro para incluir uma compra compartilhada no próprio aprendizado. O [ADR-111](../adr/ADR-111.md) restringe o uso monetário à parte individual confirmada e autorizada. Sem ela, somente dados não monetários podem orientar hábitos pessoais. O [ADR-112](../adr/ADR-112.md) exige explicar a cobertura das médias pessoais com contagens e percentual quando as bases forem autorizadas e comparáveis. O [ADR-113](../adr/ADR-113.md) condiciona a variação entre médias pessoais à comparabilidade das bases e à suficiência das evidências. O proprietário aprovou a [revisão das 23 decisões da ARQ-07](../architecture/ARQ-07-review.md). O [ADR-114](../adr/ADR-114.md) restringe documentos de tipo incerto à busca textual autorizada, sem embeddings, pesquisa semântica ou RAG até a confirmação. O [ADR-115](../adr/ADR-115.md) exige validar a confiança e as evidências de identificação por tipo antes de aceitar a classificação automática. O [ADR-116](../adr/ADR-116.md) exige revisão humana da divisão de PDFs e referências às páginas originais. O [ADR-117](../adr/ADR-117.md) permite reutilizar apenas etapas compatíveis após correção de tipo e impede o uso de resultados superados na busca e no RAG. O [ADR-118](../adr/ADR-118.md) exige aprovação administrativa do plano de atualização do acervo antes da execução gradual dos lotes. O [ADR-119](../adr/ADR-119.md) exige um lote piloto representativo em atualizações de grande impacto e condiciona a expansão automática ao atendimento dos critérios do plano. O [ADR-120](../adr/ADR-120.md) isola os resultados do piloto da busca e do RAG dos usuários até a aprovação e a revalidação de versões e permissões. O [ADR-121](../adr/ADR-121.md) reserva temporariamente a geração anterior para restauração após revalidar a origem, a compatibilidade e as permissões atuais. O [ADR-122](../adr/ADR-122.md) define OCR seletivo por página, com preservação da origem e sinalização de trechos incertos. O [ADR-123](../adr/ADR-123.md) isola campos incertos e suspende conclusões dependentes até a revalidação. A revisão documental preserva a exigência de confirmação financeira independente. O [ADR-124](../adr/ADR-124.md) preserva a correção humana compatível e exige nova revisão se a origem ou o significado do campo mudar. O [ADR-125](../adr/ADR-125.md) exige evidências de continuidade para reconstruir tabelas e referências a todas as páginas de cada linha. O [ADR-126](../adr/ADR-126.md) permite localizar blocos de linhas e restringir o contexto às movimentações pertinentes, mantendo os cálculos no motor financeiro. O [ADR-127](../adr/ADR-127.md) orienta recuperar cláusulas relacionadas da mesma versão, interromper ciclos e citar as fontes autorizadas. O [ADR-128](../adr/ADR-128.md) exige confirmação do vínculo entre contrato e aditivo e análise separada da vigência com fontes autorizadas. O [ADR-129](../adr/ADR-129.md) organiza o histórico contratual por cláusula e assunto, com datas de efeito, fontes e incertezas. O [ADR-133](../adr/ADR-133.md) prioriza a versão de referência autorizada nas consultas gerais, preservando pesquisas históricas e comparações. O [ADR-134](../adr/ADR-134.md) define estratégias versionadas por perfil para consultas exatas, conceituais e mistas. Em caso de intenção incerta, aplicar a estratégia padrão do perfil sem relaxar filtros explícitos. O [ADR-135](../adr/ADR-135.md) permite consolidar sobreposições comprovadas no contexto da IA, preservando as partes exclusivas e suas fontes. O [ADR-136](../adr/ADR-136.md) orienta a recuperação seletiva de trechos vizinhos por perfil e exige indicar lacunas relevantes. O [ADR-137](../adr/ADR-137.md) prioriza evidências por fonte e critério em comparações explícitas e exige identificar lacunas. O [ADR-138](../adr/ADR-138.md) permite reformular a consulta apenas para a fonte e o critério pendentes, respeitando o perfil e os limites da tarefa. O [ADR-139](../adr/ADR-139.md) inclui pares de cenários com trechos semelhantes para avaliar a recuperação, a interpretação e as citações com e sem evidência suficiente. O [ADR-140](../adr/ADR-140.md) mantém os resultados individuais e calcula a taxa de acerto sobre os pares conclusivos, com indicação da cobertura. O [ADR-141](../adr/ADR-141.md) acrescenta a comparação nos pares conclusivos comuns às configurações selecionadas. O [ADR-142](../adr/ADR-142.md) separa segurança e qualidade ao avaliar resumos com e sem instruções indevidas. O [ADR-143](../adr/ADR-143.md) prevê verificar as versões da estratégia de busca e a origem do índice após uma mudança controlada e sua reversão. As diretrizes a seguir orientam a análise.

## 11.1. Provedores

Amazon Bedrock é o candidato prioritário de produção. O [ADR-073](../adr/ADR-073.md) determina começar a avaliação por seus candidatos elegíveis e ampliar a comparação por tarefa quando houver lacunas de capacidade, qualidade, custo, latência ou necessidade de contingência independente.

**Utilizar abstração de provedores para viabilizar**

- Amazon Bedrock.
- OpenAI API.
- Anthropic direta, se necessário.
- Ollama.
- LM Studio.
- Outros provedores futuros.

A disponibilidade de modelos, custos e recursos deverá ser
verificada na documentação oficial no momento da definição.

Não considerar válidos automaticamente os nomes ou preços de
modelos mencionados nas conversas iniciais.

Não existem modelos generativos específicos definitivamente
selecionados ou benchmarks executados.

O Bedrock poderá ser integrado por Boto3, Converse,
ConverseStream e InvokeModel conforme a capacidade do modelo.

## 11.2. Embeddings

**Modelo escolhido pelo usuário**

BAAI/bge-m3

Execução self-hosted na infraestrutura do servidor.

**Características de referência**

- Aproximadamente 569 milhões de parâmetros.
- 1.024 dimensões para embeddings densos.
- Contexto máximo de 8.192 tokens.
- Multilíngue.
- Suporte a modalidades densas, esparsas e multivetoriais.

**Biblioteca candidata**

- FlagEmbedding.

Utilização inicial de CPU.
GPU não será contratada sem justificativa por benchmarks.

Manter preferencialmente uma única cópia carregada do modelo.

**Controlar**

- Concorrência.
- Processamento em lote.
- Uso de RAM.
- Latência.
- Cache.
- Deduplicação.
- Revisão do modelo.
- Reindexação.

O custo total self-hosted deverá ser comparado com APIs externas.

## 11.3. Componentes lógicos de IA propostos

- AI Orchestrator.
- LLM Router.
- Context Manager.
- Memory Manager.
- [Tool Registry](../adr/ADR-064.md).
- RAG Engine.
- Insight Engine.
- AI Governance.
- Evaluation Engine.

Esses componentes não precisam ser microsserviços. A orquestração, o roteamento, a avaliação por tarefa e o catálogo de ferramentas foram aprovados. Os demais componentes permanecem propostos.

## 11.4. Uso inteligente de recursos

**Regras determinísticas**

- Cálculos.
- Saldos.
- Limites.
- Recorrências.
- Alertas objetivos.

**Algoritmos e estatística**

- Tendências.
- Sazonalidade.
- Anomalias.
- Análise comportamental.
- Estimativas.

**IA generativa**

- Interpretação.
- Extração de informações.
- Resumos.
- Planejamento assistido.
- Explicações.
- Recomendações.
- Interações personalizadas.

Usar regras aprendidas antes de acionar LLMs para tarefas
repetitivas quando houver confiança suficiente.

Evitar custos desnecessários com inferência.

## 11.5. Ferramentas financeiras da IA

**Exemplos conceituais**

- get_account_balances
- get_monthly_expenses
- get_budget_status
- get_future_commitments
- get_financial_goals
- forecast_cash_flow
- simulate_purchase
- detect_spending_anomalies
- prepare_transaction

A IA consumirá serviços autorizados do domínio. O [ADR-046](../adr/ADR-046.md) define a preparação de ações financeiras. O servidor calcula a prévia e revalida a versão confirmada pelo usuário antes de executar. Os nomes das ferramentas continuam conceituais.

Não permitir acesso arbitrário do LLM ao banco.
Não permitir execução irrestrita de SQL pelo LLM.

O servidor revalida permissões e limites a cada chamada, inclusive nas subtarefas.
