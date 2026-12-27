# Glossário técnico e funcional

**Referência conceitual** · v1.78 · 27/12/2026 · [Índice](INDEX.md)

| Termo | Significado no projeto |
|---|---|
| Workspace | Espaço financeiro individual ou compartilhado e unidade principal de isolamento. |
| Conta financeira | Conta ou carteira apresentada ao usuário. |
| Conta de crédito | Relação com o emissor que reúne obrigações e faturas de um ou mais cartões. |
| Cartão | Instrumento físico ou virtual que identifica a origem de uma compra e pode ser substituído sem encerrar a conta de crédito. |
| Limite compartilhado | Capacidade de crédito comum a vários instrumentos ou contas. Tetos individuais restringem o uso e não ampliam o total. |
| Fatura | Conjunto de cobranças, ajustes e créditos de uma conta de crédito em um ciclo. |
| Conta contábil | Classificador interno de débitos e créditos no modelo de partidas dobradas. Pode representar despesa ou obrigação. |
| Operação financeira (`FinancialOperation`) | Referência de negócio que agrupa zero ou mais lançamentos contábeis. |
| Lançamento contábil (`JournalEntry`) | Registro balanceado de um fato reconhecido, persistido atomicamente com duas ou mais partidas. |
| [Partida auxiliar de quantidade](adr/ADR-055.md) | Registro de unidades de um ativo com contrapartida no mesmo ativo. Permite reconstruir a posição da carteira separadamente da avaliação monetária. |
| Partida (`Posting`) | Débito ou crédito individual com conta contábil, valor e moeda. |
| Disponível agora | Recursos próprios de uso imediato após bloqueios, sem crédito ou valores em trânsito. |
| Comprometido até o corte | Valor confirmado ainda a pagar, incluindo vencidos e vencimentos até a data escolhida, inclusive. |
| [Saldo livre até o corte](adr/ADR-041.md) | Disponível agora menos todas as reservas ativas e a parcela dos compromissos do horizonte sem cobertura explícita por essas reservas. Pode ser negativo. |
| Reserva virtual | Destinação de recursos existentes a uma finalidade, com histórico próprio e sem movimentação bancária. |
| Alocação de reserva | Valor destinado a uma reserva em uma conta e na moeda nativa desse saldo. |
| Cobertura de compromisso | Valor explicitamente vinculado entre uma reserva e um compromisso para impedir a dupla dedução. |
| [Instante de referência da análise](adr/ADR-083.md) | Data e hora de início que delimitam os dados conhecidos pela execução, independentemente do período analisado. As permissões são revalidadas a cada acesso. |
| Saldo registrado | Resultado das partidas válidas do ledger para um workspace, uma conta, uma moeda e um corte definidos, incluindo a abertura. |
| Saldo materializado | Resultado derivado mantido para leitura e reconstruível a partir do ledger. Na V1.0, o saldo atual é atualizado na mesma transação PostgreSQL que registra as partidas elegíveis. |
| Ledger | Livro lógico único por workspace que reúne as partidas dos produtos financeiros. Cada recurso preserva suas permissões de acesso. |
| [Fuso financeiro](adr/ADR-048.md) | Fuso regional usado para derivar o dia civil de um instante quando falta a data explícita. Segue a prioridade origem, conta e workspace. |
| Data de efeito | Dia civil determinado pelo motor e persistido no lançamento contábil. Todas as partidas desse lançamento afetam suas contas no mesmo dia. |
| Instante de conhecimento | Momento a partir do qual um fato ou uma correção integra o histórico conhecido pelo sistema. |
| Fluxo de caixa realizado | Entradas e saídas efetivas das contas incluídas no escopo da consulta. |
| Resultado por competência | Receitas menos despesas atribuídas ao período econômico, independentemente da liquidação. |
| Competência | Período ao qual se atribui o fato econômico. |
| Regra de recorrência | Definição versionada da frequência, vigência e valor fixo ou estimado de uma série. |
| Ocorrência | Instância identificável de uma série. Reagendar o vencimento preserva sua identidade. |
| Exceção de recorrência | Alteração específica de uma ocorrência que preserva a regra das demais. |
| Janela móvel | Horizonte configurável em que as ocorrências futuras ficam persistidas. O sistema projeta as mais distantes sob demanda. |
| Plano de parcelamento | Condições e cronograma de uma operação de origem, com histórico das alterações. |
| Parcela | Parte identificável do valor contratado, com vencimento e vínculos próprios. Sua cobrança e sua liquidação podem ocorrer em datas diferentes. |
| Vencimento | Data limite prevista para cumprir a obrigação. |
| [Identidade do criptoativo](adr/ADR-049.md) | Cadastro estável por workspace, reutilizado em várias carteiras. A identificação considera a rede e o identificador próprio do protocolo quando aplicável. O símbolo isolado não determina a identidade. |
| [Carteira de criptoativos](features/FEATURE-32.md) | Cadastro por [local de guarda](adr/ADR-050.md) com extrato próprio e posições em múltiplos ativos e redes. O MyFinance acompanha quantidades e valores sem guardar chaves ou assinar transações. |
| [Posição de investimento](adr/ADR-047.md) | Quantidade de um ativo mantida em determinada data. Sua avaliação monetária pode variar sem movimentação de caixa. O controle geral pertence à futura FEATURE 11. A FEATURE 32 cobre criptoativos na V1.0. |
| Componente financeiro | Parcela identificável da composição econômica de uma operação, como principal, tarifa, imposto ou desconto. |
| Componente incluído | Valor que já integra o total informado pela fonte. |
| Componente adicional | Valor que ajusta o total de referência conforme seu sinal. |
| Componente informativo | Detalhe da evidência que não altera o total nem cria efeito financeiro adicional. |
| Liquidação | Movimento efetivo de pagamento ou recebimento com identidade própria. Pode atender a vários compromissos. |
| Alocação de liquidação | Parte de uma liquidação destinada a reduzir o saldo ajustado de um compromisso. |
| Residual de liquidação | Parte do valor movimentado que ainda requer destinação. Pode existir mesmo com o movimento bancário integralmente conciliado. |
| [Fechamento de período](adr/ADR-042.md) | Proteção opcional por conta até uma data de efeito inclusiva. Mantém consultas autorizadas e exige reabertura justificada para alterações financeiras no período. |
| Estado financeiro | Composição do ciclo de vida, liquidação, vencimento, conciliação e reversão na granularidade aplicável a cada dimensão. |
| [Exclusão lógica](adr/ADR-043.md) | Retirada de um rascunho sem efeitos nem vínculos das consultas operacionais usuais, preservando o registro. |
| Arquivamento | Retirada de uso de um cadastro com preservação de seus vínculos históricos. |
| Cancelamento de compromisso | Retirada do valor que deixou de ser devido do total em aberto, sem gerar pagamento ou apagar liquidações anteriores. |
| Reversão técnica | Lançamento vinculado que neutraliza efeitos contábeis incorretos sem representar fluxo externo real. |
| Lançamento substituto | Registro dos efeitos corretos após a reversão de um erro. |
| Estorno real | Devolução total ou parcial vinculada à operação de origem e reconhecida na data efetiva da devolução. |
| Conciliação | Associação auditável entre movimentos internos e evidências externas por alocação de valores. |
| Alocação de conciliação | Parcela do valor de uma linha externa vinculada a um movimento interno. |
| Residual de conciliação | Montante ainda disponível para alocação em cada lado do vínculo. É distinto do valor pendente de pagamento. |
| Moeda nativa | Unidade em que cada saldo individual é mantido, independentemente da moeda usada na apresentação. |
| Conta técnica de conversão | Contrapartida interna de uma ponta cambial para balancear as partidas daquela moeda. Fica fora dos recursos próprios e do consumo. |
| Escopo de consolidação | Conjunto de recursos selecionados para o indicador e autorizados para o usuário. |
| Moeda de apresentação | Moeda usada para exibir uma consulta. Por padrão, corresponde à referência do workspace. |
| Consolidação parcial | Subtotal das posições que puderam ser avaliadas, com identificação das posições autorizadas sem conversão válida. |
| Triangulação cambial | Derivação de uma taxa por meio de duas referências compatíveis ligadas por uma moeda intermediária autorizada. |
| Cotação defasada | Referência anterior ainda permitida por uma política de contingência específica para a finalidade, o par e o calendário. |
| [Cobertura da média pessoal](adr/ADR-112.md) | Percentual das compras compartilhadas elegíveis para análise de frequência que contribuíram com valor individual confirmado para a média do mesmo período e contexto. |
| Cobertura cambial | Grau de conversão das posições autorizadas no escopo. Uma cobertura completa pode incluir referências defasadas. |
| [Negociação composta de criptoativos](adr/ADR-052.md) | Compra, venda ou troca que vincula a saída, a entrada e as taxas sob uma identidade comum, preservando a unidade e a data de cada efeito. |
| [Escala do criptoativo](adr/ADR-051.md) | Número de casas decimais que define a menor fração admitida para a quantidade do ativo. A cotação e a exibição têm precisão própria. |
| Escala monetária | Número de casas decimais aplicável ao valor de uma moeda em uma operação. |
| ROUND_HALF_EVEN | Arredondamento ao valor mais próximo. Em empate exato, escolhe o resultado cuja última casa mantida é par. |
| Método dos maiores restos | Distribuição das unidades mínimas restantes de um rateio em ordem decrescente das frações descartadas, com desempate estável. |
| Cotação de referência | Valor usado para avaliação ou consolidação, selecionado conforme finalidade, escopo e vigência. |
| Taxa contratada | Condição cambial acordada para a operação. |
| Taxa aplicada | Taxa utilizada na liquidação quando identificada na evidência financeira. |
| Taxa implícita | Relação calculada entre os valores observados. Pode incorporar encargos quando o principal não está discriminado. |
| Ponta de transferência | Efeito na conta de origem ou de destino, com valor, moeda, data de efeito e conciliação próprios. |
| [Cotação automática de criptoativo](adr/ADR-087.md) | Preço de referência obtido de fonte habilitada para um ativo identificado. Aplicável quando não houver preço manual elegível no workspace. |
| [Cotação manual de criptoativo](adr/ADR-054.md) | Preço unitário informado pelo usuário em moeda fiduciária, com fonte e instante de referência. A conversão para a moeda do workspace usa uma taxa cambial separada. |
| [Criptoativo em trânsito](adr/ADR-053.md) | Principal enviado entre carteiras próprias ainda pendente de crédito, devolução ou ajuste comprovado. Integra o patrimônio uma vez e fica fora do disponível. |
| Recursos em trânsito | Valores já enviados e ainda sem crédito confirmado no destino. Ficam separados do saldo disponível para uso imediato. |
| Alocação entre moedas | Vínculo que identifica quanto de uma liquidação em uma moeda reduz um compromisso em outra moeda e qual conversão sustenta essa relação. |
| Resultado cambial realizado | Ganho ou perda gerencial atribuído à parcela convertida ou liquidada em relação à sua base histórica. |
| Resultado cambial não realizado | Diferença de avaliação acumulada da posição ainda aberta em relação à base histórica. Para medir o efeito do período, usa-se a mudança dessa diferença entre cortes. |
| Custo médio ponderado móvel | Custo histórico remanescente dividido pelas unidades da posição. É recalculado a cada aquisição e serve de base para as saídas seguintes. |
| Direção da taxa | Um par orientado de origem para destino indica quantas unidades de destino equivalem a uma unidade de origem. Por exemplo, USD → BRL a 5,00 significa R$ 5,00 por US$ 1. |
| Moedas | A conta tem uma moeda própria. A operação tem a moeda negociada, a liquidação usa a efetivamente movimentada e a referência permite consolidar o workspace. |
| [Vínculo por valor](adr/ADR-045.md) | Parcela de um fato financeiro atribuída a um item planejado, sem gerar nova movimentação. |
| Margem orçamentária | Diferença entre limite planejado e despesa reconhecida no mesmo escopo e período. Pode incluir itens ainda em andamento. |
| [Prévia versionada](adr/ADR-046.md) | Apresentação identificada da ação proposta e dos impactos calculados pelo servidor. A confirmação vale apenas para a versão revisada pelo usuário. |
| [Idempotência](adr/ADR-044.md) | Repetir a mesma intenção identificada preserva o efeito original. |
| Controle híbrido de concorrência | Combinação de versões para detectar edições desatualizadas e bloqueios transacionais curtos para proteger recursos financeiros compartilhados. |
| RLS | Políticas do PostgreSQL que restringem leitura e escrita de linhas conforme o contexto autorizado. |
| [Circuit breaker (disjuntor)](adr/ADR-150.md) | Controle que pausa chamadas à operação externa afetada por falhas recorrentes e limita as chamadas de teste durante a recuperação. O [estado compartilhado](adr/ADR-151.md) preserva a pausa após reinícios. |
| [Aging](adr/ADR-156.md) | Aumento gradual da prioridade efetiva de uma tarefa pelo tempo em que esteve apta a disputar uma vaga compartilhada, até o teto da classe. |
| [Lease](adr/ADR-152.md) | Reserva temporária que identifica qual worker pode executar uma tarefa enquanto a reserva estiver válida. |
| [Heartbeat](adr/ADR-152.md) | Sinal periódico de atividade usado para solicitar a renovação da reserva. O progresso da tarefa é verificado separadamente. |
| [Checkpoint (ponto de retomada)](adr/ADR-153.md) | Registro de uma unidade ou lote concluído com referência ao resultado persistido e às dependências necessárias para validar seu reaproveitamento. |
| Outbox | Registro transacional de eventos para entrega posterior. |
| [Orquestração híbrida](adr/ADR-056.md) | Coordenação de fluxos determinísticos, análises especializadas e etapas propostas por um modelo. O servidor valida e limita cada chamada. |
| [Roteamento por tarefa](adr/ADR-057.md) | Seleção de um modelo avaliado e autorizado para a tarefa e os dados, considerando capacidades, qualidade, disponibilidade, latência e orçamento. |
| [Caso de avaliação versionado](adr/ADR-058.md) | Entrada, contexto e critérios esperados identificados por versão para comparar modelos ou detectar regressões na mesma tarefa. |
| [Aptidão por tarefa](adr/ADR-059.md) | Resultado de uma avaliação que comprova todos os mínimos obrigatórios para uma configuração e tarefa específicas. A ativação em produção e a autorização de cada chamada são verificações distintas. |
| [Ativação de rota de IA](adr/ADR-060.md) | Ato administrativo que permite ao roteador considerar uma configuração aprovada para determinada tarefa e ambiente. Cada chamada continua sujeita às permissões e aos limites vigentes. |
| [Reserva de orçamento de inferência](adr/ADR-061.md) | Estimativa comprometida antes de uma chamada de IA e ajustada pelo consumo apurado. Uma tentativa de custo desconhecido permanece pendente. Não movimenta o patrimônio do usuário. |
| [Conciliação de consumo de IA](adr/ADR-062.md) | Verificação do custo de uma tentativa pendente com evidências individuais. Ajusta a reserva uma única vez e encaminha divergências para revisão. |
| [Perfil de execução de IA](adr/ADR-063.md) | Conjunto versionado de limites aplicáveis a um tipo de tarefa. Subtarefas compartilham o orçamento e o prazo do pedido principal. |
| [Catálogo de ferramentas de IA](adr/ADR-064.md) | Registro versionado em Intelligence das ferramentas, contratos, permissões, limites e efeitos que orientam a seleção em cada etapa. Também chamado Tool Registry. |
| [Contrato de ferramenta](adr/ADR-065.md) | Definição versionada dos campos, tipos, formatos e limites de entrada e saída. O domínio responsável verifica as permissões e as regras de negócio. |
| [Esclarecimento guiado](adr/ADR-066.md) | Interação que completa ou corrige um pedido por escolha entre opções autorizadas ou por texto livre. A confirmação financeira ocorre em uma etapa separada. |
| [Matriz de privacidade](adr/ADR-067.md) | Política versionada que define quais dados podem ser usados, transformados ou bloqueados por tarefa, ferramenta e destino. |
| [Referência temporária](adr/ADR-068.md) | Identificador de curta duração que o servidor associa a um recurso no escopo de um pedido, usuário, workspace, finalidade e provedor. Seu uso exige nova verificação de acesso. |
| [MCP](adr/ADR-086.md) | Model Context Protocol. Protocolo para disponibilizar ferramentas e contexto a aplicações de IA. O MyFinance separa as interfaces administrativas e de usuário, com credenciais e permissões distintas. |
| [Minhas Memórias](adr/ADR-098.md) | Área para pesquisar, revisar, corrigir e excluir memórias autorizadas, distinguindo preferências pessoais globais das vinculadas ao espaço atual. Permite revisar [compras excluídas do aprendizado pessoal](adr/ADR-109.md). |
| [Bloqueio pessoal de sugestões](adr/ADR-099.md) | Escolha reversível que impede sugestões automáticas para uma finalidade e um contexto específicos após excluir uma memória. |
| [Padrão inferido](adr/ADR-091.md) | Regularidade identificada em evidências autorizadas que pode orientar uma sugestão de baixo impacto. Torná-la uma regra permanente exige autorização explícita. |
| [Guardrails](adr/ADR-089.md) | Controles que delimitam o uso da IA, validam entradas e saídas e impedem ações fora das permissões. |
| Embedding | Representação vetorial de um conteúdo, vinculada ao modelo e à revisão. |
| RAG | Geração de uma resposta a partir de trechos autorizados, com referências à origem. |
| [Geração anterior do índice](adr/ADR-121.md) | Geração que já esteve em uso e fica temporariamente reservada para restauração após verificar integridade, compatibilidade, origem e permissões atuais. |
| [Geração do índice em avaliação](adr/ADR-120.md) | Conjunto de trechos e índices do piloto reservado a testes, isolado das consultas dos usuários até a aprovação e a revalidação da origem e das permissões. |
| [OCR seletivo por página](adr/ADR-122.md) | Reconhecimento óptico de caracteres aplicado conforme a legibilidade e a cobertura do texto extraído de cada página. |
| [Data de efeito declarada](adr/ADR-129.md) | Data indicada no documento para o início dos efeitos de uma alteração. Pode diferir da data de assinatura. |
| [Vínculo entre contrato e aditivo](adr/ADR-128.md) | Relação confirmada entre arquivos distintos do mesmo workspace. A vigência de cada informação depende do conteúdo e do período aplicável. |
| [Versão de referência documental](adr/ADR-133.md) | Versão escolhida explicitamente para priorizar nas consultas gerais ao cadastro, sujeita ao acesso atual e à análise de vigência. |
| [Nova versão documental](adr/ADR-132.md) | Revisão incluída por confirmação explícita no histórico do mesmo cadastro, preservando o original e o processamento de cada versão. |
| [Cópia documental independente](adr/ADR-130.md) | Novo cadastro confirmado para um arquivo idêntico, com metadados, vínculos, permissões e histórico próprios. Pode [compartilhar o original físico](adr/ADR-131.md) no mesmo workspace. |
| Perfil documental | Conjunto versionado de parâmetros de processamento e recuperação por tipo documental. |
| ADR | Registro de uma decisão arquitetural, das alternativas e das consequências. |
