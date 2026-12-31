# ARQ-09 — Eventos e processamento assíncrono

**Aprovada conceitualmente · 30 de 30 decisões** · v1.38 · 31/12/2026 · [Índice](../INDEX.md)

## Ponto de partida aprovado

O proprietário aprovou o [encerramento da ARQ-08](ARQ-08-review.md) e autorizou a abertura desta arquitetura em 27/12/2026.

- A [ARQ-04, seções 9.8 e 9.9](ARQ-04-data.md), o [ADR-008](../adr/ADR-008.md) e o [ADR-009](../adr/ADR-009.md) estabelecem a fila persistente no PostgreSQL e o Transactional Outbox. A operação e o evento crítico são gravados na mesma transação. O dispatcher encaminha os eventos posteriormente. Pode haver reentrega. Cada consumidor deve evitar repetir o efeito de um evento já aplicado, conforme a [REV-08](REVIEW.md).
- A [MD-18](../data-model/18-filas.md) consolidou as filas lógicas em `automation.jobs` e separou as tentativas em `automation.job_attempts` e as entregas por evento e consumidor em `automation.event_deliveries`.
- A [REV-01](REVIEW.md) prevê inicialmente um worker consolidado com filas lógicas para documentos, importações, IA, automações, eventos e notificações. Limitar a concorrência por fila e reservar capacidade para tarefas prioritárias. Servidor, agendador e serviço de embeddings permanecem separados. A reserva de trabalho usa transações curtas e prazo de posse da tarefa. Evitar bloqueios durante operações demoradas.
- A [ARQ-03, seção 8.8](ARQ-03-grpc.md) preserva tarefas aceitas após a desconexão do cliente e prevê consulta, acompanhamento, cancelamento e nova tentativa. Distinguir o histórico de progresso de uma tarefa dos eventos de negócio da [ARQ-01](ARQ-01-solution.md).
- Respeitar os contratos públicos dos oito domínios e as [REV-03 e REV-04](REVIEW.md). Revalidar no servidor o acesso ao workspace e ao recurso, inclusive nos workers. Preservar a separação entre [MCPs administrativos e do usuário](../adr/ADR-086.md). Cálculos e efeitos financeiros seguem a [ARQ-05](ARQ-05-financial.md). Propostas financeiras da IA continuam sujeitas à [confirmação do usuário](../adr/ADR-046.md).

A [PB-19](../contracts/19-reconexao.md) recupera o estado atual das tarefas e os avisos relevantes individualmente. Reconectar não repete comandos nem marca mensagens como lidas. Preservar as entregas obrigatórias de cada consumidor conforme o [ADR-146](../adr/ADR-146.md).

## ARQ-09.01 — Quais eventos precisam ser processados em ordem?

Um lançamento é alterado e depois estornado. Um consumidor recebe primeiro o estorno e, mais tarde, a alteração ainda inédita para ele. Eliminar duplicatas não impede que ele aplique uma alteração antiga sobre o estado estornado. Enquanto isso, há eventos de outros lançamentos prontos para processamento.

| Opção | Escopo da ordem | Consequência |
|---|---|---|
| A · Por workspace | Cada consumidor aplica em sequência os eventos do workspace que lhe dizem respeito. | Simplifica o acompanhamento da ordem, mas uma falha pode atrasar recursos independentes do mesmo workspace. |
| B · Por recurso e consumidor | O domínio identifica a sequência de mudanças que precisam manter ordem entre si. Cada consumidor respeita essa sequência por recurso dentro do escopo autorizado. | Permite processar recursos independentes em paralelo. Exige identificar dependências, versões e lacunas. |

### Decisão aprovada · [ADR-144](../adr/ADR-144.md)

**Opção B.** Para mudanças de um lançamento, usar o workspace, o domínio, o tipo e o identificador do recurso para delimitar a sequência. O domínio registra a posição da mudança junto com o evento na transação de origem. O consumidor distingue a identidade do evento, usada para reconhecer reentregas, da posição na sequência, usada para evitar regressões. A ordem de chegada e o horário de recebimento não determinam a ordem de negócio.

Se o consumidor precisa de cada transição, aguardar ou recuperar o antecedente necessário antes de aplicar a mudança seguinte. Se precisa apenas do estado atual, permitir a consulta ao estado autorizado no domínio de origem, sem substituir uma versão mais recente por uma anterior. Considerar apenas as dependências relevantes para aquele consumidor. Uma assinatura parcial pode omitir eventos por definição.

Para uma operação indivisível que afete vários recursos, como uma transferência, preservar a atomicidade no domínio de origem e usar o evento da operação concluída. A ordem por recurso, sozinha, não garante consistência entre contas. A decisão mantém a infraestrutura aprovada e não exige um novo serviço.

### Verificações propostas

- Entregar alteração e estorno fora de ordem e repetir a entrega. Verificar a sequência exigida, a ausência de efeito duplicado e a preservação do estado estornado.
- Interromper o processamento de um lançamento e verificar se outro lançamento independente no mesmo workspace continua avançando.
- Conferir que dois consumidores do mesmo evento controlam seu progresso separadamente e que um evento fora da assinatura não causa espera indefinida.

## ARQ-09.02 — Como recuperar um evento anterior obrigatório?

Um consumidor que precisa registrar cada transição recebeu a criação e o estorno de um lançamento. A alteração intermediária, exigida pelo contrato, ainda não chegou. Consultar apenas o estado estornado não permite reconstruir a alteração.

| Opção | Tratamento da lacuna | Consequência |
|---|---|---|
| A · Aguardar a reentrega | Manter o estorno pendente e aguardar as tentativas normais de entrega. Encaminhar para revisão ao atingir o limite. | Evita consultas adicionais, mas prolonga a espera se a entrega normal não recuperar a alteração. |
| B · Recuperação direcionada | Após uma espera limitada, solicitar ao domínio de origem o evento necessário pelo contrato público, se disponível. | Pode resolver a lacuna sem intervenção manual, mas exige controle de tentativas e tratamento de entregas simultâneas. |

### Decisão aprovada · [ADR-145](../adr/ADR-145.md)

**Opção B.** Confirmar primeiro que o antecedente pertence à assinatura e ainda está ausente. Suspender apenas a sequência afetada para aquele consumidor, sem manter bloqueios no banco. Revalidar as permissões e limitar as tentativas. Se a entrega normal e a recuperação coincidirem, aplicar o efeito uma única vez conforme o [ADR-144](../adr/ADR-144.md).

Se a origem não puder fornecer o evento, preservar a pendência e sinalizar a necessidade de revisão autorizada. Evitar inventar a transição ou pular uma etapa obrigatória. O [Transactional Outbox](../adr/ADR-009.md) não pressupõe retenção histórica ilimitada. Disponibilidade do histórico, prazos e limites de tentativas ainda dependem de especificação.

## ARQ-09.03 — Por quanto tempo manter eventos disponíveis para recuperação?

Um consumidor precisa de cada alteração de um lançamento. Outro usa apenas o estado atual de um documento. Se ambos ficarem indisponíveis, o primeiro pode precisar de uma transição histórica específica, enquanto o segundo pode consultar a versão vigente autorizada.

| Opção | Retenção para recuperação após a entrega | Consequência |
|---|---|---|
| A · Prazo comum | Aplicar uma janela operacional uniforme aos eventos elegíveis. | Simplifica a limpeza e o monitoramento, mas pode guardar dados além do necessário ou deixar consumidores sem histórico suficiente. |
| B · Prazo por categoria de evento | Considerar quais consumidores exigem cada transição, o tempo de recuperação necessário e a sensibilidade dos dados. | Permite adequar a retenção à finalidade, mas exige manter e revisar os critérios de cada categoria. |

### Decisão aprovada · [ADR-146](../adr/ADR-146.md)

**Opção B.** Definir a janela por categoria com base nas dependências dos consumidores. Preservar apenas os dados necessários à recuperação autorizada. Quando uma referência a uma versão histórica disponível for suficiente, evitar copiar o conteúdo do recurso. Se a janela expirar e a origem não puder fornecer uma transição obrigatória, aplicar a [revisão prevista no ADR-145](../adr/ADR-145.md).

Distinguir a janela de recuperação após entrega das regras para entregas pendentes, controle de duplicatas, registros financeiros oficiais e auditoria. A expiração dessa janela não autoriza descartar entregas pendentes. Respeitar as regras de privacidade e exclusão a detalhar na ARQ-10. Os prazos numéricos e o armazenamento dependem de especificação e avaliação de volume e custo.

## ARQ-09.04 — Como acompanhar as entregas de um evento a vários consumidores?

Um evento de estorno interessa a dois consumidores. O primeiro atualiza um indicador e o segundo precisa avaliar um alerta. Se apenas o segundo falhar, como localizar a pendência e retomar o trabalho sem repetir o efeito já concluído?

| Opção | Registro de progresso | Consequência |
|---|---|---|
| A · Posição por sequência e exceções | Cada consumidor registra até onde avançou em cada sequência e mantém as pendências à parte. | Pode reduzir o número de registros, mas exige reconstruir a situação de cada entrega a partir das posições, assinaturas e exceções. |
| B · Registro por evento e consumidor | Registrar cada entrega prevista com seu estado, tentativas e resultado. | Facilita identificar o que falta e repetir somente a entrega afetada, mas o volume de registros cresce com o número de consumidores. |

### Decisão aprovada · [ADR-147](../adr/ADR-147.md)

**Opção B.** Manter uma identidade estável para cada combinação de evento e consumidor no escopo autorizado. Registrar as tentativas sem criar uma nova obrigação a cada reentrega. Preservar a [ordenação por recurso](../adr/ADR-144.md) e proteger as [pendências contra limpeza prematura](../adr/ADR-146.md). Uma falha no segundo consumidor mantém a entrega dele pendente sem reabrir a do primeiro.

Na [UX-39](../ux/39-lembretes-documentais.md), diante de evidências autorizadas de datas divergentes para o mesmo evento, suspender apenas o envio afetado e emitir um aviso privado de revisão. Oferecer manter a data, alterá-la ou cancelar o lembrete, sem pré-seleção. Preservar os demais eventos. Consolidar repetições por destinatário, lembrete e revisão da divergência. A confirmação invalida tarefas da versão anterior. Revalidar a versão e o acesso antes de entregar.

Na [UX-41](../ux/41-gastos-incomuns.md), reunir os motivos válidos antes da entrega. Serializar por espaço, destinatário e compra estável. Revalidar dados e permissões antes de enviar e ao abrir. Não duplicar o aviso ao receber outra evidência da mesma compra.

Na [UX-32](../ux/32-alertas-planejamento.md), serializar a atualização da ocorrência por destinatário, espaço, recurso, condição e período. Revalidar as versões de Planning e as permissões. Confirmar estado, revisão e evento de saída atomicamente. Uma leitura atrasada não suprime o desvio confirmado.

Na [UX-31](../ux/31-alertas-cripto.md), a ativação e a atualização de preço podem chegar como eventos distintos para a mesma condição. Serializar por regra e versão, atualizar o estado e registrar a ocorrência e a saída atomicamente conforme a [PB-37](../contracts/37-alertas.md).

Reutilizar o PostgreSQL aprovado na [ARQ-04](ARQ-04-data.md). Avaliar volume de escrita e custo de armazenamento antes de definir a estrutura física. O registro de entrega por si só não impede efeitos duplicados se houver falha entre a execução e a confirmação. Aplicar a [REV-08](REVIEW.md), inclusive aos efeitos externos.

## ARQ-09.05 — Como confirmar um efeito local sem duplicá-lo após uma falha?

Um consumidor incrementa um contador de documentos indexados no PostgreSQL. O worker para após gravar o incremento e antes de marcar a [entrega](../adr/ADR-147.md) como concluída. Na retomada, como impedir que o mesmo evento incremente o contador novamente?

| Opção | Confirmação de efeitos locais | Consequência |
|---|---|---|
| A · Confirmação separada | Gravar o efeito com uma chave única de idempotência na primeira transação. Confirmar a entrega em outra transação, consultando essa chave na retomada. | Permite separar as gravações, mas exige reconciliar entregas pendentes com efeitos já aplicados. |
| B · Confirmação na mesma transação | Quando o efeito e a entrega puderem compartilhar uma transação curta, validar a entrega, aplicar o efeito e registrar a conclusão juntos. | Evita a divergência entre as duas gravações, mas exige coordenar o acesso concorrente e limitar o tempo de bloqueio. |

### Decisão aprovada · [ADR-148](../adr/ADR-148.md)

**Opção B.** Para efeitos locais compatíveis com a mesma transação PostgreSQL, verificar a autorização, a [ordem exigida](../adr/ADR-144.md) e a identidade da entrega. Garantir que apenas uma tentativa possa aplicar o efeito. Se a transação falhar, desfazer ambas as gravações. Se a confirmação da transação se perder, consultar o estado persistido antes de repetir o trabalho.

Respeitar os contratos públicos dos domínios e as transações curtas da [ARQ-04](ARQ-04-data.md). Manter operações demoradas e chamadas externas fora da transação. O envio a provedores externos requer tratamento próprio conforme a [REV-08](REVIEW.md).

## ARQ-09.06 — Como tratar um resultado incerto em chamadas externas?

Um worker solicita o envio de uma notificação. A conexão cai antes de receber a resposta. O provedor pode ter aceitado a solicitação. A [transação local](../adr/ADR-148.md) não permite concluir se houve aceite externo. Reenviar sem verificar pode duplicar a notificação.

| Opção | Tratamento da incerteza | Consequência |
|---|---|---|
| A · Revisão manual | Suspender o reenvio e encaminhar todo resultado incerto para revisão autorizada. | Simplifica a integração, mas pode atrasar notificações e gerar trabalho manual mesmo quando há confirmação disponível. |
| B · Verificação conforme o provedor | Consultar o resultado quando possível e permitir nova tentativa apenas com evidência de que a operação não foi aceita ou com garantia válida de idempotência. | Pode resolver casos automaticamente, mas exige conhecer as garantias e os limites de cada integração. |

### Decisão aprovada · [ADR-149](../adr/ADR-149.md)

**Opção B.** Registrar a identidade da operação antes da chamada e preservar a mesma intenção nas tentativas. Se o provedor confirmar o aceite, registrar esse resultado sem reenviar. Distinguir o aceite pelo provedor da entrega ao destinatário. Uma consulta sem resultado pode ser inconclusiva.

Quando a repetição depender de idempotência, reutilizar a mesma chave e os mesmos parâmetros dentro do escopo e do prazo garantidos pelo provedor. Revalidar as permissões e limitar tentativas. Se persistir a dúvida e não houver garantia válida, suspender o reenvio e encaminhar para revisão autorizada. Aplicar a [REV-08](REVIEW.md) e manter as chamadas fora de transações do banco. As garantias de cada integração dependem de verificação na especificação.

## ARQ-09.07 — Como coordenar tentativas durante uma indisponibilidade externa?

Várias tarefas consultam a mesma integração de cotações. Quando ela fica indisponível, cada tarefa pode respeitar seu próprio intervalo e, ainda assim, o conjunto gerar muitas chamadas sem sucesso.

| Opção | Coordenação | Consequência |
|---|---|---|
| A · Por tarefa | Cada tarefa aguarda intervalos progressivos com variação aleatória e respeita seu limite de tentativas. | Simplifica o controle, mas o volume de chamadas durante uma falha cresce com a fila. |
| B · Por tarefa e por operação da integração | Além dos limites individuais, suspender temporariamente chamadas à operação afetada após falhas recorrentes e testar a recuperação com poucas chamadas. | Reduz a pressão durante falhas prolongadas, mas exige coordenar os workers e evitar pausas indevidas. |

### Decisão aprovada · [ADR-150](../adr/ADR-150.md)

**Opção B.** Aplicar o padrão de disjuntor (circuit breaker) no escopo da falha. Uma credencial inválida de um workspace não deve suspender a integração dos demais. Distinguir erros de entrada, restrições de cota e indisponibilidade compartilhada. Preservar os limites da [fila](ARQ-04-data.md) e da [comunicação gRPC](ARQ-03-grpc.md).

Durante a pausa, liberar os workers para outras tarefas e respeitar os prazos originais. Usar consultas seguras ou chamadas já autorizadas e elegíveis para testar a recuperação. Retomar gradualmente se houver sucesso ou renovar a pausa em caso de falha. A recuperação do serviço não resolve o [resultado incerto](../adr/ADR-149.md) de uma operação anterior. Nunca reenviar uma operação incerta como teste. Definir limites e intervalos após avaliar os cenários da [L12](GAPS.md), sem pressupor um novo serviço.

## ARQ-09.08 — Onde manter o estado do circuit breaker?

Uma integração está em pausa e o processo do worker reinicia. Se o estado da pausa se perder, as tarefas acumuladas podem voltar a chamar o provedor antes do momento previsto. Se houver vários processos, cada um pode tentar testar a recuperação ao mesmo tempo.

| Opção | Coordenação | Consequência |
|---|---|---|
| A · Memória do processo | Compartilhar o estado entre as tarefas do worker consolidado da [REV-01](REVIEW.md). | Evita consultas adicionais ao banco, mas o estado se perde no reinício e processos distintos podem tomar decisões divergentes. |
| B · Estado compartilhado no PostgreSQL | Persistir por operação e escopo da falha o estado, o prazo da pausa e as permissões temporárias para testes. | Preserva a pausa após reinícios e permite limitar os testes em conjunto, mas acrescenta acessos ao banco e pode gerar contenção. |

### Decisão aprovada · [ADR-151](../adr/ADR-151.md)

**Opção B.** Reutilizar o [PostgreSQL](ARQ-04-data.md). Coordenar as mudanças de estado e a reserva de chamadas de teste em transações curtas. Liberar os bloqueios antes da chamada externa e fazer a reserva expirar se o worker parar. Distinguir as rodadas de recuperação para impedir que uma resposta atrasada encerre uma pausa mais recente.

Usar identificadores de escopo sem armazenar credenciais. Medir o impacto no banco e verificar reinícios, concorrência e respostas tardias nos cenários das [lacunas L02 e L12](GAPS.md). A estrutura física e os intervalos ainda dependem de especificação.

## ARQ-09.09 — Como manter a reserva de uma tarefa longa?

A [fila PostgreSQL](../adr/ADR-008.md) já prevê uma reserva temporária de execução (lease). Durante o OCR de um documento extenso, a reserva pode vencer enquanto o worker ainda trabalha. Uma reserva muito longa, por outro lado, atrasa a retomada se o worker parar. Esta decisão trata da posse da tarefa na fila, separada da reserva de vagas de teste do disjuntor.

| Opção | Duração da reserva | Consequência |
|---|---|---|
| A · Prazo fixo por tipo de tarefa | Definir a validade no início de cada tentativa, sem renovação. | Reduz escritas no banco, mas exige estimar a duração e pode levar à repetição de etapas demoradas. |
| B · Reserva renovável | Permitir que o worker renove a reserva vigente enquanto a execução estiver autorizada, ativa e dentro dos limites. | Permite acomodar durações variáveis e recuperar tarefas abandonadas, mas exige escritas periódicas e proteção contra renovações indevidas. |

### Decisão aprovada · [ADR-152](../adr/ADR-152.md)

**Opção B.** Usar uma identidade própria por reserva. Renovar em transação curta somente se a reserva ainda for a vigente, estiver válida e a tarefa continuar elegível. Respeitar cancelamento, autorização e prazo máximo da execução. Limitar o tempo sem progresso por tipo de tarefa para impedir que um worker travado retenha a reserva indefinidamente.

Se outro worker assumir a tarefa, impedir que o anterior renove a reserva ou publique resultados locais fora de prazo. Preservar os controles de [idempotência local](../adr/ADR-148.md) e de [resultados externos incertos](../adr/ADR-149.md). Avaliar intervalos de renovação e impacto no banco conforme a [L02](GAPS.md).

## ARQ-09.10 — De onde retomar uma tarefa interrompida?

Um worker concluiu o OCR de 210 das 300 páginas de um documento quando perdeu a [reserva de execução](../adr/ADR-152.md). O contador de progresso informa quanto trabalho foi feito, mas não comprova que os resultados dessas páginas estão disponíveis e válidos.

| Opção | Retomada | Consequência |
|---|---|---|
| A · Reiniciar a etapa interrompida | Preservar etapas anteriores válidas e refazer o OCR inteiro. | Simplifica a recuperação, mas repete trabalho em documentos extensos. |
| B · Usar pontos de retomada validados | Em etapas divisíveis, registrar unidades concluídas e as referências aos resultados persistidos. Reaproveitar somente as unidades válidas. | Pode reduzir o trabalho repetido, mas exige armazenamento, validação de dependências e limpeza de resultados parciais. |

### Decisão aprovada · [ADR-153](../adr/ADR-153.md)

**Opção B.** Para tarefas longas e divisíveis, definir pontos de retomada (checkpoints) por unidade ou lote. Antes de reutilizar um resultado, conferir a autorização atual, a versão da entrada, o perfil, as dependências e a integridade do resultado persistido. Se a validade de uma unidade for incerta, refazê-la junto com as dependentes. Se o impacto não puder ser delimitado, reiniciar a etapa afetada.

Preservar o [instante de referência](../adr/ADR-083.md) quando aplicável, os limites acumulados e a [idempotência dos efeitos](../adr/ADR-148.md). Uma tentativa nova não deve repetir chamadas externas de [resultado incerto](../adr/ADR-149.md) sem verificação. Avaliar o custo de persistência e a granularidade por tipo de tarefa.

## ARQ-09.11 — Quando confirmar o cancelamento de uma tarefa em execução?

Um usuário solicita o cancelamento pelo [CancelJob](ARQ-03-grpc.md) enquanto o worker processa uma página. A tarefa ainda pode estar consumindo recursos quando o servidor recebe o pedido. O que o usuário deve ver nesse intervalo?

| Opção | Momento da confirmação | Consequência |
|---|---|---|
| A · Cancelamento lógico imediato | Marcar a tarefa como cancelada assim que o servidor invalidar a reserva e impedir novas etapas e publicações. | Simplifica a apresentação, mas pode sugerir que toda atividade já parou enquanto a chamada em andamento termina. |
| B · Pedido registrado e parada confirmada | Exibir “Cancelamento solicitado” até o worker confirmar a parada ou o servidor verificar a perda da reserva e impedir a continuação da execução. | Distingue o pedido da conclusão local, mas exige acompanhar a interrupção e tratar workers indisponíveis. |

### Decisão aprovada · [ADR-154](../adr/ADR-154.md)

**Opção B.** Registrar o pedido autorizado de forma idempotente. Enquanto a tarefa estiver em execução, apresentar o pedido como indicação de progresso, preservando os [estados da fila](ARQ-04-data.md). Impedir novas etapas, renovações da [reserva](../adr/ADR-152.md), retomadas automáticas e publicação tardia. Solicitar a interrupção da operação em curso quando possível. Se a tarefa ainda não tiver iniciado, permitir o cancelamento imediato.

Resolver a disputa entre conclusão e cancelamento em transação curta. Se a conclusão já tiver sido confirmada, informar o estado concluído. Preservar efeitos anteriores e tratar separadamente [operações externas incertas](../adr/ADR-149.md) e a [conciliação de custos](../adr/ADR-062.md). A conclusão do cancelamento local não garante a interrupção de uma chamada já aceita por um provedor.

## ARQ-09.12 — Reaproveitar trabalho quando o usuário refaz um pedido de leitura cancelado?

O usuário cancelou uma análise quando 210 das 300 páginas já tinham passado pelo OCR. Depois da confirmação da parada, solicita a mesma análise novamente. A execução anterior permanece cancelada. O novo pedido exige autorização, prazo e orçamento próprios.

| Opção | Tratamento dos resultados intermediários | Consequência |
|---|---|---|
| A · Recomeçar | Refazer as etapas da nova tarefa sem usar resultados parciais da execução cancelada. | Simplifica o isolamento entre execuções, mas pode repetir processamento caro. |
| B · Reutilizar resultados validados | Permitir que a nova execução aproveite unidades de leitura persistidas antes do cancelamento, quando ainda disponíveis, autorizadas e compatíveis. | Pode reduzir trabalho repetido, mas exige verificar a origem, as permissões e as dependências de cada unidade. |

### Decisão aprovada · [ADR-155](../adr/ADR-155.md)

**Opção B.** Exigir um novo pedido explícito. Preservar o [cancelamento anterior](../adr/ADR-154.md) e aplicar à nova execução os [critérios de admissão](../adr/ADR-082.md) e seu próprio [instante de referência](../adr/ADR-083.md). Validar os [pontos de retomada](../adr/ADR-153.md) contra a entrada e o perfil atuais. Refazer as partes inválidas dentro do escopo autorizado. Não prolongar a retenção apenas para possibilitar o reaproveitamento.

Restringir o reaproveitamento a resultados intermediários de leitura. Excluir respostas tardias, efeitos financeiros e reenvios externos. Preservar a [conciliação de custos](../adr/ADR-062.md) de cada execução separadamente.

## ARQ-09.13 — Como tratar tarefas elegíveis que esperam por muito tempo?

Uma reindexação em segundo plano aguarda uma vaga na fila documental. Novos pedidos de processamento com prioridade maior chegam continuamente. Como permitir que a reindexação avance preservando a capacidade reservada às operações prioritárias pelas [REV-01 e REV-06](REVIEW.md)?

| Opção | Ordem de atendimento | Consequência |
|---|---|---|
| A · Prioridade fixa | Atender primeiro a maior prioridade e usar o tempo de espera para desempatar. | Simplifica a previsão da ordem, mas uma demanda contínua pode adiar indefinidamente as tarefas de prioridade menor. |
| B · Aumento gradual com teto | Elevar a prioridade efetiva de tarefas elegíveis conforme o tempo em espera, até um limite por classe. | Reduz o risco de espera excessiva, mas exige calibrar os limites e medir o impacto nas tarefas recentes. |

### Decisão aprovada · [ADR-156](../adr/ADR-156.md)

**Opção B.** Aplicar o ajuste apenas na disputa pela capacidade compartilhada. Preservar a prioridade das operações financeiras, as vagas reservadas e os limites por fila e workspace. Entre tarefas de mesma prioridade efetiva, atender primeiro a que acumula mais tempo de espera elegível.

Excluir da contagem o período anterior ao agendamento, os intervalos obrigatórios entre tentativas e as pausas pelo [circuit breaker](../adr/ADR-150.md). O ajuste não libera tarefas canceladas, expiradas ou com [dependências pendentes](../adr/ADR-145.md). Avaliar espera por classe, uso de recursos e latência das operações financeiras sob carga contínua conforme a [L02](GAPS.md). Tetos e intervalos ficam para especificação.

## ARQ-09.14 — Como distribuir a capacidade de execução entre filas?

A fila de importações está vazia, mas vários documentos aguardam OCR. As [REV-01 e REV-06](REVIEW.md) já exigem capacidade reservada para tarefas prioritárias, limites de concorrência e proteção das operações financeiras. Como distribuir a capacidade restante do worker consolidado?

| Opção | Distribuição das vagas não reservadas | Consequência |
|---|---|---|
| A · Cotas fixas por fila | Dividir as vagas entre as filas e manter cada parcela exclusiva. | Facilita prever a capacidade de cada fila, mas vagas podem ficar ociosas enquanto outra fila acumula trabalho. |
| B · Vagas compartilhadas com limites | Permitir que filas com demanda disputem as vagas disponíveis até seus limites individuais e globais. | Pode reduzir a ociosidade, mas uma fila que volte a receber trabalho pode precisar aguardar a liberação de uma vaga. |

### Decisão aprovada · [ADR-157](../adr/ADR-157.md)

**Opção B.** Manter as vagas reservadas fora da disputa. A cada liberação de capacidade, selecionar entre tarefas elegíveis pelo [critério de prioridade e espera](../adr/ADR-156.md). Conferir os limites da fila e do workspace, além da disponibilidade de CPU, memória e conexões. Uma vaga de importação ociosa, por si só, não garante recursos suficientes para mais um OCR.

Evitar interromper tarefas em andamento apenas para redistribuir vagas. Comparar, nos testes da [L02](GAPS.md), a utilização de recursos, a espera de uma fila que volta a receber trabalho e a latência financeira. Quantidades e limites dependem de medição.

## ARQ-09.15 — Como estimar os recursos necessários antes de iniciar uma tarefa?

Na mesma fila documental, extrair texto de um PDF digital e executar OCR em imagens de alta resolução podem exigir quantidades diferentes de CPU e memória. Como decidir se uma tarefa cabe na [capacidade disponível](../adr/ADR-157.md)?

| Opção | Estimativa de consumo | Consequência |
|---|---|---|
| A · Por tipo de tarefa | Usar uma estimativa fixa de CPU, memória e conexões para cada tipo, como OCR ou extração de texto. | Simplifica a configuração, mas pode superestimar lotes pequenos e subestimar os mais exigentes. |
| B · Por tipo e porte da etapa | Ajustar a estimativa com base em características já conhecidas do lote que será processado, como resolução e quantidade de páginas simultâneas. | Permite distinguir cargas do mesmo tipo, mas exige calibrar as faixas e tratar entradas desconhecidas. |

### Decisão aprovada · [ADR-158](../adr/ADR-158.md)

**Opção B.** Usar regras determinísticas configuráveis por tipo e porte da etapa, dados disponíveis antes da execução e uma estimativa conservadora quando faltarem informações. Considerar o volume processado simultaneamente. O número total de páginas, isoladamente, pode indicar duração maior sem implicar aumento proporcional do pico de memória.

Preservar os limites de concorrência e as vagas reservadas. Comparar estimativas e consumo observado nos [testes de saturação da L02](GAPS.md) antes de fixar faixas e margens. Verificar também o tempo de espera de tarefas grandes quando tarefas leves ocupam a capacidade disponível.

## ARQ-09.16 — Como ajustar lotes divisíveis à capacidade disponível?

Em um exemplo hipotético, o próximo lote de OCR contém dez páginas independentes. A [estimativa de recursos](../adr/ADR-158.md) indica que a capacidade compartilhada atual comporta apenas três páginas simultâneas. O lote completo cabe quando a carga diminui.

| Opção | Admissão do lote | Consequência |
|---|---|---|
| A · Tamanho fixo | Aguardar até haver capacidade para o lote planejado. | Simplifica o controle de progresso, mas pode prolongar a espera enquanto parte da capacidade fica ociosa. |
| B · Tamanho ajustável | Em etapas divisíveis, admitir um lote menor dentro dos limites do tipo de tarefa e reavaliar a capacidade antes do próximo lote. | Pode permitir avanço sob carga, mas lotes pequenos aumentam o número de reservas e gravações de progresso. |

### Decisão aprovada · [ADR-159](../adr/ADR-159.md)

**Opção B.** Ajustar somente lotes com unidades independentes e limites de divisão conhecidos. Preservar a identidade das unidades e os [pontos de retomada](../adr/ADR-153.md) para evitar omissões e repetições. Manter indivisíveis as operações que exigem atomicidade.

Se nem o lote mínimo couber, aguardar nova disponibilidade sem ocupar uma vaga de execução. A cada lote, respeitar a [prioridade e o tempo de espera](../adr/ADR-156.md), os [limites de concorrência](../adr/ADR-157.md) e o orçamento da tarefa. Medir o custo adicional de coordenação e o tempo de conclusão antes de definir os tamanhos mínimos e máximos.

## ARQ-09.17 — Como tratar falhas parciais em lotes divisíveis?

Em um lote de dez páginas independentes, nove têm resultados de OCR persistidos e válidos. A leitura da décima falha. Outras páginas do documento ainda aguardam processamento. Como tratar o trabalho que independe da página com falha?

| Opção | Tratamento da etapa | Consequência |
|---|---|---|
| A · Pausar a etapa | Preservar as nove páginas válidas e aguardar a resolução da falha antes de iniciar o próximo lote. | Simplifica a consolidação, mas uma falha localizada pode atrasar todo o restante. |
| B · Isolar a unidade afetada | Preservar as nove páginas válidas, registrar a pendência e permitir que outras unidades independentes avancem. | Evita bloquear trabalho independente, mas exige rastrear dependências e distinguir resultados parciais de uma etapa completa. |

### Decisão aprovada · [ADR-160](../adr/ADR-160.md)

**Opção B.** Em falhas comprovadamente locais, repetir apenas a unidade afetada quando a causa admitir nova tentativa, respeitando os limites acumulados. Manter pendentes as etapas que dependem dela. Se a falha for compartilhada ou o impacto for incerto, suspender o escopo afetado para avaliação. Respeitar os [pontos de retomada](../adr/ADR-153.md) e as regras para [resultados externos incertos](../adr/ADR-149.md).

Indicar as lacunas ao usuário autorizado. Não declarar a etapa completa enquanto faltar uma unidade obrigatória. Aplicar a [revisão de campos incertos](../adr/ADR-123.md) quando houver dúvida de leitura. Preservar a indivisibilidade das operações atômicas.

## ARQ-09.18 — Como representar a espera por revisão humana?

O OCR terminou o trabalho independente. Uma tabela ainda depende da confirmação de um campo pelo usuário. A [revisão por campo](../adr/ADR-123.md) já permite adiar essa decisão. Como manter a pendência visível e liberar o worker durante a espera?

| Opção | Representação da espera | Consequência |
|---|---|---|
| A · Estado próprio na fila | Acrescentar um estado de espera por revisão humana aos [estados da fila](ARQ-04-data.md). | Facilita identificar a espera diretamente na fila, mas exige alterar o ciclo de vida das tarefas e os contratos que expõem esses estados. |
| B · Pendência vinculada à tarefa | O domínio responsável mantém a revisão e a tarefa fica pendente, fora da seleção pelos workers, até a resolução. | Preserva os estados atuais, mas exige sincronizar a decisão humana com a liberação do trabalho dependente. |

### Decisão aprovada · [ADR-161](../adr/ADR-161.md)

**Opção B.** Mostrar “Aguardando revisão” no [progresso da tarefa](ARQ-03-grpc.md), sem manter reserva de execução nem consumir tentativas automáticas. Excluir o intervalo da [espera elegível para prioridade](../adr/ADR-156.md). Manter os limites originais da execução.

Ao receber a decisão, conferir a autorização, a versão da fonte e a situação da tarefa. Só liberar uma vez as etapas cujas dependências tenham sido resolvidas. Uma revisão tardia não reabre uma tarefa cancelada ou expirada. Aplicar as regras de [cancelamento](../adr/ADR-154.md) e de [retomada validada](../adr/ADR-153.md).

## ARQ-09.19 — Como liberar o trabalho após a revisão humana?

O usuário confirma o valor de um campo e a decisão fica registrada. O processamento do evento é interrompido antes de liberar a etapa dependente. Como detectar uma tarefa que permanece em espera mesmo depois de resolvida a última pendência?

| Opção | Mecanismo de liberação | Consequência |
|---|---|---|
| A · Evento e reentregas | Usar o evento de revisão resolvida, suas tentativas de entrega e a revisão operacional de falhas persistentes. | Evita consultas periódicas adicionais, mas uma divergência persistente pode depender de intervenção manual. |
| B · Evento e conferência periódica | Usar o mesmo evento e conferir periodicamente, em lotes limitados, as tarefas que continuam aguardando revisão. | Permite detectar divergências mesmo após falhas de entrega, mas gera consultas adicionais e exige coordenar os dois caminhos. |

### Decisão aprovada · [ADR-162](../adr/ADR-162.md)

**Opção B.** Registrar a decisão e o evento de resolução na mesma transação pelo [Transactional Outbox](../adr/ADR-009.md). Usar o agendador e o worker existentes para conferir pendências por meio dos contratos públicos dos domínios, sem consultar conteúdo privado desnecessário. A conferência não consome tentativas de processamento da tarefa em espera.

Tanto o evento quanto a conferência devem aplicar as [mesmas validações](../adr/ADR-161.md) e a [mesma proteção contra duplicidade](../adr/ADR-148.md). Se ambos coincidirem, liberar a etapa uma única vez. Manter a espera se a revisão tiver sido adiada ou se outra dependência obrigatória continuar aberta. Intervalos e tamanho dos lotes dependem de medições.

## ARQ-09.20 — Como recuperar agendamentos perdidos durante uma interrupção?

O agendador ficou indisponível durante três dias. Ao retornar, encontra horários passados de coleta de cotações, reposição de recorrências e conferência de revisões. Quais execuções ainda são necessárias?

| Opção | Recuperação | Consequência |
|---|---|---|
| A · Por horário perdido | Enfileirar uma execução para cada horário perdido ainda válido e verificar sua necessidade no worker. | Simplifica o agendador, mas pode acumular tarefas redundantes após uma interrupção longa. |
| B · Por finalidade | Definir por rotina quando recuperar cada ocorrência, consolidar em uma execução ou descartar horários cuja finalidade expirou. | Evita trabalho repetido, mas exige regras explícitas para não omitir ocorrências necessárias. |

### Decisão aprovada · [ADR-163](../adr/ADR-163.md)

**Opção B.** Identificar cada ocorrência pelo agendamento e pelo instante previsto, considerando a regra vigente, o [fuso e o calendário](../adr/ADR-048.md). Distinguir horários perdidos de tarefas já enfileiradas ou em execução. Respeitar permissões, idempotência e [capacidade compartilhada](../adr/ADR-157.md). Registrar a decisão de recuperação e seu motivo.

- **Cotações diárias** — Recuperar cada data elegível se a fonte fornecer o [preço histórico correspondente](../adr/ADR-087.md). Sinalizar lacunas sem atribuir a cotação atual a datas passadas.
- **Recorrências** — Uma execução pode recompor a [janela de ocorrências](../adr/ADR-026.md) se preservar cada ocorrência devida e suas exceções. Manter previsões separadas das liquidações.
- **Revisões humanas** — Consolidar verificações atrasadas em uma [conferência das pendências atuais](../adr/ADR-162.md) por lotes, sem repetir todas as varreduras perdidas.

## ARQ-09.21 — Como tratar a sobreposição de execuções agendadas?

A conferência de pendências ainda está em andamento quando chega o próximo horário. As duas ocorrências são distintas, mas podem disputar os mesmos recursos. Já duas coletas de cotações para datas diferentes podem precisar de resultados independentes.

| Opção | Tratamento | Consequência |
|---|---|---|
| A · Execução sequencial por agendamento | Aguardar a conclusão da execução anterior antes de iniciar a seguinte. | Simplifica a coordenação, mas uma rotina lenta pode acumular atrasos mesmo em trabalhos independentes. |
| B · Política por rotina e escopo | Serializar ocorrências dependentes, consolidar verificações equivalentes e permitir paralelismo limitado quando houver independência comprovada. | Pode reduzir esperas e repetições, mas exige delimitar os recursos compartilhados e comprovar a cobertura das ocorrências. |

### Decisão aprovada · [ADR-164](../adr/ADR-164.md)

**Opção B.** Na dúvida, executar em sequência dentro do escopo afetado. Aplicar a [identidade de cada ocorrência](../adr/ADR-163.md) e os [limites de capacidade](../adr/ADR-157.md). Para verificações equivalentes, se a execução atual já passou pelos dados que precisam ser revistos, manter uma nova conferência pendente que cubra os horários acumulados.

A [UX-26](../ux/26-consultas-cotacoes.md) reserva capacidade para a coleta programada e limita conferências adicionais dentro da cota geral. Sem teto configurado ou sem saldo, reutilizar apenas dados elegíveis já disponíveis e encaminhar casos inconclusivos ao administrador geral. Aplicar a reserva da [MD-18](../data-model/18-filas.md) também na recuperação e nas novas tentativas.

Para cotações, preservar cada data de referência. Admitir processamento paralelo somente quando as operações forem independentes e respeitarem os limites do provedor. Uma execução lenta não deve ser cancelada apenas porque chegou o horário seguinte.

## ARQ-09.22 — Como registrar a ocorrência e incluir o trabalho na fila?

O agendador identifica uma coleta diária de cotações e o processo é interrompido durante a gravação. Como evitar que a ocorrência fique registrada sem trabalho correspondente ou que o reinício gere duas tarefas para o mesmo horário?

| Opção | Registro e encaminhamento | Consequência |
|---|---|---|
| A · Encaminhamento pelo outbox | Gravar a ocorrência e o evento de agendamento na mesma transação. O dispatcher encaminha o evento para inclusão idempotente na fila. | Permite separar as etapas, mas exige acompanhar a entrega intermediária e suas tentativas. |
| B · Inclusão direta na mesma transação | Quando Automation e a fila compartilham o PostgreSQL, gravar a ocorrência e criar a tarefa ou vinculá-la a uma tarefa compatível na mesma transação curta. | Evita uma entrega intermediária, mas exige coordenar a concorrência e manter a transação curta. |

### Decisão aprovada · [ADR-165](../adr/ADR-165.md)

**Opção B.** Usar a [identidade estável da ocorrência](../adr/ADR-163.md) com unicidade no banco e aplicar a [política de sobreposição](../adr/ADR-164.md). Registrar o motivo quando um horário expirado puder ser descartado. Se a confirmação da transação se perder, consultar o registro pela mesma identidade antes de tentar novamente.

Usar o contrato da [fila PostgreSQL](../adr/ADR-008.md) e preservar o [Transactional Outbox](../adr/ADR-009.md) para eventos críticos. Manter o processamento e as chamadas externas fora da transação. A unicidade do agendamento não dispensa a idempotência dos efeitos executados pelos workers.

## ARQ-09.23 — Quando aplicar a mudança de horário de uma rotina agendada?

A coleta diária de uma cotação estava prevista para as 8h. Às 9h, o administrador altera o horário para as 10h. A ocorrência das 8h já está na fila, mas ainda não começou. Os dois horários correspondem à mesma fonte, ativo e data de referência. A [unicidade por horário](../adr/ADR-165.md) sozinha não evita duas coletas equivalentes.

| Opção | Aplicação da mudança | Consequência |
|---|---|---|
| A · Próximo ciclo | Manter a regra anterior até o fim do ciclo atual e aplicar a nova no seguinte. | Simplifica a transição, mas impede antecipar uma mudança para o mesmo dia. |
| B · Vigência explícita | Registrar a nova versão com o instante de início e verificar a cobertura das ocorrências na transição. | Permite escolher quando a mudança começa, mas exige reconciliar horários antigos e novos. |

### Decisão aprovada · [ADR-166](../adr/ADR-166.md)

**Opção B.** Para mudanças de horário, registrar a versão e o início da vigência no [fuso aplicável](../adr/ADR-048.md). Usar a regra anterior antes desse instante e a nova a partir dele. Preservar o histórico e as tarefas em execução. Se a coleta das 8h já cobrir a mesma necessidade diária, vincular o novo horário à tarefa compatível conforme a [política de sobreposição](../adr/ADR-164.md). Se houver uma [ocorrência perdida](../adr/ADR-163.md), verificar a cobertura antes de recuperá-la.

Distinguir horários equivalentes de coletas que exigem observações distintas. Preservar as [datas de referência](../adr/ADR-087.md) e evitar que uma mudança de horário altere regras de recorrência financeira ou liquidações.

## ARQ-09.24 — Como retomar uma rotina após uma pausa administrativa?

Um administrador autorizado pausa a coleta automática de cotações durante dois dias para revisar a fonte. Quando a rotina é reativada, o agendador deve buscar os preços históricos desse intervalo? A pausa foi intencional e difere da [indisponibilidade técnica](../adr/ADR-163.md).

| Opção | Horários abrangidos pela pausa | Consequência |
|---|---|---|
| A · Retomar no próximo horário | Registrar os horários suspensos e seguir o calendário futuro. Uma recuperação histórica exige uma solicitação separada. | Torna a retomada previsível, mas exige outra ação para preencher lacunas. |
| B · Definir a recuperação na reativação | Apresentar o período e as ocorrências afetadas. Permitir ao administrador autorizado escolher entre retomar apenas os próximos horários e recuperar também ocorrências elegíveis. | Explicita o alcance da recuperação, mas exige validar a seleção e controlar a carga adicional. |

### Decisão aprovada · [ADR-167](../adr/ADR-167.md)

**Opção B.** Na ausência de escolha explícita de recuperação, retomar apenas os próximos horários. Registrar a decisão e respeitar a [vigência das configurações](../adr/ADR-166.md), as permissões atuais e as políticas de cada rotina. Para cotações, exigir fonte habilitada e preço histórico correspondente à data. Sinalizar lacunas remanescentes. Não repetir alertas expirados nem descartar obrigações financeiras.

Distinguir os horários suspensos das tarefas já admitidas e das falhas técnicas fora do intervalo. A pausa da agenda não substitui o [cancelamento de uma tarefa](../adr/ADR-154.md).

## ARQ-09.25 — Como acompanhar tarefas que esgotaram as tentativas automáticas?

Uma coleta diária falha mesmo após a última tentativa permitida. A [fila PostgreSQL](ARQ-04-data.md) já prevê o estado FAILED e o histórico da tarefa. Como distinguir uma falha que ainda exige intervenção de outra já analisada?

| Opção | Acompanhamento | Consequência |
|---|---|---|
| A · Histórico de falhas | Consultar tarefas em FAILED com filtros por rotina, motivo e período. | Requer menos controle adicional, mas o histórico por si só não mostra quais casos continuam pendentes de análise. |
| B · Fila lógica de revisão | Manter FAILED na execução e acompanhar separadamente a revisão operacional vinculada à tarefa original. | Permite identificar pendências, responsáveis e decisões, mas exige controlar acesso, duplicidade e encerramento da revisão. |

### Decisão aprovada · [ADR-168](../adr/ADR-168.md)

**Opção B.** Usar o PostgreSQL existente e uma visão administrativa restrita. Identificar a execução, a rotina, a categoria do erro, as tentativas e o momento da última falha. Evitar cópias de documentos, parâmetros privados, credenciais ou respostas brutas dos provedores. Impedir que a mesma falha gere pendências duplicadas.

A entrada em revisão não reinicia a tarefa nem amplia o orçamento. Qualquer nova tentativa deve respeitar autorização, validade, [idempotência](../adr/ADR-148.md) e a [verificação de resultados externos incertos](../adr/ADR-149.md). Distinguir a revisão operacional da [revisão de conteúdo pelo usuário](../adr/ADR-161.md).

## ARQ-09.26 — Qual parte de uma tarefa reprocessar após revisão administrativa?

Uma coleta diária de dez criptoativos terminou em FAILED. O sistema confirmou nove preços, mas a fonte recusou a consulta do décimo ativo. Após a correção da causa, o administrador autorizado solicita o reprocessamento. Como representar o trabalho adicional sem modificar a execução original?

| Opção | Escopo da nova execução | Consequência |
|---|---|---|
| A · Etapa completa | Reexecutar a etapa de coleta inteira, respeitando a idempotência e os limites do provedor. | Simplifica a seleção das entradas, mas pode repetir consultas já atendidas e consumir cota. |
| B · Unidades afetadas e dependências | Revalidar os resultados anteriores e refazer apenas as unidades pendentes ou incompatíveis e as etapas que dependem delas. | Pode reduzir consumo e tempo de processamento, mas exige comprovar a compatibilidade dos resultados reutilizados. |

### Decisão aprovada · [ADR-169](../adr/ADR-169.md)

**Opção B.** Para [lotes divisíveis](../adr/ADR-160.md), mostrar o escopo antes de autorizar uma nova execução vinculada à [revisão](../adr/ADR-168.md). Preservar o histórico, as datas de referência e os efeitos confirmados. Revalidar acesso, versões, [pontos de retomada](../adr/ADR-153.md), prazo e orçamento. Se o impacto não puder ser delimitado, exigir revisão do escopo antes de ampliar o reprocessamento.

Manter indivisíveis as operações atômicas. Não reenviar chamadas externas de [resultado incerto](../adr/ADR-149.md) sem as garantias exigidas. Para [cotações](../adr/ADR-087.md), usar o preço da data correspondente e sinalizar a lacuna se ele estiver indisponível.

## ARQ-09.27 — Como recuperar várias tarefas após uma falha comum?

Após uma indisponibilidade do provedor de cotações, várias execuções da mesma rotina esgotaram as tentativas. A integração voltou a funcionar, mas algumas datas já foram recuperadas por outras coletas. Como autorizar a recuperação das pendências restantes?

| Opção | Autorização | Consequência |
|---|---|---|
| A · Individual | Revisar e autorizar separadamente cada tarefa afetada. | Facilita examinar cada caso, mas exige repetir a revisão quando muitas tarefas têm a mesma causa. |
| B · Em lote com escopo explícito | Apresentar uma prévia das tarefas elegíveis de uma mesma rotina e causa confirmada, com seleção explícita e validação individual. | Reduz trabalho administrativo repetido, mas exige impedir a inclusão de novos casos e controlar a carga sobre o provedor. |

### Decisão aprovada · [ADR-170](../adr/ADR-170.md)

**Opção B.** Permitir autorização conjunta apenas dentro do mesmo escopo de permissão. Fixar as tarefas e unidades selecionadas na prévia. Excluir itens já resolvidos, sem autorização ou com [resultado externo incerto](../adr/ADR-149.md) ainda sem garantia de reenvio. Falhas posteriores à seleção exigem outra revisão.

Revalidar cada item antes de iniciar a [nova execução vinculada](../adr/ADR-169.md). Processar em [lotes limitados](../adr/ADR-159.md), respeitar o [circuit breaker](../adr/ADR-150.md) e registrar o resultado por tarefa. Preservar as exigências de confirmação financeira e as regras próprias de cada domínio.

## ARQ-09.28 — Como distinguir espera por capacidade de outros bloqueios nas filas?

O [painel administrativo](../features/FEATURE-31.md) mostra cem tarefas pendentes. Em um exemplo hipotético, oitenta aguardam revisão humana, quinze dependem de outras etapas e cinco já podem disputar uma vaga. Como identificar se a fila precisa de mais capacidade?

| Opção | Indicadores | Consequência |
|---|---|---|
| A · Por estado da fila | Mostrar quantidades e tempo desde a criação por [estado persistido](ARQ-04-data.md). | Simplifica o relatório, mas pode confundir pendências de revisão com saturação dos workers. |
| B · Por estado e motivo da espera | Preservar os totais por estado e separar tarefas aptas a disputar uma vaga das que aguardam outra condição. | Ajuda a localizar a causa da demora, mas exige manter os motivos atualizados e evitar contagens duplicadas. |

### Decisão aprovada · [ADR-171](../adr/ADR-171.md)

**Opção B.** Mostrar por fila o total pendente, a quantidade elegível e o maior [tempo de espera elegível](../adr/ADR-156.md) entre as tarefas aptas. Distinguir agendamento futuro, intervalo entre tentativas, [pausa da integração](../adr/ADR-150.md), dependência e [revisão humana](../adr/ADR-161.md). Manter a idade total da tarefa disponível separadamente.

Usar um motivo principal por tarefa para reconciliar os totais, preservando bloqueios adicionais no diagnóstico autorizado. Reutilizar os estados existentes e apresentar apenas dados operacionais permitidos. Avaliar o custo de atualização dos indicadores nos testes da [L02](GAPS.md).

## ARQ-09.29 — Quando alertar a administração sobre espera prolongada nas filas?

Após um lote de importações, a [espera elegível máxima](../adr/ADR-171.md) pode ultrapassar o limite por pouco tempo e voltar ao normal sem intervenção. Como distinguir esse pico de uma demora que exige atenção?

| Opção | Gatilho por fila e classe | Consequência |
|---|---|---|
| A · Imediato | Alertar na primeira leitura acima do limite. | Resposta rápida, com risco de alertas frequentes por picos breves. |
| B · Persistência com exceção crítica | Alertar se a espera permanecer acima do limite durante uma janela configurável ou atingir o patamar crítico em uma leitura. | Reduz avisos por oscilações, mas pode atrasar a identificação de uma demora moderada. |

### Decisão aprovada · [ADR-172](../adr/ADR-172.md)

**Opção B.** Agrupar avisos repetidos do mesmo episódio por fila e classe, sinalizar agravamento crítico imediatamente e comunicar a normalização. Usar apenas dados operacionais autorizados. O alerta orienta a investigação sem alterar automaticamente a capacidade.

Calibrar limites e janelas nos testes da [L02](GAPS.md), considerando a latência das operações financeiras.

## ARQ-09.30 — Como tratar falhas na coleta dos indicadores de fila?

Uma fila está em [alerta crítico](../adr/ADR-172.md) quando o painel deixa de receber leituras. Como informar a administração sem confundir perda de visibilidade com recuperação?

| Opção | Tratamento | Consequência |
|---|---|---|
| A · Última leitura com horário | Manter o alerta e exibir o horário da última leitura até a próxima atualização. | Simples, mas a falha pode passar despercebida. |
| B · Sinalização de dados desatualizados | Após uma tolerância configurável, sinalizar a falha de coleta separadamente e preservar o alerta em aberto. | Torna a perda de visibilidade explícita, mas exige calibrar a tolerância para evitar avisos excessivos. |

### Decisão aprovada · [ADR-173](../adr/ADR-173.md)

**Opção B.** Mostrar a última leitura válida com horário. Ao retornar a coleta, avaliar novamente a fila antes de comunicar normalização. Uma leitura válida com zero tarefas elegíveis permite identificar que a espera cessou. A ausência de leitura deixa a situação desconhecida.

## Revisão de encerramento

A [revisão das 30 decisões](ARQ-09-review.md) consolida os riscos e as verificações propostas. Em 27/12/2026, o proprietário aprovou o encerramento conceitual da ARQ-09 e autorizou a abertura da [ARQ-10](ARQ-10-security.md). As lacunas [L02 e L12](GAPS.md) permanecem abertas.
