# ARQ-06 — Arquitetura de inteligência artificial

**Em análise · ARQ-06.01 a ARQ-06.04 aprovadas · ARQ-06.05 pendente** · v1.4 · 26/12/2026 · [Índice](../INDEX.md)

## Ponto de partida aprovado

A [ARQ-05](ARQ-05-review.md) foi aprovada conceitualmente. A aplicação controla a orquestração e o acesso aos dados. O domínio Intelligence interpreta e coordena chamadas aos contratos públicos dos oito domínios, respeitando as [REV-03 a REV-08](REVIEW.md). O LLM não acessa diretamente o banco, calcula valores financeiros ou executa alterações.

Financial calcula saldos e efeitos financeiros. Planning calcula projeções e simulações. Analytics fornece indicadores. Identity participa da autorização. Documents fornece conteúdo autorizado conforme os [perfis documentais](../ai/PROFILES.md). Automation agenda tarefas e entrega notificações. Administration mantém configurações e governança. A autorização do workspace e de cada recurso se aplica também a dados derivados, memórias, documentos e workers.

O [ADR-046](../adr/ADR-046.md) exige prévia versionada e confirmação explícita para mudanças financeiras sugeridas. O servidor revalida permissões e impactos, pede nova confirmação se os efeitos mudarem e aplica [idempotência](../adr/ADR-044.md). As operações determinísticas permanecem disponíveis sem o LLM externo.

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

**Pendente de aprovação.** O [ADR-059](../adr/ADR-059.md) define aptidão por tarefa. A decisão agora é como ativar a configuração avaliada. As duas opções mantêm a validação de permissões, capacidades e orçamento a cada chamada conforme o [ADR-057](../adr/ADR-057.md).

| Opção | Habilitação | Consequência |
|---|---|---|
| A · Automática | A aprovação torna a versão elegível para uso imediato conforme a política de roteamento vigente. | Menos etapas operacionais. Uma nova versão pode começar a receber pedidos antes da revisão do impacto em produção. |
| B · Ativação explícita | Um administrador autorizado revisa a evidência e ativa a versão para a tarefa e o ambiente escolhidos. | Permite controlar a entrada em produção e auditar a decisão. Exige uma etapa administrativa por mudança. |

### Recomendação para validação

**Opção B.** Separar o resultado da avaliação do estado de ativação. Na [FEATURE 31](../features/FEATURE-31.md), apresentar o modelo, a revisão conhecida, a tarefa, as versões avaliadas, os resultados e os limites aplicáveis. Antes de ativar, revalidar a aptidão da configuração exata e registrar responsável, instante, ambiente e versão da política. Uma ativação não concede acesso a novos dados.

Bloquear imediatamente uma rota suspensa, inclusive como alternativa. Permitir retorno à versão anterior somente se ainda estiver aprovada, autorizada e compatível. Sem alternativa elegível, preservar os resultados determinísticos e informar a limitação. Uma ativação administrativa não substitui a [confirmação de ações financeiras](../adr/ADR-046.md).

### Exemplo proposto

Uma nova versão foi aprovada para classificar despesas, mas a avaliação de explicações de projeções ficou inconclusiva. O administrador pode ativar apenas a classificação. A explicação continua na versão anterior se ainda for elegível. Sem essa versão, Planning continua fornecendo a projeção calculada.

## Pauta proposta para as próximas decisões

- Avaliação de provedores e modelos concretos, limites de uso, custo e latência.
- Contratos de ferramentas, tratamento de ambiguidades, dados mínimos por finalidade e proteção de informações privadas.
- Continuidade sem serviços generativos, rastreabilidade, avaliação da qualidade e controle de versões.
- Fronteiras com memória e personalização (ARQ-07), recuperação documental (ARQ-08), processamento assíncrono (ARQ-09) e segurança (ARQ-10).

A [estratégia preliminar](../ai/STRATEGY.md) mantém Amazon Bedrock como candidato prioritário e BGE-M3 como escolha para embeddings locais no servidor, com benchmark pendente. Nenhum modelo generativo, preço ou limite numérico foi aprovado nesta abertura.

## Lacunas e evidências propostas

As [lacunas](GAPS.md) permanecem abertas. A aprovação conceitual não substitui a verificação no produto.

| ID | Evidência esperada |
|---|---|
| L01 | Verificar o comportamento das funções determinísticas com o LLM indisponível. |
| L04 | Rastrear versões efetivas de configurações e perfis por execução, em conjunto com a ARQ-08. |
| L06 | Documentar quais dados cada funcionalidade pode enviar a cada provedor, em conjunto com a ARQ-10. |
| L11 | Registrar o modelo e a revisão utilizados em cada execução, explicitando limitações de identificação. |
