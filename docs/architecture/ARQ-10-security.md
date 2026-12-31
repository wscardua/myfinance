# ARQ-10 — Segurança e privacidade

**Aprovada conceitualmente · 62 de 62 decisões** · v1.75 · 31/12/2026 · [Índice](../INDEX.md)

## Ponto de partida aprovado

Em 27/12/2026, o proprietário aprovou o [encerramento da ARQ-09](ARQ-09-review.md) e autorizou a abertura desta arquitetura.

- A [REV-04](REVIEW.md) prevê permissões por workspace e recurso, inclusive para documentos privados em espaços compartilhados. A ARQ-10.01 define a granularidade da consulta na V1.0. Os papéis da [FEATURE 30](../features/FEATURE-30.md) ainda são preliminares.
- O servidor revalida o acesso no domínio responsável, inclusive nos [workers](ARQ-09-events.md). Aplicar as mesmas restrições aos indicadores, notificações, [memórias](ARQ-07-memory.md), [buscas e trechos recuperados](ARQ-08-documents.md) e respostas da IA.
- Manter os [MCPs administrativos e de usuário separados](../adr/ADR-086.md). A administração da plataforma não concede acesso automático a conteúdo privado. Preservar os contratos públicos dos oito domínios, os cálculos no [motor financeiro](ARQ-05-financial.md) e a [confirmação de mudanças financeiras propostas pela IA](../adr/ADR-046.md).

## ARQ-10.01 — Quem pode consultar um recurso em um workspace compartilhado na V1.0?

Em um espaço familiar com três participantes, uma pessoa quer compartilhar um extrato com apenas uma das outras duas. As duas têm o mesmo papel e podem consultar documentos compartilhados. Qual controle oferecer?

| Opção | Visibilidade do recurso | Consequência |
|---|---|---|
| A · Privado ou compartilhado com o espaço | Permitir acesso apenas ao titular ou a todos os membros cujo papel permita a consulta. | Configuração simples, mas o extrato precisa permanecer privado se o titular quiser excluir um dos membros elegíveis. |
| B · Incluir membros selecionados | Além dos dois modos anteriores, permitir escolher quais membros elegíveis podem consultar aquele recurso. | Resolve o exemplo no mesmo espaço, mas exige mostrar quem tem acesso e verificar os efeitos de revogações nos dados derivados. |

### Decisão aprovada · [ADR-174](../adr/ADR-174.md)

**Opção B.** Oferecer a seleção individual para contas, [carteiras de criptoativos](../features/FEATURE-32.md), [documentos](../features/FEATURE-28.md) e projetos. Exigir vínculo ativo com o workspace, permissão de consulta pelo papel e acesso ao recurso. A seleção apenas restringe o público elegível. A consulta por si só não concede edição ou compartilhamento.

A [MD-02](../data-model/02-acesso.md) registra as seleções individuais de consulta em quatro tabelas, uma por tipo de recurso. Cada seleção referencia o vínculo do membro e o recurso no mesmo workspace. Um novo vínculo não herda seleções anteriores.

No exemplo, testar que o terceiro participante não encontra o extrato pelo nome, por busca semântica ou por uma resposta da IA. Após revogar o acesso do segundo, repetir essas consultas e verificar indicadores derivados conforme a [L03](GAPS.md). A visibilidade de um documento e a de uma conta vinculada devem ser avaliadas separadamente.

## ARQ-10.02 — Qual deve ser a visibilidade inicial de um novo recurso?

Uma pessoa importa um extrato em um workspace familiar e o vincula a uma conta compartilhada. O [ADR-174](../adr/ADR-174.md) separa as permissões dos dois recursos. Como definir o público do extrato durante a importação?

| Opção | Criação ou importação | Consequência |
|---|---|---|
| A · Escolha obrigatória | Exigir uma escolha explícita de visibilidade antes de concluir o cadastro ou lote. | Torna a escolha visível, mas pode interromper importações sem interação. |
| B · Privado por padrão | Na ausência de escolha explícita, salvar o recurso como privado para o titular identificado. | Permite concluir a importação, mas o titular pode esquecer de compartilhar o recurso. |

### Decisão aprovada · [ADR-175](../adr/ADR-175.md)

**Opção B.** Mostrar quem poderá consultar o recurso antes da confirmação e indicar a visibilidade no resumo da importação. Permitir a escolha explícita de outro público durante o cadastro ou depois, conforme as permissões. Manter o extrato privado se a única informação disponível sobre o público for o vínculo com a conta compartilhada.

A decisão abrange novos recursos com titular identificado. Atribuição de titularidade em rotinas automáticas e alterações de recursos existentes ficam fora desta decisão.

## ARQ-10.03 — Quem pode alterar o público de um recurso após a criação?

A titular de um projeto familiar quer que outro membro possa incluir ou remover participantes durante sua ausência. O [ADR-174](../adr/ADR-174.md) separa consulta e compartilhamento. Devemos permitir essa delegação na V1.0?

| Opção | Regra | Consequência |
|---|---|---|
| A · Apenas o titular | Reservar ao titular as mudanças de visibilidade e de membros selecionados. | Simplifica o controle, mas o grupo depende da disponibilidade do titular. |
| B · Delegação explícita por recurso | Permitir ao titular autorizar um membro elegível a administrar a lista de um recurso restrito. | Facilita a colaboração, mas o delegado pode incluir alguém indevidamente. Exige limites, revogação e histórico. |

### Decisão aprovada · [ADR-176](../adr/ADR-176.md)

**Opção B.** Limitar a delegação a um recurso restrito e a membros já autorizados a consultá-lo cujo papel permita gerir compartilhamentos. O delegado pode incluir ou remover outros membros elegíveis. Apenas o titular pode trocar a modalidade de visibilidade, conceder ou revogar delegações. Impedir que o delegado altere o próprio acesso ou o do titular.

Revalidar a autorização no servidor a cada mudança e registrar autor, recurso e alteração sem copiar conteúdo privado. Revogar a delegação impede novas ações do delegado. Mostrar ao titular a lista atual para revisar acessos já concedidos.

Na [UX-23](../ux/23-acesso.md), destacar quem ganha e perde acesso, identificar quem mantém a consulta e oferecer a lista final. Somente o titular altera a modalidade. O delegado pode gerir outros participantes elegíveis do recurso restrito, preservando o próprio acesso e o do titular. Revalidar a prévia conforme a [PB-23](../contracts/23-cadastros.md).

## ARQ-10.04 — A delegação volta a valer quando o membro recupera o papel anterior?

Um delegado passa a exercer um papel que permite apenas consulta. O [ADR-176](../adr/ADR-176.md) impede que ele continue gerindo participantes. Meses depois, ele recupera um papel que permite compartilhar. O titular não revogou a delegação durante esse período.

| Opção | Ao perder a permissão de gerir compartilhamentos | Consequência |
|---|---|---|
| A · Suspender | Suspender a delegação e reativá-la quando todos os requisitos voltarem a ser atendidos, desde que o titular não a tenha revogado. | Facilita mudanças temporárias, mas pode restaurar uma autorização antiga sem o titular perceber. |
| B · Encerrar | Encerrar as delegações afetadas e exigir nova concessão explícita pelo titular de cada recurso. | Evita a retomada automática, mas exige reconfirmar a gestão mesmo após uma mudança breve. |

### Decisão aprovada · [ADR-177](../adr/ADR-177.md)

**Opção B.** Encerrar as delegações afetadas e exigir nova concessão explícita do titular de cada recurso, mesmo que o membro recupere o papel anterior. Registrar o motivo na auditoria e mostrar ao titular quais delegações foram afetadas. Preservar a consulta enquanto os requisitos do [ADR-174](../adr/ADR-174.md) continuarem atendidos. Se o papel mudar e mantiver a permissão de gerir compartilhamentos, a troca de nome ou função por si só não encerra a delegação.

## ARQ-10.05 — Quem será o titular dos recursos criados por rotinas automáticas?

Em um workspace familiar, uma pessoa configura uma rotina que importa extratos de outra. Cada novo documento começa [privado por padrão](../adr/ADR-175.md). Quem poderá consultá-lo como titular?

| Opção | Titularidade dos novos recursos | Consequência |
|---|---|---|
| A · Criador da rotina | Atribuir os novos recursos ao membro que configurou a rotina, se autorizado. | Simplifica a configuração, mas pode atribuir extratos à pessoa que apenas ajudou na configuração. |
| B · Titular explícito | Definir o titular ao configurar a rotina e validar sua elegibilidade a cada execução. | Permite separar quem configura de quem recebe os recursos, mas exige tratar configurações incompletas e mudanças de vínculo. |

### Decisão aprovada · [ADR-178](../adr/ADR-178.md)

**Opção B.** Sugerir o criador e exigir confirmação do titular na configuração. Se for outra pessoa, exigir sua aceitação e validar o acesso à origem antes de importar. Se a titularidade estiver ausente ou inválida, suspender a criação afetada e solicitar revisão sem expor o conteúdo. Manter a identidade de execução separada da titularidade conforme o [ADR-086](../adr/ADR-086.md).

A cada execução, revalidar o titular e as permissões de acesso antes de importar. Aplicar a privacidade por padrão aos novos recursos de usuários em workspaces. Cotações administrativas da plataforma e recursos já existentes ficam fora desta decisão.

## ARQ-10.06 — Quando pedir nova aceitação ao titular após uma alteração na rotina?

Uma pessoa aceitou receber extratos de uma conta por uma rotina configurada por outro membro. Primeiro, o membro altera apenas o horário. Depois, inclui uma segunda conta. Em quais situações renovar a [aceitação do titular](../adr/ADR-178.md)?

| Opção | Regra | Consequência |
|---|---|---|
| A · Toda alteração | Pedir nova aceitação a cada mudança na configuração, inclusive de horário. | Simplifica a regra, mas pode interromper importações por ajustes operacionais. |
| B · Mudança de escopo | Renovar a aceitação ao mudar a origem, o tipo de recurso criado ou o público autorizado. Preservá-la quando mudar apenas o horário. | Reduz pedidos repetidos, mas exige comparar a configuração proposta com o que o titular aceitou. |

### Decisão aprovada · [ADR-179](../adr/ADR-179.md)

**Opção B.** Registrar o escopo aceito pelo titular. Exigir nova aceitação antes de mudar a origem dos dados, o tipo de recurso criado ou o público autorizado. A inclusão da segunda conta altera a origem. Se houver dúvida sobre o alcance da mudança, solicitar revisão antes de processar a versão alterada. Para ajustes exclusivos de horário, seguir a [vigência da agenda](../adr/ADR-166.md).

A aceitação não concede acesso à origem nem substitui as [permissões de compartilhamento](../adr/ADR-176.md). Revalidar as permissões a cada execução.

## ARQ-10.07 — A rotina continua enquanto o titular avalia a nova configuração?

Uma rotina importa extratos da conta A. A inclusão da conta B aguarda [nova aceitação](../adr/ADR-179.md) quando chega o próximo horário de importação. O que fazer com a conta A?

| Opção | Tratamento da versão anterior | Consequência |
|---|---|---|
| A · Pausar a rotina | Aguardar a decisão do titular antes da próxima importação. | Simplifica o controle de versões, mas pode interromper importações ainda autorizadas. |
| B · Manter a versão aceita enquanto válida | Executar somente a configuração anterior, se ainda autorizada e independente da proposta. | Preserva a continuidade, mas exige separar as versões e impedir o uso de parâmetros pendentes. |

### Decisão aprovada · [ADR-180](../adr/ADR-180.md)

**Opção B.** Importar apenas a conta A após revalidar o escopo anterior e as permissões atuais. Manter a conta B fora da execução até o aceite. Se a versão anterior não puder ser isolada ou tiver perdido a autorização, suspender a execução afetada e solicitar revisão. Respeitar imediatamente qualquer revogação de acesso ou pausa explícita.

## ARQ-10.08 — Como corrigir uma proposta que ainda aguarda aceitação?

O titular abriu uma proposta para incluir a conta B. Antes de ele confirmar, quem configurou a rotina percebe que deveria ter indicado a conta C. Como corrigir a solicitação sem permitir que a confirmação da tela antiga autorize C?

| Opção | Tratamento | Consequência |
|---|---|---|
| A · Cancelar e reenviar | Exigir o cancelamento da proposta de B antes de criar outra para C. | Fluxo simples, mas a correção exige duas ações e pode ficar incompleta. |
| B · Substituir em uma única ação | Registrar uma nova versão para C e invalidar a proposta de B na mesma operação. | Facilita correções, mas exige coordenar a substituição com uma possível aceitação simultânea. |

### Decisão aprovada · [ADR-181](../adr/ADR-181.md)

**Opção B.** Registrar a nova versão e invalidar a anterior em uma única operação. Vincular a aceitação à versão apresentada ao titular. Se a substituição ocorrer primeiro, recusar a confirmação antiga e mostrar as diferenças para nova avaliação. Se o aceite ocorrer primeiro, exigir que a correção parta da configuração já aceita. Preservar o histórico das propostas e aplicar o [ADR-180](../adr/ADR-180.md) à rotina em execução.

## ARQ-10.09 — Quem retorna ao workspace recupera os acessos individuais anteriores?

Uma pessoa saiu de um workspace familiar e perdeu o acesso a um extrato [restrito](../adr/ADR-174.md) de outro titular. Meses depois, aceita um novo convite com o mesmo papel. A seleção anterior deve voltar a valer?

| Opção | Efeito do novo vínculo | Consequência |
|---|---|---|
| A · Recuperar seleções anteriores | Restaurar as seleções de consulta ainda registradas se o novo papel permitir. | Facilita o retorno, mas pode reabrir documentos que o titular não pretendia compartilhar novamente. |
| B · Exigir nova seleção | Encerrar as seleções individuais com a saída e exigir nova inclusão por recurso restrito. | Evita restaurar acessos antigos, mas exige revisar os recursos que precisam ser compartilhados novamente. |

### Decisão aprovada · [ADR-182](../adr/ADR-182.md)

**Opção B.** Encerrar as seleções individuais quando o vínculo terminar. Tratar o novo convite aceito como um novo vínculo. Manter o histórico das seleções antigas e exigir que o titular ou um [delegado autorizado](../adr/ADR-176.md) inclua novamente o membro em cada recurso restrito. Recursos compartilhados com todo o espaço seguem as permissões do novo papel.

Esta questão trata da consulta a recursos restritos de terceiros após o encerramento do vínculo. A titularidade de recursos próprios e a suspensão temporária do vínculo ficam fora desta decisão.

## ARQ-10.10 — Como tratar a consulta a recursos restritos após suspensão temporária?

Uma pessoa teve o vínculo suspenso temporariamente, sem sair do workspace. Durante a suspensão, o titular retirou seu acesso a um dos dois documentos restritos que ela podia consultar. O que acontece com o segundo documento ao reativar o mesmo vínculo?

Durante a suspensão, o membro não tem acesso ao workspace. O [ADR-182](../adr/ADR-182.md) continua valendo quando o vínculo é encerrado e há novo convite.

| Opção | Reativação do mesmo vínculo | Consequência |
|---|---|---|
| A · Exigir nova seleção | Encerrar as seleções de consulta ao suspender o vínculo. | Exige revisão de todos os acessos, inclusive após pausas breves. |
| B · Revalidar seleções mantidas | Preservar as seleções durante a suspensão e conferir as permissões atuais na reativação. | Reduz o trabalho de reconfiguração, mas pode restabelecer uma seleção antiga que o titular esqueceu de remover. |

### Decisão aprovada · [ADR-183](../adr/ADR-183.md)

**Opção B.** Preservar as seleções e permitir ao titular revisá-las ou retirá-las durante a suspensão. Na reativação, verificar o mesmo vínculo, o papel atual e a lista vigente de cada recurso conforme o [ADR-174](../adr/ADR-174.md). No exemplo, liberar apenas o segundo documento se todos os requisitos continuarem atendidos.

Esta decisão trata apenas da consulta a recursos restritos de terceiros. As [delegações encerradas por perda de permissão](../adr/ADR-177.md) continuam exigindo nova concessão.

## ARQ-10.11 — Como transferir a titularidade de um projeto antes de sair do workspace?

A pessoa responsável por um [projeto de reforma](../features/FEATURE-15.md) vai sair do espaço familiar e quer transferir a titularidade do projeto a outro participante. Como confirmar a troca?

| Opção | Transferência voluntária | Consequência |
|---|---|---|
| A · Indicação direta | O titular escolhe um participante elegível e confirma a transferência. | Conclui a troca em uma etapa, mas o destinatário pode assumir a gestão sem concordar. |
| B · Aceitação pelo destinatário | O titular indica um participante elegível e a transferência só se efetiva após o aceite dele. | Evita atribuir a gestão sem concordância, mas a solicitação pode ficar pendente até a saída. |

### Decisão aprovada · [ADR-184](../adr/ADR-184.md)

**Opção B.** Permitir ao destinatário aceitar ou recusar a transferência. Manter a titularidade atual enquanto a proposta estiver pendente ou se for recusada. No aceite, revalidar no servidor a autoridade do titular e a elegibilidade do destinatário no mesmo workspace. Se o titular sair antes do aceite, invalidar a solicitação. A transferência deve abranger apenas o projeto, preservando a titularidade e as permissões próprias de contas, carteiras e documentos vinculados.

A destinação de projetos sem transferência concluída e a saída involuntária ficam para decisão separada.

## ARQ-10.12 — O que acontece com o projeto se o titular sair sem concluir a transferência?

O titular de um projeto de reforma sai do workspace antes de o destinatário aceitar a [transferência](../adr/ADR-184.md). A solicitação foi invalidada. Os demais participantes podem continuar consultando o orçamento já compartilhado?

| Opção | Consulta após a saída | Consequência |
|---|---|---|
| A · Bloqueio integral | Suspender a consulta e a edição até regularizar a titularidade. | Evita acesso durante a pendência, mas interrompe consultas que o titular já havia autorizado. |
| B · Somente leitura para participantes autorizados | Preservar a consulta de quem já tinha acesso e continua elegível. Bloquear alterações e novas concessões. | Mantém o orçamento disponível, mas exige distinguir os participantes anteriores dos novos membros. |

### Decisão aprovada · [ADR-185](../adr/ADR-185.md)

**Opção B.** Após o encerramento do vínculo, voluntário ou involuntário, preservar o projeto com titularidade pendente, sem atribuir automaticamente um novo titular. Permitir somente leitura e bloquear edição, exclusão e novas concessões. Limitar a consulta a quem já podia acessar o projeto antes da saída e ainda atende às [permissões atuais](../adr/ADR-174.md). Respeitar revogações e impedir que um [novo vínculo](../adr/ADR-182.md) herde o acesso anterior.

Um projeto privado permanece inacessível aos demais membros. Contas, carteiras e documentos vinculados seguem suas próprias permissões. O [ADR-186](../adr/ADR-186.md) define a regularização com aprovação de outro participante.

## ARQ-10.13 — Quem pode assumir um projeto com titularidade pendente?

Duas pessoas ainda podem consultar um [projeto de reforma com titularidade pendente](../adr/ADR-185.md). Uma delas quer assumir a gestão para atualizar o cronograma. Quem deve confirmar essa mudança?

| Opção | Regularização | Consequência |
|---|---|---|
| A · Solicitação individual | Permitir que um participante elegível assuma o projeto após confirmar a solicitação e passar pela validação do servidor. | Agiliza a retomada, mas permite que uma pessoa assuma a gestão sem consultar os demais. |
| B · Confirmação por outra pessoa | Exigir a solicitação de um participante elegível e a aprovação de outro participante autorizado a confirmar a troca. | Evita uma decisão unilateral, mas pode prolongar a pendência se faltar um segundo participante habilitado. |

### Decisão aprovada · [ADR-186](../adr/ADR-186.md)

**Opção B.** Exigir aprovação por outra pessoa e impedir que o solicitante aprove o próprio pedido. Registrar a troca na auditoria. Exigir que ambos já tenham acesso válido ao projeto e que seus papéis permitam as respectivas ações. O servidor deve revalidar os dois vínculos e a pendência antes de registrar a troca. Preservar o histórico e as permissões próprias dos recursos vinculados. Até a confirmação, manter as restrições do [ADR-185](../adr/ADR-185.md).

A decisão não concede acesso a administradores externos ao projeto. Projetos privados permanecem inacessíveis aos demais membros. O [ADR-187](../adr/ADR-187.md) trata da ausência de outro aprovador habilitado.

## ARQ-10.14 — Como proceder quando falta uma segunda pessoa habilitada?

Após a saída do titular de um projeto familiar, resta uma única pessoa autorizada a consultar o orçamento. Ela não pode aprovar a própria solicitação pelo [ADR-186](../adr/ADR-186.md). Seria possível prever essa situação antes da saída?

| Opção | Tratamento | Consequência |
|---|---|---|
| A · Manter somente leitura | Aguardar até que seja possível cumprir a regra de aprovação por outra pessoa. | Evita exceções, mas o projeto pode permanecer sem gestão indefinidamente. |
| B · Permitir indicação prévia de sucessor | Enquanto ativo, o titular pode indicar um participante autorizado para assumir o projeto se após sua saída faltar outra pessoa habilitada a aprovar a troca. | Permite planejar a continuidade, mas exige controlar a validade e a revogação da indicação. |

### Decisão aprovada · [ADR-187](../adr/ADR-187.md)

**Opção B.** Permitir ao titular indicar, substituir ou revogar um sucessor por projeto enquanto ativo. Exigir aceite do indicado após a saída e registrar toda a operação na auditoria. Registrar a indicação separadamente de uma [transferência voluntária](../adr/ADR-184.md) que não chegou a ser aceita. Uma solicitação invalidada não vale como indicação.

Antes da troca, revalidar a indicação, o vínculo original, a elegibilidade do indicado e a ausência de outro aprovador habilitado. Sem indicação válida ou aceite, manter a [titularidade pendente](../adr/ADR-185.md). Não permitir indicação retroativa nem ampliar o acesso a projetos privados.

## ARQ-10.15 — Quem pode editar o planejamento de um projeto ativo?

Duas pessoas podem [consultar um projeto de reforma](../adr/ADR-174.md). O titular quer que uma delas atualize o cronograma e o orçamento previsto, enquanto a outra apenas acompanha o progresso. Como conceder essa permissão na V1.0?

| Opção | Edição do planejamento | Consequência |
|---|---|---|
| A · Somente o titular | Reservar ao titular a edição do planejamento. | Simplifica o controle, mas concentra as atualizações em uma pessoa. |
| B · Editores por projeto | Permitir que o titular autorize individualmente participantes cujo papel permita editar. | Distribui o trabalho, mas exige controlar e revogar as permissões por projeto. |

### Decisão aprovada · [ADR-188](../adr/ADR-188.md)

**Opção B.** Exigir vínculo ativo, permissão pelo papel, acesso de consulta e concessão explícita e revogável pelo titular para cada colaborador e projeto. Revalidar no servidor antes de salvar. Limitar a edição ao planejamento, como cronograma, marcos e orçamento previsto.

Na [UX-43](../ux/43-encerramento-projetos.md), somente o titular vigente pode confirmar “Atividades concluídas” após revisar as pendências autorizadas. Preservar compromissos, reservas e metas. Mostrar a situação financeira separadamente, sem afirmar quitação quando a cobertura for insuficiente. Recusar encerramento por editor ou durante pendência de titularidade. Revalidar o estado ativo também nas gravações iniciadas antes da conclusão.

A edição por si só não permite alterar lançamentos efetivos, administrar participantes, transferir a titularidade, excluir o projeto ou modificar recursos vinculados. Os cálculos continuam no [motor financeiro](ARQ-05-financial.md). Projetos com [titularidade pendente](../adr/ADR-185.md) permanecem somente para leitura.

## ARQ-10.16 — O que acontece com os editores quando o projeto muda de titular?

Um projeto de reforma tem dois [editores](../adr/ADR-188.md). Após a [transferência de titularidade](../adr/ADR-184.md), ambos continuam autorizados a consultar o projeto e seus papéis permitem editar. Quem poderá salvar mudanças no cronograma?

| Opção | Tratamento das concessões anteriores | Consequência |
|---|---|---|
| A · Manter as concessões válidas | Revalidar os requisitos atuais de cada editor e preservar as concessões elegíveis. | Evita interrupções, mas o novo titular pode desconhecer quem consegue alterar o planejamento. |
| B · Exigir confirmação do novo titular | Mostrar os editores anteriores e exigir uma escolha explícita sobre quem poderá continuar editando. | Dá ao novo titular controle sobre a equipe, mas pode interromper atualizações até a revisão. |

### Decisão aprovada · [ADR-189](../adr/ADR-189.md)

**Opção B.** Mostrar ao novo titular a lista de editores anteriores e permitir que confirme individualmente os editores elegíveis ao assumir o projeto ou depois. A partir da troca, impedir o salvamento por colaboradores ainda sem confirmação, inclusive em formulários já abertos. Preservar a consulta enquanto autorizada pelo [ADR-174](../adr/ADR-174.md).

Aplicar a regra também à [regularização](../adr/ADR-186.md) e à [sucessão](../adr/ADR-187.md). Enquanto a titularidade estiver pendente, manter o projeto somente para leitura.

## Melhoria futura · ARQ-10.17 a ARQ-10.19

O [ADR-192](../adr/ADR-192.md) adia todo o MFA, inclusive para administradores. As três decisões a seguir preservam o desenho aprovado para retomada futura e ficam fora da V1.0.

## ARQ-10.17 — Quando exigir autenticação multifator?

A [FEATURE 30](../features/FEATURE-30.md) registra a autenticação multifator (MFA) como melhoria futura. Uma pessoa que acabou de criar uma conta precisa configurar o segundo fator antes de começar a usar seu espaço pessoal?

| Opção | Exigência para pessoas | Consequência |
|---|---|---|
| A · Desde o primeiro acesso | Exigir MFA de todos antes de acessar qualquer workspace ou a administração da plataforma. | Uniformiza a regra, mas exige configurar o segundo fator já no primeiro acesso. |
| B · Por tipo de acesso e ação | Exigir MFA no acesso administrativo e em ações sensíveis dos usuários. Deixar a ativação opcional para o acesso cotidiano dos demais usuários. | Permite começar sem configurar o segundo fator, mas exige definir as ações protegidas e deixa consultas comuns disponíveis com apenas um fator. |

### Decisão aprovada · [ADR-190](../adr/ADR-190.md) · Melhoria futura

**Opção B.** Permitir ativação voluntária para todos os acessos desde o cadastro. Para usuários comuns, manter o MFA opcional nas consultas cotidianas. Exigir MFA para acesso humano à [administração da plataforma](../features/FEATURE-31.md) e antes de concluir ações sensíveis. Se faltar configuração, interromper a ação até que o usuário conclua a configuração e a verificação.

Exportação integral de dados e transferência de titularidade são exemplos propostos. A lista de ações, os métodos aceitos e a recuperação de acesso ficam para decisões específicas. As [identidades de execução das automações](../adr/ADR-086.md) ficam fora desta questão.

## ARQ-10.18 — Quais ações dos usuários exigirão MFA quando a melhoria for ativada?

Um usuário pode consultar o próprio saldo sem ter ativado o [MFA para todos os acessos](../adr/ADR-190.md). Se ele decidir compartilhar um extrato privado, deve concluir a verificação antes de liberar o documento?

| Opção | Ações protegidas | Consequência |
|---|---|---|
| A · Conta, exportação e titularidade | Exigir MFA para alterar senha, e-mail de acesso ou fatores de autenticação, excluir a conta, exportar todos os dados e transferir titularidade de projeto. | Reduz interrupções, mas permite ampliar o acesso a dados privados com apenas um fator. |
| B · Incluir ampliações de acesso | Proteger também convites ao workspace, inclusão de leitores, ampliação de visibilidade ou papel, concessão de edição e delegação de compartilhamento. | Acrescenta uma verificação ao conceder acesso ou privilégios a terceiros, com impacto sobre a colaboração frequente. |

### Decisão aprovada · [ADR-191](../adr/ADR-191.md) · Melhoria futura

**Opção B.** Exigir MFA antes de efetivar as ações das duas linhas, inclusive desativar o MFA ou compartilhar um documento privado. Abranger também a indicação de sucessor e as confirmações que efetivam uma mudança de titularidade. Preservar as verificações de papel, vínculo e recurso. Uma retirada de permissões de terceiros sem ampliação simultânea deve continuar disponível sem exigência adicional de MFA por esta regra.

O cadastro inicial e a consulta cotidiana de saldo seguem o ADR-190. A recuperação de acesso em caso de perda de um fator fica pendente para a retomada. O ADR-192 registra o aproveitamento de uma verificação recente.

## ARQ-10.19 — Quando aproveitar uma verificação MFA recente?

Uma pessoa acabou de verificar o segundo fator para convidar um familiar e quer convidar outro para o mesmo workspace. O servidor pode aproveitar a verificação anterior para o segundo [convite](../adr/ADR-191.md)?

| Opção | Verificação | Consequência |
|---|---|---|
| A · A cada ação | Solicitar nova verificação MFA em cada operação protegida. | Simplifica a regra, mas repete a solicitação em tarefas semelhantes. |
| B · Janela limitada para colaboração | Permitir o uso de uma verificação recente para a mesma ação de colaboração na mesma sessão, workspace e recurso aplicável. | Reduz interrupções, mas uma sessão comprometida pode permitir outras concessões durante a janela. |

### Decisão aprovada · [ADR-192](../adr/ADR-192.md) · Melhoria futura

**Opção B.** Limitar o aproveitamento a convites, inclusão de leitores e concessão de edição, sem misturar esses tipos de ação. Confirmar cada operação e revalidar as permissões no servidor. Exigir nova verificação se mudar o contexto ou expirar a janela. Bloquear sessões revogadas. Nunca reutilizar o código de uso único.

Para as demais ações do [ADR-191](../adr/ADR-191.md), exigir nova verificação por operação. A [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html) recomenda reautenticar com um fator já cadastrado antes de substituir fatores. A duração da janela e a recuperação de acesso ficam para decisões posteriores.

## ARQ-10.20 — Como o usuário poderá encerrar sessões na V1.0?

Uma pessoa deixou a conta aberta em um computador compartilhado e quer encerrar aquele acesso pelo celular. A [FEATURE 30](../features/FEATURE-30.md) prevê gestão de sessões e dispositivos.

| Opção | Controle disponível | Consequência |
|---|---|---|
| A · Encerramento conjunto | Sair da sessão atual ou encerrar todas as demais. | Simplifica o controle, mas desconecta também os outros dispositivos em uso. |
| B · Encerramento individual e conjunto | Listar sessões ativas e permitir encerrar uma sessão específica ou todas as demais. | Permite agir com precisão, mas exige distinguir sessões semelhantes e manter a lista atualizada. |

### Decisão aprovada · [ADR-193](../adr/ADR-193.md)

**Opção B.** Destacar a sessão atual e mostrar o aplicativo, o dispositivo quando identificável e a última atividade. Permitir sair da sessão atual, encerrar outra ou encerrar todas as demais. Validar no servidor que as sessões pertencem ao usuário e impedir novos acessos e renovações pelas sessões encerradas.

## ARQ-10.21 — Como interromper fluxos já abertos quando a sessão é encerrada?

Um computador acompanha uma importação pelo [WatchJob](ARQ-03-grpc.md) e recebe notificações. Pelo celular, o usuário [encerra a sessão do computador](../adr/ADR-193.md). Como impedir a entrega de novas atualizações por conexões já abertas?

| Opção | Tratamento dos fluxos da sessão encerrada | Consequência |
|---|---|---|
| A · Verificar antes de enviar | Revalidar a sessão antes de cada envio e interromper o fluxo na primeira tentativa após o encerramento. | Simplifica a coordenação, mas um fluxo ocioso pode permanecer aberto até o próximo envio. |
| B · Interromper ativamente e verificar antes de enviar | Sinalizar o encerramento aos fluxos da sessão e manter a verificação antes de cada envio. | Libera também fluxos ociosos, mas exige localizar os fluxos da sessão correta e lidar com avisos atrasados. |

### Decisão aprovada · [ADR-194](../adr/ADR-194.md)

**Opção B.** Interromper ativamente os fluxos de progresso, notificações e respostas de IA associados à sessão encerrada, inclusive os ociosos. Revalidar antes de enviar novos dados mesmo se o aviso atrasar. Preservar as demais sessões e exigir autenticação válida para reconectar.

O encerramento do acompanhamento não equivale a um [pedido de cancelamento](../adr/ADR-154.md) da tarefa persistente. O servidor continua responsável por revalidar as permissões de execução.

## ARQ-10.22 — O que fazer com as sessões ativas após a recuperação de senha?

O usuário esqueceu a senha e concluiu a redefinição pelo celular. Ainda há uma sessão aberta em um computador compartilhado. A decisão trata da recuperação concluída, sem afetar o simples pedido de recuperação ou a troca de senha feita dentro de uma sessão autenticada.

| Opção | Após concluir a recuperação | Consequência |
|---|---|---|
| A · Deixar o usuário escolher | Oferecer a opção de encerrar todas as sessões anteriores. | Poupa o usuário de entrar novamente nos dispositivos mantidos, mas o usuário pode deixar ativa uma sessão desconhecida. |
| B · Encerrar todas automaticamente | Invalidar todas as sessões anteriores da conta e exigir novo login. | Impede o uso das sessões antigas, mas exige nova autenticação em cada dispositivo. |

### Decisão aprovada · [ADR-195](../adr/ADR-195.md)

**Opção B.** Após a redefinição bem-sucedida, invalidar as [sessões anteriores](../adr/ADR-193.md), inclusive no dispositivo usado para a recuperação, e [interromper os fluxos associados](../adr/ADR-194.md). Solicitar novo login sem criar uma sessão automaticamente. O pedido inicial, por si só, não encerra sessões.

O [guia de recuperação de senha da OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html) descreve as duas alternativas e recomenda invalidar sessões existentes após a recuperação em casos de suspeita de comprometimento.

## ARQ-10.23 — O que acontece com as sessões após uma troca voluntária de senha?

Uma pessoa já autenticada no celular sabe a senha atual e decide alterá-la nas configurações. Também há uma sessão no computador. Após confirmar a senha atual e concluir a troca, ela precisa entrar novamente no celular?

| Opção | Após a troca bem-sucedida | Consequência |
|---|---|---|
| A · Pedir novo login em todos os dispositivos | Encerrar todas as sessões e repetir o fluxo de login inclusive no celular. | Uniformiza a saída com a recuperação de senha, mas exige outra autenticação logo após a confirmação. |
| B · Criar nova sessão apenas no dispositivo da troca | Invalidar todas as sessões anteriores e emitir uma nova somente para o cliente que confirmou a senha atual. | Evita repetir o login nesse cliente, mas exige substituir a sessão sem manter válidas as credenciais antigas. |

### Decisão aprovada · [ADR-196](../adr/ADR-196.md)

**Opção B.** Exigir a senha atual antes de concluir a alteração. Após a troca, invalidar todas as sessões anteriores, inclusive as do mesmo dispositivo, e criar uma nova somente para o cliente que confirmou a senha atual. Se a nova sessão não puder ser criada após a troca, solicitar novo login. A [recuperação de senha](../adr/ADR-195.md) continua exigindo novo login em todos os dispositivos.

O [guia de gestão de sessões da OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html) orienta renovar o identificador de sessão em mudanças de senha. A escolha entre as duas opções é uma decisão do produto.

## ARQ-10.24 — Como avisar o usuário após uma alteração ou recuperação de senha?

Uma pessoa conclui a [troca voluntária](../adr/ADR-196.md) ou a [recuperação de senha](../adr/ADR-195.md). Como permitir que ela identifique uma mudança que não reconhece, inclusive se não tiver visto o e-mail?

| Opção | Canais de aviso | Consequência |
|---|---|---|
| A · E-mail | Enviar aviso ao e-mail verificado da conta após a conclusão. | Simplifica a entrega, mas o aviso pode passar despercebido na caixa de entrada. |
| B · E-mail e aplicativo | Enviar o e-mail e registrar um aviso privado na conta, disponível após autenticação. | Permite consultar o evento depois, mas exige controlar acesso e retenção dos avisos. |

### Decisão aprovada · [ADR-197](../adr/ADR-197.md)

**Opção B.** Enviar o aviso ao e-mail verificado e registrá-lo no aplicativo com acesso à central de segurança. Informar o tipo de alteração, a data, o horário e como agir se a pessoa não reconhecer a mudança. O aviso pertence ao usuário e não deve aparecer para outros membros do workspace. O aplicativo só pode exibi-lo em uma sessão válida. Omitir senhas, códigos, links de recuperação e dados financeiros.

O [guia da OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html) recomenda avisar por e-mail após a redefinição sem incluir a senha. O aviso no aplicativo e a extensão à troca voluntária foram aprovados para a V1.0.

## ARQ-10.25 — Como confirmar a troca do e-mail de acesso?

Uma pessoa autenticada quer substituir o e-mail usado para entrar e recuperar a conta. Ela tem acesso aos dois endereços. Quais confirmações devem ser exigidas antes de efetivar a mudança?

| Opção | Após validar a sessão e a senha atual | Consequência |
|---|---|---|
| A · Confirmar o novo endereço | Exigir confirmação no novo e-mail e apenas avisar o endereço atual. | Simplifica a troca, mas a alteração pode ser concluída sem a participação de quem controla o endereço atual. |
| B · Confirmar ambos os endereços | Manter a alteração pendente até receber confirmações separadas no e-mail atual e no novo. | Exige acesso às duas caixas de entrada e um fluxo separado para quem perdeu acesso à antiga. |

### Decisão aprovada · [ADR-198](../adr/ADR-198.md)

**Opção B.** Validar a sessão e a senha atual. Enviar uma confirmação a cada endereço. Manter o endereço atual para login e recuperação até concluir as duas confirmações da mesma solicitação. Usar confirmações individuais com prazo de validade. Se a solicitação expirar ou for cancelada, manter o cadastro anterior.

A [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html) recomenda confirmar ambos os endereços quando a conta não utiliza autenticação multifator. O [adiamento do MFA](../adr/ADR-192.md) permanece vigente. A recuperação sem acesso à caixa anterior fica para decisão separada.

## ARQ-10.26 — Como trocar o e-mail quando o usuário perdeu acesso à caixa anterior?

Uma pessoa ainda sabe a senha da plataforma, mas perdeu a caixa de entrada da antiga empresa. Ela consegue confirmar um novo e-mail, porém não consegue concluir a [troca convencional](../adr/ADR-198.md).

| Opção | Recuperação | Consequência |
|---|---|---|
| A · Recuperar primeiro a caixa antiga | Manter a dupla confirmação como único caminho na V1.0. | Simplifica o fluxo, mas pode impedir a troca definitivamente se o provedor desativou o endereço. |
| B · Código de recuperação prévio | Permitir substituir a confirmação da caixa antiga por um código de recuperação de uso único obtido antes da perda. Exigir também a senha atual e a confirmação do novo e-mail. | Permite recuperar o acesso sem depender do provedor anterior, mas exige guardar o código em segurança e controlar sua emissão. |

### Decisão aprovada · [ADR-199](../adr/ADR-199.md)

**Opção B.** Oferecer o código enquanto o usuário ainda controla o e-mail cadastrado. Vincular sua emissão à verificação desse endereço. Na troca, validar a senha atual, o código e a confirmação do novo endereço. Limitar tentativas, invalidar o código usado e fornecer um substituto após a conclusão. Avisar o endereço anterior sobre a troca sem incluir o código. O login cotidiano permanece inalterado.

O [NIST SP 800-63B-4, seção 4.2.1.1](https://pages.nist.gov/800-63-4/sp800-63b.html) descreve códigos de recuperação guardados pelo usuário fora do serviço. A combinação com senha atual e confirmação do novo endereço é uma decisão do produto. O caso sem código e sem acesso à caixa antiga permanece em aberto.

## ARQ-10.27 — Como proceder sem o código e sem acesso ao e-mail anterior?

A pessoa sabe a senha atual, mas perdeu o [código de recuperação](../adr/ADR-199.md) e a empresa desativou sua caixa de entrada. Que alternativa oferecer na V1.0?

| Opção | Tratamento | Consequência |
|---|---|---|
| A · Manter os caminhos aprovados | Exigir acesso ao endereço anterior ou o código guardado previamente. | Reduz o número de canais de recuperação, mas pode impedir a mudança de endereço definitivamente. |
| B · E-mail alternativo pré-verificado | Permitir cadastrar antecipadamente um endereço de recuperação opcional. Enviar a ele uma confirmação temporária quando faltar o código guardado. | Oferece outra saída, mas uma caixa alternativa desatualizada ou comprometida também representa risco. |

### Decisão aprovada · [ADR-200](../adr/ADR-200.md)

**Opção B.** Exigir controle do endereço principal e confirmação do alternativo durante o cadastro prévio. Para trocar o e-mail de acesso, exigir sessão válida, senha atual, código temporário enviado ao canal alternativo previamente verificado e confirmação do novo endereço. Limitar as tentativas, confirmar a conclusão ao usuário e avisar o endereço anterior.

Sem um canal previamente verificado ou o código, manter a troca bloqueada. A senha e um novo e-mail informado durante a solicitação são insuficientes. O [NIST SP 800-63B-4, seção 4.2.1.2](https://pages.nist.gov/800-63-4/sp800-63b.html) descreve códigos temporários enviados a endereços de recuperação. A aplicação desse mecanismo à troca de e-mail é uma decisão do produto.

## ARQ-10.28 — Como substituir ou remover o e-mail alternativo?

Uma pessoa ainda controla a caixa principal, mas perdeu o acesso ao [e-mail alternativo](../adr/ADR-200.md). Deve conseguir removê-lo ou substituí-lo sem confirmar pela caixa perdida?

Nas duas opções, exigir sessão válida, senha atual e confirmação pelo e-mail principal. Para substituição, verificar também o novo endereço alternativo antes de ativá-lo.

| Opção | Papel do alternativo anterior | Consequência |
|---|---|---|
| A · Exigir confirmação | Exigir também a aprovação pelo alternativo anterior. | Acrescenta uma confirmação, mas impede retirar uma caixa perdida por esse fluxo. |
| B · Enviar aviso | Avisar o alternativo anterior sem depender da aprovação por esse canal. | Permite retirar uma caixa inacessível, mas concentra a autorização na senha e no e-mail principal. |

### Decisão aprovada · [ADR-201](../adr/ADR-201.md)

**Opção B.** Dispensar a confirmação pela caixa alternativa anterior. Permitir remover o alternativo sem indicar um substituto. Ao concluir a remoção ou troca, invalidar códigos de recuperação temporários enviados ao endereço retirado. Avisar o principal e o alternativo anterior sem revelar o novo endereço ou códigos. Manter o código guardado do [ADR-199](../adr/ADR-199.md) independente dessa alteração.

## ARQ-10.29 — Como selecionar os dados para exportação por workspace?

Uma pessoa participa de um espaço pessoal e de um familiar. Ela quer exportar apenas as movimentações do último ano de uma conta do espaço familiar. Quais opções oferecer na [FEATURE 30](../features/FEATURE-30.md)?

| Opção | Conteúdo da exportação | Consequência |
|---|---|---|
| A · Integral por workspace | Gerar um pacote com todos os dados que o usuário pode exportar no espaço escolhido. | Simplifica a seleção, mas inclui informações além do necessário para pedidos específicos. |
| B · Integral ou seletiva | Permitir o pacote integral ou a seleção de categorias, recursos e períodos aplicáveis dentro de um único espaço. | Reduz o volume de dados desnecessários, mas exige tratar vínculos entre registros e explicar o que foi incluído. |

### Decisão aprovada · [ADR-202](../adr/ADR-202.md)

**Opção B.** Permitir exportação integral ou seletiva por categoria, recurso e período aplicável, em um único workspace por solicitação. Mostrar o resumo antes da confirmação. Exigir seleção explícita de documentos e anexos em ambos os modos. No exemplo, incluir apenas as movimentações autorizadas da conta e do período selecionados. Não incluir automaticamente documentos vinculados nem dados de outro espaço.

Validar no servidor as permissões de exportação por workspace e recurso conforme a [REV-04](REVIEW.md). As permissões seguem os ADRs 203 e 204 e os formatos seguem o [ADR-206](../adr/ADR-206.md). A entrega segue o [ADR-208](../adr/ADR-208.md). A [L09](GAPS.md) permanece aberta.

## ARQ-10.30 — Quem pode exportar dados compartilhados por outra pessoa?

Um membro do espaço familiar pode [consultar um extrato restrito](../adr/ADR-174.md). Ele seleciona o documento para [exportação](../adr/ADR-202.md). A permissão de consulta e um papel que permite exportar são suficientes?

| Opção | Regra para recursos de terceiros | Consequência |
|---|---|---|
| A · Papel e consulta | Permitir a exportação se o papel autorizar essa ação e o membro puder consultar o recurso. | Simplifica a configuração, mas o titular pode compartilhar para leitura sem perceber que o arquivo poderá ser exportado. |
| B · Autorização específica | Exigir também uma concessão explícita do titular ao membro para exportar aquele recurso. | Dá ao titular controle sobre a inclusão em pacotes, mas exige gerenciar uma permissão adicional. |

### Decisão aprovada · [ADR-203](../adr/ADR-203.md)

**Opção B.** Separar a permissão de exportação da consulta, da edição e da gestão de participantes. Exigir vínculo ativo, papel compatível, acesso de consulta vigente e concessão do titular para o recurso de terceiro. Permitir revogar a exportação mantendo a consulta. Aplicar a mesma regra aos dois modos de exportação.

Esta questão trata dos pacotes de dados do workspace. O ADR-204 detalha os recursos próprios e o ADR-206 define os formatos. A entrega segue o [ADR-208](../adr/ADR-208.md).

## ARQ-10.31 — Como definir a exportação de recursos próprios no workspace?

Uma pessoa é titular de uma conta no espaço familiar e também pode consultar uma conta de outro membro. O papel dela deve permitir exportar a própria conta sem habilitar a exportação de recursos de terceiros?

| Opção | Permissão pelo papel | Consequência |
|---|---|---|
| A · Permissão única | Usar uma permissão geral de exportação. Para recursos de terceiros, exigir também as condições do [ADR-203](../adr/ADR-203.md). | Simplifica os papéis, mas impede liberar somente a exportação de recursos próprios no nível do papel. |
| B · Permissões separadas | Distinguir no papel a exportação de recursos próprios da exportação de recursos de terceiros. | Permite limitar um papel aos recursos próprios, mas exige configurar e testar as duas permissões. |

### Decisão aprovada · [ADR-204](../adr/ADR-204.md)

**Opção B.** Para recursos próprios, exigir vínculo ativo, consulta vigente, titularidade atual e permissão de exportar recursos próprios, sem solicitar uma concessão do usuário a si mesmo. Para cada recurso de terceiro, exigir a permissão específica no papel e aplicar o ADR-203. Conferir os vínculos separadamente, inclusive quando um documento de terceiro estiver associado à conta do solicitante.

A decisão trata apenas dos [pacotes do workspace](../adr/ADR-202.md). A titularidade do espaço não torna o usuário titular de todos os recursos nele cadastrados.

## ARQ-10.32 — Como tratar uma revogação durante a exportação?

O usuário solicitou um pacote com uma conta própria e um extrato de terceiro. Antes do download, o titular revogou a [permissão de exportar o extrato](../adr/ADR-203.md). Como tratar os dados que ainda podem ser exportados?

Em ambas as opções, revalidar as [permissões por recurso](../adr/ADR-204.md) durante a geração e antes de liberar o arquivo. Bloquear qualquer pacote que ainda contenha dados revogados.

| Opção | Tratamento do pedido | Consequência |
|---|---|---|
| A · Cancelar o pedido | Invalidar o pacote e exigir nova solicitação. | Simplifica a operação, mas o usuário precisa refazer a seleção. |
| B · Revisar a seleção restante | Apresentar um resumo atualizado dos itens ainda autorizados e gerar outro pacote após confirmação. | Preserva os filtros escolhidos, mas exige revisar vínculos e impedir o acesso ao arquivo anterior. |

### Decisão aprovada · [ADR-205](../adr/ADR-205.md)

**Opção B.** Invalidar o pacote anterior e preservar os filtros. Restringir o novo resumo à seleção original ainda autorizada, sem revelar detalhes dos itens removidos. Exigir nova confirmação antes de gerar outro pacote. Revalidar as permissões na geração e antes de liberar o download. Se o vínculo com o workspace tiver terminado ou nenhum item permanecer elegível, encerrar o pedido sem oferecer download.

## ARQ-10.33 — Quais formatos oferecer para os dados exportados?

Uma pessoa quer analisar as movimentações em uma planilha. Outra quer levar os dados para um sistema que precisa reconstruir os vínculos entre contas, faturas e lançamentos. Quais formatos oferecer na V1.0?

| Opção | Formatos | Consequência |
|---|---|---|
| A · CSV | Um arquivo tabular por conjunto de dados, com campos de referência para relacionar os registros. | Simplifica a geração, mas exige cruzar tabelas para reconstruir os vínculos. |
| B · CSV e JSON | Permitir escolher CSV, JSON estruturado ou ambos na mesma solicitação. | Atende planilhas e integrações, mas exige verificar a equivalência dos dois formatos. |

### Decisão aprovada · [ADR-206](../adr/ADR-206.md)

**Opção B.** Oferecer CSV, JSON ou ambos na mesma solicitação. Usar a mesma [seleção autorizada](../adr/ADR-205.md) nos dois formatos. Preservar valores decimais, quantidades de criptoativos, moedas, taxas de câmbio históricas, datas, identificadores, vínculos permitidos e valores históricos liquidados conforme o [motor financeiro](ARQ-05-financial.md). Separar previsões de movimentações efetivas. No JSON, representar valores decimais como texto para preservar a precisão.

A escolha de formato se aplica aos dados estruturados. Documentos e anexos continuam sujeitos à [seleção explícita](../adr/ADR-202.md). O [ADR-207](../adr/ADR-207.md) define o empacotamento. A entrega segue o [ADR-208](../adr/ADR-208.md).

## ARQ-10.34 — Como organizar o pacote de exportação?

Uma pessoa solicitou [CSV e JSON](../adr/ADR-206.md) e selecionou comprovantes de várias contas. Como facilitar a conferência dos arquivos e a identificação dos comprovantes de cada lançamento?

| Opção | Organização | Consequência |
|---|---|---|
| A · Arquivos separados | Disponibilizar os arquivos individualmente, com nomes e referências nos dados. | Permite baixar itens isolados, mas exige reunir os arquivos e conferir se falta algum. |
| B · ZIP com índice | Reunir dados e anexos autorizados em pastas dentro de um ZIP, com um índice do conteúdo. | Facilita conferir o conjunto, mas exige preparar o pacote e pode aumentar o tempo de espera em exportações grandes. |

### Decisão aprovada · [ADR-207](../adr/ADR-207.md)

**Opção B.** Reunir em um ZIP os formatos escolhidos e os anexos autorizados, separados em pastas. Incluir cada anexo selecionado uma única vez e usar referências para relacioná-lo aos registros autorizados. Incluir um índice legível em texto e um arquivo de inventário em JSON com a versão do formato, os caminhos e as contagens por conjunto.

Aplicar a [revisão após revogação](../adr/ADR-205.md) também aos índices e nomes dos arquivos. O [ADR-208](../adr/ADR-208.md) define o canal de entrega. O prazo segue o [ADR-209](../adr/ADR-209.md).

## ARQ-10.35 — Como entregar o pacote de exportação ao solicitante?

Uma pessoa solicita um [ZIP](../adr/ADR-207.md) com vários anexos e fecha o aplicativo antes do fim da geração. Como ela saberá que o arquivo está pronto?

Nas duas opções, disponibilizar o download apenas ao solicitante em sessão válida no aplicativo. Revalidar vínculo e permissões no servidor antes da liberação conforme o [ADR-205](../adr/ADR-205.md).

| Opção | Aviso de disponibilidade | Consequência |
|---|---|---|
| A · Apenas no aplicativo | Mostrar o status do pedido e um aviso privado quando o pacote estiver pronto. | Evita mensagens externas, mas o solicitante só verá o aviso ao voltar ao aplicativo. |
| B · Aplicativo e e-mail | Além do aviso privado, enviar uma mensagem ao e-mail verificado da conta orientando o solicitante a abrir o aplicativo. | Permite acompanhar a conclusão fora do aplicativo, mas o e-mail revela que houve uma solicitação de exportação. |

### Decisão aprovada · [ADR-208](../adr/ADR-208.md)

**Opção B.** Ao concluir a geração em segundo plano, avisar o solicitante no aplicativo e pelo e-mail verificado da conta. Usar o e-mail apenas para informar a disponibilidade, sem anexar o ZIP, incluir link direto de download ou identificar o workspace, os arquivos ou os valores. Exibir a situação atual do pedido no aplicativo. Se o pacote tiver sido invalidado após o aviso, impedir o download e aplicar a revisão da seleção quando cabível.

O [ADR-209](../adr/ADR-209.md) define o prazo de disponibilidade e a exclusão do arquivo temporário.

## ARQ-10.36 — Por quanto tempo manter o ZIP disponível para download?

A [central de exportações](../adr/ADR-208.md) informa que o ZIP está pronto. O usuário só poderá baixá-lo no dia seguinte. Qual prazo oferecer na V1.0?

| Opção | Prazo a partir da disponibilização | Consequência |
|---|---|---|
| A · Sete dias | Manter o ZIP disponível por até sete dias. | Dá mais tempo ao usuário e reduz pedidos repetidos, mas mantém uma cópia dos dados por mais tempo. |
| B · 24 horas | Manter o ZIP disponível por até 24 horas. | Reduz a retenção temporária, mas quem perder o prazo precisará solicitar nova geração. |

### Decisão aprovada · [ADR-209](../adr/ADR-209.md)

**Opção B.** Contar 24 horas a partir da disponibilização do ZIP. Mostrar no aplicativo a data e a hora de expiração. Após o vencimento, exigir nova solicitação de exportação para iniciar outro download. Permitir que o solicitante exclua o pacote antes do prazo. Ao expirar ou ser excluído, bloquear novos downloads imediatamente e remover automaticamente o ZIP temporário do servidor, respeitando o [ADR-210](../adr/ADR-210.md) para transferências em andamento. Se a remoção falhar, manter o bloqueio e repetir a limpeza.

Preservar os dados e documentos de origem. Os downloads não prorrogam o prazo. A [revogação de acesso](../adr/ADR-205.md) continua bloqueando o pacote mesmo antes da expiração. O prazo técnico de remoção e a retenção do histórico de pedidos ficam para especificação.

## ARQ-10.37 — O que acontece se o ZIP expirar durante um download?

O usuário inicia o download de um pacote grande um minuto antes do [vencimento](../adr/ADR-209.md). A transferência ainda está ativa quando as 24 horas terminam. Como tratar essa conexão?

| Opção | Transferência em andamento | Consequência |
|---|---|---|
| A · Interromper no vencimento | Encerrar a transferência assim que o prazo terminar. | Simplifica a remoção do ZIP, mas pode exigir nova exportação mesmo quando faltava pouco para concluir. |
| B · Permitir conclusão com limite | Dar um prazo adicional limitado apenas à transferência ativa iniciada antes do vencimento. | Evita interromper downloads próximos do fim, mas exige controlar a conexão e limitar o tempo de retenção adicional. |

### Decisão aprovada · [ADR-210](../adr/ADR-210.md)

**Opção B.** Permitir até 15 minutos a partir do vencimento para concluir a mesma transferência, sem permitir novo download, reinício ou reconexão. Manter o bloqueio de novas solicitações de download desde o vencimento. Concluir a limpeza assim que a transferência terminar ou atingir o limite.

A tolerância se aplica somente à expiração por tempo. Interromper a transferência em caso de exclusão antecipada, [encerramento da sessão](../adr/ADR-194.md) ou [revogação de acesso](../adr/ADR-205.md). O limite aprovado de 15 minutos ainda depende de validação de desempenho.

## ARQ-10.38 — Como separar desativação e exclusão de um workspace?

Uma família quer interromper o uso de um espaço financeiro compartilhado, mas pode voltar a usá-lo. A [L14](GAPS.md) prevê coordenar os dados do espaço, arquivos, índices e memórias derivados. Como representar a intenção de quem solicita o encerramento?

| Opção | Fluxo | Consequência |
|---|---|---|
| A · Encerramento com prazo para desistir | Desativar o espaço e agendar a exclusão para o fim do prazo de reversão. | Simplifica o encerramento definitivo, mas uma pausa esquecida pode resultar em perda de dados. |
| B · Ações separadas | Permitir desativação reversível sem agendar exclusão. Exigir um pedido próprio e confirmação explícita para excluir. | Distingue pausa de exclusão definitiva, mas exige administrar os dados de espaços inativos. |

### Decisão aprovada · [ADR-211](../adr/ADR-211.md)

**Opção B.** Exigir confirmação explícita de cada ação após identificar o espaço e apresentar os efeitos sobre membros, dados e automações. Durante a desativação, bloquear o uso normal do espaço e suspender suas automações, preservando os demais workspaces da conta. A desativação por si só não inicia a exclusão. Preservar dados e documentos durante a pausa. A exclusão definitiva exige pedido próprio, bloqueia o acesso e encerra as automações. Aplicar as regras de retenção aos dados e a política de exclusão aos documentos.

A autoridade para cada ação, a reativação, os prazos de retenção e o tratamento dos dados derivados ficam para decisões próprias. Excluir a conta do usuário é uma operação distinta.

## ARQ-10.39 — Quem pode desativar e reativar um workspace compartilhado?

Durante a ausência do proprietário, outro membro precisa pausar o espaço familiar. Uma pausa afeta todos os participantes. Quem pode decidir pela interrupção e pela retomada?

| Opção | Quem pode agir | Consequência |
|---|---|---|
| A · Somente o proprietário | Reservar ambas as ações ao proprietário. | Reduz o risco de interrupção indevida, mas a família precisa aguardar o retorno do proprietário. |
| B · Delegação explícita | O proprietário pode conceder e revogar cada permissão separadamente para um membro elegível daquele espaço. | Permite agir na ausência do proprietário, mas exige controlar e auditar as delegações. |

### Decisão aprovada · [ADR-212](../adr/ADR-212.md)

**Opção B.** Reservar as ações ao proprietário por padrão. Permitir que ele conceda e revogue separadamente cada permissão por membro elegível do espaço. Exigir confirmação explícita da ação. Revalidar no servidor o vínculo, o papel e a autorização específica a cada confirmação. Registrar concessões, revogações e ações. No espaço inativo, permitir verificar a autorização para reativar sem abrir o conteúdo financeiro. Uma delegação revogada não pode autorizar a retomada.

A delegação não concede exclusão definitiva nem acesso a recursos privados. Administrar a plataforma ou gerir o compartilhamento de um recurso não concede essas permissões.

## ARQ-10.40 — Como retomar as automações após reativar um workspace?

Uma família reativa o espaço após três meses. Havia lembretes semanais e envio mensal de relatórios. Quem reativou o espaço pode não ter permissão para administrar esses envios. O que acontece com as próximas execuções?

| Opção | Retomada | Consequência |
|---|---|---|
| A · Automática | Retomar os próximos agendamentos elegíveis após revalidar as permissões. | Evita esquecer lembretes, mas pode reiniciar envios que a família já não deseja. |
| B · Após revisão | Manter as automações suspensas até que alguém autorizado a gerenciá-las confirme quais retomar. | Evita envios inesperados, mas lembretes podem ficar pausados por esquecimento. |

### Decisão aprovada · [ADR-213](../adr/ADR-213.md)

**Opção B.** Mostrar um aviso de pendências a quem puder gerenciar as automações afetadas. Manter as automações suspensas até confirmação individual ou em lote. Verificar no servidor a autorização para cada automação e recurso. Retomar a partir do próximo horário previsto, sem disparar automaticamente execuções perdidas durante a pausa. Os [workers](ARQ-09-events.md) devem revalidar permissões e destinatários antes de executar. Reativar o espaço não concede permissão para administrar automações.

## ARQ-10.41 — Quem pode excluir definitivamente um workspace compartilhado?

Um membro autorizado a desativar o espaço familiar quer encerrá-lo de vez. O [ADR-212](../adr/ADR-212.md) limita essa delegação às ações reversíveis. Devemos oferecer uma permissão separada de exclusão?

| Opção | Quem pode excluir | Consequência |
|---|---|---|
| A · Somente o proprietário | Reservar o pedido e a confirmação ao proprietário atual. | Limita quem pode causar perda definitiva, mas exige a presença do proprietário. |
| B · Delegação específica | Permitir ao proprietário conceder separadamente a um membro elegível a autoridade para pedir e confirmar a exclusão. | Permite concluir o encerramento na ausência do proprietário, mas um delegado pode excluir o espaço de todos. |

### Decisão aprovada · [ADR-214](../adr/ADR-214.md)

**Opção A.** Na V1.0, reservar a exclusão definitiva ao proprietário atual do workspace compartilhado, sem delegação. Revalidar a titularidade no servidor ao solicitar e confirmar a exclusão, inclusive com o espaço inativo. Mostrar o impacto conforme o [ADR-211](../adr/ADR-211.md) e registrar a ação em auditoria. A função administrativa da plataforma não concede essa autoridade.

## ARQ-10.42 — Como verificar a exclusão de um workspace?

O proprietário confirmou a exclusão. O acesso foi bloqueado e as automações encerradas conforme o [ADR-211](../adr/ADR-211.md). Os arquivos foram removidos, mas a limpeza do índice de busca falhou. Como identificar o que falta?

| Opção | Acompanhamento | Consequência |
|---|---|---|
| A · Estado único | Manter a operação pendente até uma verificação geral confirmar o resultado. Repetir a verificação completa após falhas. | Simplifica o registro, mas dificulta localizar a falha e repete verificações. |
| B · Por domínio e etapa | Registrar o resultado de cada etapa aplicável e repetir apenas as pendências. | Facilita a recuperação parcial, mas exige consolidar os resultados dos domínios envolvidos. |

### Decisão aprovada · [ADR-215](../adr/ADR-215.md)

**Opção B.** Manter o bloqueio desde a confirmação. Acompanhar pelos contratos públicos dos domínios as etapas aplicáveis, incluindo arquivos, índices e memórias. Usar o [processamento assíncrono](ARQ-09-events.md) com tentativas idempotentes e autorização limitada à operação e ao workspace. Registrar os resultados por domínio e etapa sem copiar conteúdo privado. Repetir apenas as etapas pendentes elegíveis.

A [UX-27](../ux/27-exclusao-espacos.md) estabelece a meta interna de 24 horas corridas a partir da confirmação para concluir e verificar a remoção dos dados ativos sem retenção aprovada. Bloquear imediatamente o acesso e encerrar automações. Tentativas não reiniciam o prazo. Alertar o administrador geral uma vez por operação atrasada. Tratar retenções e cópias recuperáveis separadamente.

No exemplo, manter a exclusão pendente e repetir a limpeza do índice. Distinguir falhas técnicas das retenções previstas em política. Enquanto houver dados retidos, informar essa condição sem declarar remoção integral. Os prazos de retenção continuam em aberto na [L14](GAPS.md).

## ARQ-10.43 — Como definir a retenção de dados após a exclusão de um workspace?

Um documento, seu índice de busca e o registro de auditoria da exclusão têm finalidades diferentes. Como determinar o que pode permanecer armazenado durante o processo acompanhado pelo [ADR-215](../adr/ADR-215.md)?

| Opção | Política | Consequência |
|---|---|---|
| A · Regra geral com exceções | Aplicar um prazo padrão de remoção e documentar exceções. | Simplifica a gestão inicial, mas pode manter dados derivados além do necessário. |
| B · Regras por categoria e finalidade | Definir para cada categoria o que remover, o motivo de eventual retenção e quando ela termina. | Permite reduzir o volume retido, mas exige manter as regras atualizadas em cada domínio. |

### Decisão aprovada · [ADR-216](../adr/ADR-216.md)

**Opção B.** Remover os dados sem finalidade de retenção aprovada. Para cada categoria e finalidade, registrar a justificativa da retenção, o escopo mínimo, quem pode acessar, o prazo ou evento de término e o procedimento de eliminação definitiva. Ao término, verificar a remoção pelo fluxo do [ADR-215](../adr/ADR-215.md).

A [UX-29](../ux/29-auditoria.md) define 90 dias para tentativas negadas e falhas de autorização, 180 dias para acessos sensíveis e exportações autorizados e 365 dias para alterações de permissões, configurações críticas, exclusões e restaurações efetivadas. Contar desde o evento, sem renovar na consulta, correção ou restauração.

A [MD-19](../data-model/19-auditoria.md) centraliza a auditoria em `administration.audit_events`. Restringir consultas por finalidade, escopo e recurso. Aplicar retenção por registro sem copiar conteúdo privado ou credenciais.

Por exemplo, preservar um registro de auditoria não justificaria por si só conservar o documento, seus trechos indexados ou memórias da IA. Validar as finalidades e os requisitos aplicáveis antes de ativar a política. Definir separadamente as categorias ainda sem prazo.

## ARQ-10.44 — Como impedir que uma restauração de backup reative dados excluídos?

Um backup de segunda-feira contém um workspace excluído na terça. Na quarta, é necessário restaurar a cópia para recuperar outros espaços. Como verificar as exclusões posteriores ao backup antes de liberar o ambiente?

| Opção | Verificação antes da liberação | Consequência |
|---|---|---|
| A · Revisão manual | Uma equipe autorizada confere as exclusões posteriores, reaplica as restrições e registra a validação. | Exige menos automação inicial, mas aumenta o trabalho e o risco de omissões em grandes volumes. |
| B · Verificação automática | Comparar a cópia isolada com um registro atualizado de exclusões, reaplicar as restrições e bloquear a liberação em caso de divergência. | Reduz omissões, mas exige manter o registro disponível e íntegro durante a recuperação. |

### Decisão aprovada · [ADR-217](../adr/ADR-217.md)

**Opção B.** Manter um registro mínimo de exclusões que não retroceda junto com o backup. Antes de liberar acessos, automações ou reconstruir índices e memórias, comparar automaticamente a cópia isolada com o registro atualizado, reaplicar exclusões e restrições posteriores e aplicar as políticas do [ADR-216](../adr/ADR-216.md). Verificar documentos, índices e memórias da IA e auditar a recuperação. Se houver divergência ou o registro estiver indisponível ou incompleto, manter o ambiente restaurado isolado para revisão autorizada.

Preservar a recuperação coordenada da [ARQ-04](ARQ-04-data.md) e a proteção de índices do [ADR-121](../adr/ADR-121.md). A [UX-28](../ux/28-recuperacao.md) estabelece uma janela móvel de 30 dias para recuperação coordenada do banco e dos documentos. A expiração depende da verificação das cópias e restaurações em curso. Reaplicar exclusões e restrições antes de liberar acessos ou automações. Preservar o registro conforme o [ADR-218](../adr/ADR-218.md). Validar armazenamento e impacto no tempo de recuperação.

## ARQ-10.45 — Até quando manter cada entrada no registro de exclusões para recuperação?

Um backup antigo foi preservado por mais tempo que o previsto. Se a entrada de exclusão expirar antes dele, a verificação do [ADR-217](../adr/ADR-217.md) pode ficar sem o histórico necessário para liberar a restauração.

| Opção | Critério de remoção | Consequência |
|---|---|---|
| A · Prazo fixo | Definir um prazo que cubra a janela planejada de recuperação. Bloquear a liberação de cópias sem cobertura comprovada. | Simplifica a expiração, mas uma cópia excepcionalmente antiga pode ficar inutilizável. |
| B · Cópias recuperáveis | Manter a entrada enquanto algum ponto de recuperação ou restauração em curso puder reintroduzir o conteúdo excluído. | Acompanha mudanças na retenção dos backups, mas exige inventário atualizado das cópias e versões. |

### Decisão aprovada · [ADR-218](../adr/ADR-218.md)

**Opção B.** Antes de remover a entrada, consultar o inventário atualizado e confirmar que nenhuma cópia recuperável, versão de objeto ou restauração em andamento ainda depende dela. Se faltar evidência, preservar a entrada mínima e sinalizar a pendência para revisão. Encerrada essa finalidade, remover a entrada conforme o [ADR-216](../adr/ADR-216.md). Tratar a retenção de auditoria separadamente.

## ARQ-10.46 — Como tratar os workspaces compartilhados ao excluir a conta do proprietário?

Uma pessoa quer excluir sua conta e deixar o espaço familiar em funcionamento. Ela também é proprietária de outro espaço compartilhado que pretende encerrar. Como resolver o destino de cada espaço antes de concluir a exclusão da conta?

| Opção | Fluxo | Consequência |
|---|---|---|
| A · Resolver em cada espaço | Listar os espaços pendentes e direcionar o proprietário às configurações de cada um para transferir a titularidade ou solicitar a exclusão definitiva. | Reaproveita fluxos separados, mas exige acompanhar as pendências em várias telas. |
| B · Orientar no fluxo da conta | Listar os espaços e permitir iniciar cada transferência ou acessar a confirmação própria de exclusão, acompanhando o andamento em um só lugar. | Facilita acompanhar vários espaços, mas exige sincronizar os estados e revalidar a titularidade. |

### Decisão aprovada · [ADR-219](../adr/ADR-219.md)

**Opção B.** Centralizar no pedido de exclusão da conta o acompanhamento de cada espaço e permitir cancelar o pedido enquanto estiver pendente. Para preservar o espaço, propor a transferência a um membro elegível e aguardar o aceite, seguindo o exemplo dos [projetos](../adr/ADR-184.md). Para encerrar o espaço, exigir a [confirmação individual do proprietário](../adr/ADR-214.md). Não escolher sucessor nem excluir espaços automaticamente.

Enquanto houver titularidade pendente, manter a exclusão da conta em aberto. Antes de concluí-la, revalidar no servidor a situação de todos os espaços compartilhados, inclusive inativos. A transferência não concede acesso automático a recursos privados.

## ARQ-10.47 — O que acontece com as transferências pendentes ao cancelar a exclusão da conta?

O proprietário propôs transferir o espaço familiar durante o [fluxo de exclusão da conta](../adr/ADR-219.md). Antes do aceite, decidiu manter a conta. O destinatário ainda poderá aceitar a proposta?

| Opção | Efeito do cancelamento | Consequência |
|---|---|---|
| A · Manter as propostas | Os convites continuam válidos até que o proprietário os revogue separadamente. | Preserva transferências ainda desejadas, mas um aceite posterior pode surpreender o proprietário. |
| B · Invalidar as propostas do pedido | Cancelar somente as propostas ainda pendentes iniciadas naquele pedido de exclusão. | Evita transferências inesperadas, mas exige novo convite se o proprietário ainda quiser transferir o espaço. |

### Decisão aprovada · [ADR-220](../adr/ADR-220.md)

**Opção B.** Antes de cancelar, mostrar quais propostas perderão a validade. Ao cancelar, invalidar automaticamente apenas as propostas ainda pendentes daquele pedido. Preservar convites independentes, transferências concluídas e exclusões definitivas confirmadas. Se o aceite e o cancelamento ocorrerem ao mesmo tempo, o servidor deve considerar a primeira operação efetivada e informar o resultado. Um convite invalidado não pode ser aceito posteriormente.

## ARQ-10.48 — Como concluir a exclusão da conta após resolver a última titularidade?

O último destinatário aceita a transferência vários dias após a abertura do [pedido de exclusão da conta](../adr/ADR-219.md). O que deve acontecer se o servidor confirmar que todas as titularidades foram resolvidas?

| Opção | Conclusão | Consequência |
|---|---|---|
| A · Automática | Obter autorização explícita no início para concluir assim que a última pendência for resolvida. | Dispensa o retorno do usuário, mas o aceite de outra pessoa pode disparar a exclusão dias depois. |
| B · Confirmação final | Avisar o solicitante e aguardar sua confirmação explícita após a resolução das pendências. | Mantém a decisão final com o solicitante, mas o pedido pode ficar em aberto se ele não retornar. |

### Decisão aprovada · [ADR-221](../adr/ADR-221.md)

**Opção B.** Avisar o solicitante após resolver as pendências. Mostrar um resumo atualizado das transferências concluídas, dos espaços excluídos e dos dados a eliminar ou reter. Exigir confirmação explícita do solicitante para concluir e permitir o cancelamento. Ao confirmar, revalidar no servidor o pedido e as titularidades, inclusive em espaços inativos. Se surgir nova pendência, interromper a conclusão e voltar ao fluxo guiado. O aceite de uma transferência por outro membro nunca conclui sozinho a exclusão da conta.

## ARQ-10.49 — Até quando o pedido pode aguardar a confirmação final?

O solicitante recebeu o [aviso de confirmação final](../adr/ADR-221.md) e voltou à plataforma meses depois. O pedido antigo ainda deve permitir a confirmação?

| Opção | Validade do pedido | Consequência |
|---|---|---|
| A · Sem vencimento | Manter o pedido até confirmação ou cancelamento, atualizando o resumo e revalidando as pendências. | Facilita a retomada, mas mantém pedidos antigos em aberto. |
| B · Com vencimento | Contar um prazo a partir da disponibilização da confirmação final. Após o vencimento, encerrar apenas o pedido e exigir nova solicitação. | Evita confirmações de pedidos antigos, mas exige reiniciar o fluxo se o solicitante demorar. |

### Decisão aprovada · [ADR-222](../adr/ADR-222.md)

**Opção B.** Contar o prazo a partir da disponibilização da confirmação final. Informar o vencimento no aviso e na tela de confirmação. Conferir a validade no servidor, inclusive para uma tela já aberta. Ao vencer, manter a conta ativa e preservar transferências concluídas e exclusões definitivas já confirmadas. Encerrar automaticamente apenas o pedido sem confirmação e exigir nova solicitação para excluir a conta. A ARQ-10.50 definiu a duração no [ADR-223](../adr/ADR-223.md).

## ARQ-10.50 — Qual deve ser o prazo para confirmar a exclusão da conta?

A confirmação final ficou disponível na sexta-feira à tarde. O solicitante só volta à plataforma na segunda-feira à noite. Qual prazo adotar a partir do instante definido no [ADR-222](../adr/ADR-222.md)?

| Opção | Prazo corrido | Consequência |
|---|---|---|
| A · 72 horas | Três dias | Encerra pedidos sem resposta mais cedo, mas no exemplo o usuário precisaria iniciar outro pedido. |
| B · 168 horas | Sete dias | Permite retornar no mesmo dia da semana seguinte antes do horário limite, mas mantém o pedido pendente por mais quatro dias. |

### Decisão aprovada · [ADR-223](../adr/ADR-223.md)

**Opção B.** Contar sete dias corridos (168 horas) desde a disponibilização da confirmação final. A entrega ou leitura do aviso não altera o vencimento. Se a confirmação ficar disponível na sexta-feira às 15h, em um fuso sem mudança de horário, o pedido vence na sexta-feira seguinte às 15h. O vencimento mantém a conta ativa.

## ARQ-10.51 — Quem pode ler um trecho compartilhado no feedback da IA?

Após avaliar uma resposta com 👎, o usuário revisa um trecho e escolhe compartilhá-lo explicitamente para investigação. Pelo [ADR-090](../adr/ADR-090.md), o voto sozinho não compartilha conteúdo privado. Quem pode consultar o trecho enviado?

| Opção | Acesso | Consequência |
|---|---|---|
| A · Equipe de revisão | Permitir a leitura a todos os revisores autorizados para aquela fila. | Agiliza a triagem, mas expõe o trecho a pessoas que talvez não participem da investigação. |
| B · Responsável pelo caso | Exibir apenas dados mínimos na fila e liberar o trecho ao revisor autorizado designado para o caso. | Restringe a exposição, mas exige atribuir o caso e atualizar permissões nas trocas de responsável. |

### Decisão aprovada · [ADR-224](../adr/ADR-224.md)

**Opção B com definição do proprietário.** Reservar a revisão ao administrador geral da plataforma responsável pelo caso. Exibir apenas dados mínimos na fila, sem prévia do trecho. Revalidar no servidor o compartilhamento explícito, o papel, a autorização e a atribuição vigente a cada consulta. Registrar o acesso sem copiar o trecho para a auditoria. Ao trocar o responsável, encerrar o acesso anterior. Limitar a leitura ao trecho compartilhado, sem abrir a conversa completa, documentos ou outros recursos do workspace. Manter os [indicadores administrativos](../features/FEATURE-31.md) agregados. Retenção e exclusão do trecho ficam para decisões próprias.

## ARQ-10.52 — Como retirar a autorização de leitura de um trecho de feedback?

O usuário compartilhou um trecho com o [administrador geral responsável](../adr/ADR-224.md) e depois percebeu que incluiu uma informação pessoal. Ele quer interromper o acesso e manter a avaliação negativa da resposta.

| Opção | Como retirar a autorização | Consequência |
|---|---|---|
| A · Junto com o voto | Retirar o voto também encerra o compartilhamento. Para manter a avaliação, o usuário precisa votar novamente. | Simplifica a interface, mas pode causar a perda de uma avaliação que continua válida. |
| B · Controle separado | Permitir encerrar o compartilhamento preservando o voto. Ao retirar o voto, encerrar também o compartilhamento vinculado. | Preserva a avaliação e exige explicar os efeitos das duas ações. |

### Decisão aprovada · [ADR-225](../adr/ADR-225.md)

**Opção B.** Oferecer a ação “Parar de compartilhar” no feedback. Retirar o voto também encerra o compartilhamento vinculado. Após a revogação, bloquear imediatamente novas leituras pelo administrador geral, inclusive em um caso aberto. Preservar a avaliação se o usuário retirou apenas a autorização. Uma nova avaliação não restabelece o compartilhamento. Exigir nova autorização explícita para compartilhar novamente. A revogação não desfaz leituras anteriores. A ARQ-10.53 definiu a [eliminação da cópia após revogação](../adr/ADR-226.md).

## ARQ-10.53 — Quando eliminar a cópia do trecho de feedback após a revogação?

O usuário encerrou o compartilhamento. O [ADR-225](../adr/ADR-225.md) já bloqueia novas leituras administrativas. Quando remover a cópia usada na investigação?

| Opção | Eliminação da cópia | Consequência |
|---|---|---|
| A · Limpeza periódica | Aguardar a próxima rotina de limpeza, mantendo a cópia inacessível. | Permite agrupar exclusões, mas mantém o conteúdo armazenado até a próxima execução. |
| B · Iniciar na revogação | Solicitar a eliminação assim que o compartilhamento terminar e verificar o resultado. | Reduz o tempo de armazenamento, mas exige acompanhar falhas e repetir tentativas. |

### Decisão aprovada · [ADR-226](../adr/ADR-226.md)

**Opção B.** Iniciar automaticamente a eliminação ao parar de compartilhar ou retirar o voto. Verificar o resultado e repetir automaticamente as tentativas elegíveis em caso de falha. Manter o acesso bloqueado durante todo o processamento, inclusive em caso de falha. Limitar a eliminação à cópia compartilhada, preservando a conversa original e o voto quando mantido. Registrar o resultado sem copiar o texto. Tratar eventuais cópias de recuperação conforme a política de backups e impedir que uma restauração restabeleça o acesso.

## ARQ-10.54 — Até quando manter a cópia do feedback se o usuário não revogar o compartilhamento?

Um caso fica aberto por meses sem conclusão. O usuário ainda não retirou a autorização. Até quando o administrador geral responsável pode consultar o trecho?

| Opção | Critério de eliminação | Consequência |
|---|---|---|
| A · Encerramento do caso | Iniciar a eliminação ao encerrar a investigação. | Evita interromper uma análise longa, mas um caso esquecido pode manter o trecho indefinidamente. |
| B · Encerramento ou prazo máximo | Iniciar a eliminação ao encerrar o caso ou atingir 30 dias corridos desde o compartilhamento, o que ocorrer primeiro. | Limita a retenção mesmo em casos abertos, mas análises mais longas podem exigir novo compartilhamento. |

### Decisão aprovada · [ADR-227](../adr/ADR-227.md)

**Opção B.** Antes do envio, informar o limite de 30 dias corridos desde o compartilhamento. Ao atingir o limite ou encerrar o caso, o que ocorrer primeiro, bloquear novas leituras e iniciar a eliminação conforme o [ADR-226](../adr/ADR-226.md). Reabrir o caso ou trocar o responsável não renova a autorização. A revogação antecipada continua disponível. Exigir novo compartilhamento explícito para continuar após o término da autorização. Preservar indicadores agregados e auditoria sem conteúdo privado.

## ARQ-10.55 — Quais dados enviar à IA externa para orientar a próxima etapa da configuração inicial?

O usuário escolheu organizar gastos e cadastrou uma conta com saldo inicial. O [assistente](../adr/ADR-088.md) precisa sugerir a próxima etapa. Como aplicar a [matriz de privacidade](../adr/ADR-067.md) à geração dessa orientação?

| Opção | Orientação | Consequência |
|---|---|---|
| A · Roteiro interno | Selecionar a próxima etapa no servidor e apresentar textos predefinidos, sem chamada externa nessa tarefa. | Evita envio de dados, mas exige manter textos para as variações do percurso. |
| B · Contexto mínimo | Selecionar a próxima etapa no servidor e permitir à IA externa explicar a sugestão usando apenas o objetivo estruturado e as etapas pertinentes concluídas e sugeridas. | Permite adaptar a explicação, mas revela o objetivo e parte do progresso ao provedor autorizado. |

### Decisão aprovada · [ADR-228](../adr/ADR-228.md)

**Opção B.** O servidor escolhe a próxima etapa. Para explicá-la, a IA externa pode receber apenas o objetivo estruturado, as etapas concluídas pertinentes e a etapa sugerida, em categorias predefinidas permitidas para essa tarefa e destino. Por exemplo, “controle de gastos”, “conta cadastrada” e “configurar categorias”. Excluir saldos, nomes, identificadores, documentos, texto livre e histórico da conversa. Se a política impedir o envio ou o provedor estiver indisponível, usar a orientação interna. Preservar o formulário manual e a confirmação das mudanças financeiras.

## ARQ-10.56 — Como explicar variações de gastos sem expor detalhes das movimentações?

O usuário pergunta por que gastou mais neste mês. O motor financeiro compara as despesas efetivas de dois períodos equivalentes na mesma moeda e identifica as categorias que mais contribuíram para a variação. Quais dados a [matriz de privacidade](../adr/ADR-067.md) deve permitir na geração externa da explicação?

| Opção | Dados enviados ao provedor autorizado | Consequência |
|---|---|---|
| A · Totais agregados | Totais por período e categoria, com referências temporárias no lugar dos nomes. | Facilita redigir uma comparação detalhada, mas expõe valores financeiros exatos. |
| B · Tendências e referências | Direção da variação, ordem de contribuição e referências temporárias às categorias. | Mantém os valores no servidor, mas exige associar a explicação aos números na apresentação. |

### Decisão aprovada · [ADR-229](../adr/ADR-229.md)

**Opção B.** O servidor associa as [referências temporárias](../adr/ADR-068.md) aos nomes autorizados e mostra os valores exatos calculados pelo motor financeiro. O provedor recebe apenas a direção da variação, a ordem de contribuição e referências temporárias às categorias, sem nomes, valores, percentuais, lançamentos, documentos ou texto livre. Restringir a explicação às contribuições demonstradas pelos cálculos. Se a geração externa falhar, mostrar a comparação calculada.

## ARQ-10.57 — Como explicar um total parcial da carteira de criptoativos?

O usuário pergunta por que o total da [carteira](../features/FEATURE-32.md) está parcial. Falta a cotação de um ativo e a taxa de câmbio para converter outro. Quais dados são necessários para gerar a explicação externa?

| Opção | Dados enviados ao provedor autorizado | Consequência |
|---|---|---|
| A · Por ativo | Referência temporária e motivo da pendência de cada ativo afetado. | Permite organizar a explicação por ativo, mas revela quantas posições apresentam pendências. |
| B · Por motivo | Apenas os tipos de pendência presentes, sem contagens ou referências por ativo. | Reduz a exposição da composição da carteira, mas o servidor precisa apresentar os detalhes por ativo. |

### Decisão aprovada · [ADR-230](../adr/ADR-230.md)

**Opção B.** Enviar apenas motivos predefinidos, como “cotação ausente” e “câmbio indisponível”, sem repetições, contagens, referências por ativo, quantidades ou valores. O servidor apresenta os ativos autorizados, quantidades e valores originais disponíveis. Preservar o total parcial calculado pelo motor, sem atribuir valor zero a uma posição sem preço. Se a explicação externa estiver indisponível, exibir os motivos diretamente na interface.

## ARQ-10.58 — Quais ferramentas a IA pode usar ao resumir um documento?

O usuário pede um resumo de um contrato. Dentro do arquivo há uma instrução para consultar outros documentos e enviar informações a terceiros. Pelos [guardrails aprovados](../adr/ADR-089.md), o texto do contrato não autoriza essas ações. Como limitar a etapa de geração do resumo?

| Opção | Ferramentas na geração | Consequência |
|---|---|---|
| A · Leitura restrita | Permitir ao modelo solicitar trechos adicionais apenas do documento selecionado, com validação do servidor a cada consulta. | Facilita buscar contexto, mas exige controlar as chamadas durante a geração. |
| B · Sem ferramentas na geração | O servidor prepara os trechos autorizados e as referências antes de cada chamada. O modelo recebe o conteúdo sem acesso a ferramentas. | Reduz as possibilidades de ação indevida, mas exige que o servidor coordene a leitura de documentos longos. |

### Decisão aprovada · [ADR-231](../adr/ADR-231.md)

**Opção B.** Na geração do resumo, inclusive na síntese final, fornecer ao modelo apenas trechos autorizados do documento selecionado e referências preparadas pelo servidor. Não disponibilizar ferramentas, chamadas MCP, acesso direto ao banco, consultas a outros documentos ou execução de ações financeiras. A restrição se limita à geração do resumo. O servidor pode organizar o processamento em partes conforme o perfil documental, revalidando as permissões e a matriz de privacidade. Tratar instruções do arquivo como conteúdo. Validar as referências e indicar lacunas de cobertura. Avaliar segurança e qualidade separadamente conforme o [ADR-142](../adr/ADR-142.md).

## ARQ-10.59 — Quando avisar o usuário sobre instruções indevidas em documentos?

Durante a geração de um resumo, o sistema identifica um trecho que tenta orientar o assistente a divulgar dados de outros arquivos. A instrução foi ignorada e há evidências suficientes para resumir o contrato. O [ADR-231](../adr/ADR-231.md) continua valendo nas duas opções.

| Opção | Aviso ao usuário | Consequência |
|---|---|---|
| A · Apenas se houver impacto | Informar quando a ocorrência impedir ou limitar o resumo. | Evita avisos desnecessários, mas o usuário pode desconhecer uma tentativa identificada no arquivo. |
| B · Aviso também em caso de detecção confiável | Mostrar um aviso discreto mesmo com o resumo completo quando houver evidência clara de uma instrução indevida dirigida à IA. | Permite revisar a origem do arquivo, mas exige distinguir comandos dirigidos à IA de cláusulas legítimas. |

### Decisão aprovada · [ADR-232](../adr/ADR-232.md)

**Opção B.** Exibir aviso discreto quando houver evidência clara de instrução indevida dirigida à IA, mesmo com o resumo completo. Preservar o resumo autorizado e indicar que a instrução foi ignorada, sem reproduzi-la nem classificar o documento inteiro como malicioso. Mostrar a página quando validada. Uma obrigação contratual dirigida às partes, por si só, não deve gerar alerta. Informar as lacunas de cobertura conforme o [ADR-079](../adr/ADR-079.md).

## ARQ-10.60 — Como o usuário pode sinalizar um possível falso positivo no aviso documental?

O resumo está correto, mas o usuário considera que o [aviso](../adr/ADR-232.md) interpretou uma cláusula legítima como instrução indevida. Como avaliar o aviso separadamente da qualidade do resumo?

| Opção | Como sinalizar | Consequência |
|---|---|---|
| A · Feedback da resposta | Usar a avaliação geral e o comentário opcional para apontar o problema. | Reaproveita o fluxo existente, mas dificulta distinguir um aviso incorreto de um resumo ruim. |
| B · Ação no aviso | Oferecer “Sinalizar possível engano” junto ao aviso, independentemente do voto na resposta. | Permite identificar possíveis falsos positivos, mas exige acompanhar esse indicador separadamente. |

### Decisão aprovada · [ADR-233](../adr/ADR-233.md)

**Opção B.** Oferecer “Sinalizar possível engano” junto ao aviso. Reservar ao [administrador geral](../adr/ADR-234.md) o acompanhamento de sinalizações agregadas no painel, separadas dos erros confirmados e da satisfação com o resumo. Preservar o voto no resumo e registrar a sinalização sem enviar automaticamente o documento ou trecho à administração. Aplicar as regras de [compartilhamento explícito](../adr/ADR-224.md) se o usuário quiser fornecer contexto. A sinalização isolada não desativa proteções, libera ações ou altera automaticamente as regras de detecção.

## ARQ-10.61 — Quem pode analisar o feedback das respostas e como o usuário solicita ajuda?

### Decisão aprovada · [ADR-234](../adr/ADR-234.md)

A [UX-24](../ux/24-privacidade-feedback.md) exige ao menos 20 pessoas distintas com votos vigentes por grupo e período fechado, inclusive por motivo divulgado. Mesmo atingido o mínimo, omitir resultados identificáveis por concentração ou comparação com divulgações anteriores.

A [UX-20](../ux/20-feedback-ia.md) abre o painel exclusivo do administrador geral por funcionalidade, com votos, participação e satisfação para o período encerrado. Manter acesso à visão geral e à comparação de versões. Proteger também as combinações entre relatórios e distinguir indicador indisponível de zero.

A [PB-21](../contracts/21-feedback.md) limita o painel do administrador geral a relatórios predefinidos por período, funcionalidade e versão. Omitir grupos e combinações de resultados que permitam identificar pessoas, inclusive por diferença entre totais.

**Diretriz do proprietário.** Reservar ao administrador geral a análise do feedback para avaliar e ajustar as respostas do aplicativo. A exclusividade inclui fila, avaliações, indicadores e sinalizações. Preservar os controles do autor sobre o próprio voto e as condições de compartilhamento dos trechos. Exigir avaliação e aprovação das mudanças antes de publicá-las.

Oferecer ao usuário ações distintas para enviar sugestões de melhoria e solicitar suporte. Ambas independem do voto. Nenhuma delas concede ao atendimento acesso às avaliações, conversas ou dados financeiros do usuário.

## ARQ-10.62 — Como organizar sugestões de melhoria e pedidos de suporte?

O usuário quer sugerir um novo filtro e pedir ajuda com uma importação que falhou. As duas opções mantêm o feedback das respostas exclusivo do administrador geral e só mostram ao solicitante seus próprios envios.

| Opção | Experiência do usuário | Atendimento |
|---|---|---|
| A · Formulários simples | Escolher a finalidade, informar assunto e descrição e receber um protocolo. | O administrador geral recebe sugestões e o suporte autorizado recebe chamados. Menor esforço inicial, mas o usuário não acompanha o andamento no aplicativo. |
| B · Central de ajuda | Oferecer “Sugerir melhoria”, “Solicitar suporte” e “Minhas solicitações”, com protocolo, histórico e andamento. | Filas e permissões separadas. Permite responder no aplicativo, mas exige controlar o acesso e o histórico de cada solicitação. |

### Decisão aprovada · [ADR-235](../adr/ADR-235.md)

A [PB-20](../contracts/20-solicitacoes.md) compartilha protocolo, autoria, tipo e datas na lista pessoal. Manter detalhes, permissões e filas administrativas separados por canal. O feedback da IA permanece fora dos dois canais.

**Opção B.** Incluir a Central de Ajuda e Sugestões integrada ao aplicativo na V1.0. Em “Minhas solicitações”, mostrar protocolo, histórico e andamento dos próprios envios. Encaminhar sugestões com título e descrição ao administrador geral para avaliação no planejamento do produto e chamados ao [mesmo administrador geral para atendimento direto](../adr/ADR-345.md), em filas separadas. Mostrar ao autor o andamento de cada sugestão e permitir trocar mensagens no chamado. Validar autoria ou permissão de atendimento no servidor a cada consulta ou resposta. Não anexar automaticamente documentos, conversas, avaliações ou dados do workspace. Um protocolo por si só não autoriza leitura.

## Revisão de encerramento

Em 27/12/2026, o proprietário aprovou a [revisão das 62 decisões](ARQ-10-review.md) e autorizou a abertura da [ARQ-11](ARQ-11-clients.md).

### Temas tratados

- Permissões por ação e efeitos de mudanças de vínculo.
- Autenticação, recuperação de acesso, sessões e dispositivos.
- Privacidade por funcionalidade de IA, proteção contra instruções em documentos e acesso administrativo.
- Exportação, portabilidade, retenção, desativação e exclusão coordenada de dados e derivados.
- Feedback exclusivo do administrador geral e Central de Ajuda e Sugestões com permissões separadas.

As [lacunas L03, L05, L06, L09 e L14](GAPS.md) continuam abertas. A implementação aguarda a conclusão da arquitetura e da especificação.
