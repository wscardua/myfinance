# ARQ-11 — Arquitetura dos clientes

**Aprovada conceitualmente · 150 de 150** · v1.164 · 31/12/2026 · [Índice](../INDEX.md)

## Ponto de partida aprovado

Em 27/12/2026, o proprietário aprovou o [encerramento da ARQ-10](ARQ-10-review.md) e autorizou a abertura da ARQ-11.

A [ARQ-01](ARQ-01-solution.md) prevê clientes leves conectados ao servidor, com cache temporário de apresentação e sem banco financeiro embarcado. A [ARQ-02](ARQ-02-backend.md) prevê monorepo. A [ARQ-03](ARQ-03-grpc.md) orienta a comunicação de cada cliente.

| Cliente | Escopo | Diretriz |
|---|---|---|
| Aplicativo desktop | V1.0 | Electron, React, TypeScript e Vite. Preferir gRPC no processo principal. Expor à interface somente operações específicas via preload e IPC com isolamento de contexto. |
| Portal administrativo | V1.0 | React Web e gRPC-Web por camada de compatibilidade ou proxy. Considerar as limitações de streaming do navegador. |
| Aplicativo móvel | Futuro | Flutter e Dart são candidatos prioritários. [Escolha adiada para o planejamento móvel](../adr/ADR-354.md). |

A [ARQ-11.02](../adr/ADR-237.md) confirmou Tailwind CSS e shadcn/ui. A [ARQ-11.121](../adr/ADR-356.md) confirmou TanStack Query para consultas. A [ARQ-11.122](../adr/ADR-357.md) confirmou Zustand para estado visual compartilhado. A [ARQ-11.123](../adr/ADR-358.md) confirmou Recharts para gráficos financeiros.

Aplicar as [REV-03 a REV-05](REVIEW.md). O servidor revalida permissões por workspace, recurso e ação. O motor financeiro preserva a precisão decimal e os valores liquidados. A interface distingue previsões e simulações de movimentações efetivas. Mudanças financeiras sugeridas pela IA exigem [prévia e confirmação](../adr/ADR-046.md). Preservar as funções determinísticas quando faltar IA externa.

## ARQ-11.01 — O que compartilhar entre o aplicativo desktop e o portal administrativo?

Na [Central de Ajuda e Sugestões](../adr/ADR-235.md), o usuário acompanha seus chamados no desktop e o suporte autorizado responde pelo portal. Ambos precisam exibir protocolo, andamento e histórico, mas têm ações e permissões diferentes.

| Opção | Organização | Consequência |
|---|---|---|
| A · Padrões visuais comuns | Compartilhar cores, tipografia e espaçamento. Cada aplicativo implementa seus componentes. | Maior autonomia para cada interface, mas correções de acessibilidade e comportamento podem precisar ser feitas duas vezes. |
| B · Padrões e componentes comuns | Manter no monorepo uma biblioteca interna de componentes React reutilizáveis, além dos padrões visuais. Cada aplicativo controla suas telas e integrações. | Reduz duplicação, mas exige verificar mudanças da biblioteca nos dois clientes e evitar dependências específicas de uma plataforma. |

### Decisão aprovada · [ADR-236](../adr/ADR-236.md)

**Opção B.** Compartilhar padrões visuais e uma biblioteca interna de componentes React no monorepo. Começar pelos componentes usados nos dois clientes, como botões, campos, diálogos e indicadores de andamento. Manter navegação, sessão, consultas, permissões, integrações IPC e gRPC-Web em cada aplicativo. A biblioteca recebe apenas os dados de apresentação necessários. O compartilhamento não exige serviço adicional.

No exemplo, o mesmo indicador exibe “Em atendimento” nos dois clientes. O desktop consulta apenas os chamados do autor. O portal usa a fila autorizada do administrador geral. O [painel de feedback](../adr/ADR-234.md) permanece exclusivo do administrador geral.

**Verificação proposta.** Conferir o indicador em ambos os clientes com teclado e leitor de tela. Verificar que o portal não depende de APIs do Electron e que o desktop não importa operações administrativas. Confirmar a recusa de acesso a chamados de terceiros pelo servidor.

## ARQ-11.02 — Qual base visual usar na biblioteca compartilhada?

Um diálogo de confirmação deve ter comportamento consistente no desktop e no portal, incluindo foco inicial, navegação por teclado e retorno do foco ao fechar. Como construir os componentes aprovados no [ADR-236](../adr/ADR-236.md)?

| Opção | Base visual | Consequência |
|---|---|---|
| A · React e CSS Modules | Implementar os componentes internamente e aplicar estilos locais com variáveis CSS compartilhadas. | Maior liberdade de implementação, mas exige construir e manter os comportamentos dos componentes interativos. |
| B · Tailwind CSS e shadcn/ui | Incorporar seletivamente componentes à biblioteca interna e adaptá-los aos padrões visuais do MyFinance. | Permite partir de uma base comum, mas exige revisar dependências, atualizações e adaptações locais. |

### Decisão aprovada · [ADR-237](../adr/ADR-237.md)

**Opção B.** Adotar Tailwind CSS e incorporar seletivamente componentes do shadcn/ui à biblioteca React interna. Centralizar cores, tipografia, espaçamentos, dimensões e estados visuais em variáveis compartilhadas. Manter uma única versão interna de cada componente nos dois aplicativos. Começar com botão, campo, diálogo e indicador de andamento. Verificar contraste, teclado, leitura assistiva e foco nos dois ambientes antes de ampliar a biblioteca.

A [UX-02](../ux/02-densidade.md) define espaçamento por tarefa no desktop e no portal. Usar linhas compactas para consultas e mais espaço entre grupos de campos e ações. Expandir as linhas conforme o texto, os controles e o zoom.

A escolha não define a identidade visual final, bibliotecas de gráficos, gerenciamento de estado ou a tecnologia do aplicativo móvel.

## ARQ-11.03 — Quais temas oferecer no desktop e no portal administrativo na V1.0?

Uma pessoa usa o desktop à noite e prefere uma interface escura. Outra quer manter o portal administrativo claro mesmo quando o sistema operacional muda de aparência. Como atender essas preferências?

| Opção | Experiência | Consequência |
|---|---|---|
| A · Tema claro | Oferecer apenas o tema claro na V1.0. | Reduz o esforço inicial de validação, mas limita a escolha do usuário. |
| B · Claro, escuro ou sistema | Seguir o sistema operacional por padrão e permitir escolher claro ou escuro em cada aplicativo. | Atende preferências distintas, mas exige validar os componentes nos dois temas e durante a troca. |

### Decisão aprovada · [ADR-238](../adr/ADR-238.md)

**Opção B.** Oferecer Claro, Escuro e Sistema em cada aplicativo na V1.0, com Sistema como padrão. Usar as variáveis compartilhadas do [ADR-237](../adr/ADR-237.md). No modo sistema, acompanhar as mudanças do sistema operacional. Preservar o tema escolhido manualmente até que o usuário altere a preferência. Conferir contraste, foco e leitura de tabelas e gráficos em ambos os temas. Distinguir valores positivos e negativos também por sinais ou rótulos.

A sincronização foi definida no [ADR-239](../adr/ADR-239.md). O [ADR-240](../adr/ADR-240.md) define as cores por finalidade. A [UX-25](../ux/25-paleta.md) define os tons de referência.

## ARQ-11.04 — Como manter a preferência de aparência entre dispositivos?

Uma pessoa escolheu Escuro no desktop do notebook e Claro no portal administrativo. Ao abrir o aplicativo desktop em outro computador, qual preferência deve encontrar?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Preferência local | Salvar a escolha por usuário e aplicativo em cada instalação ou navegador. | Permite escolhas diferentes em cada dispositivo, mas exige repetir a configuração em novos dispositivos. |
| B · Preferência sincronizada | Salvar a escolha por usuário e aplicativo no servidor e recuperá-la após autenticação. | Mantém a escolha em novos dispositivos, mas uma alteração manual também vale para os demais dispositivos daquele aplicativo. |

### Decisão aprovada · [ADR-239](../adr/ADR-239.md)

**Opção B.** Salvar a preferência no servidor por usuário e aplicativo e recuperá-la automaticamente após autenticação. Sincronizar apenas o modo escolhido no [ADR-238](../adr/ADR-238.md). Em Sistema, cada dispositivo segue sua própria aparência. Manter as escolhas do desktop e do portal separadas e preservar a preferência ao trocar de workspace. Sem preferência salva, usar Sistema. Ao trocar de conta, impedir que o novo usuário herde a escolha anterior.

## ARQ-11.05 — Como diferenciar as cores das ações e dos indicadores financeiros?

Uma tela apresenta um saldo positivo e o botão “Registrar despesa”. Como distinguir uma ação principal de um resultado financeiro nos [temas claro e escuro](../adr/ADR-238.md)?

| Opção | Uso das cores | Consequência |
|---|---|---|
| A · Verde como cor principal | Usar verde nos botões principais e nos valores positivos. | Simplifica a paleta, mas aproxima visualmente ações e resultados financeiros de significados diferentes. |
| B · Azul para ações e cores próprias para indicadores | Usar azul em ações principais e seleções, verde em valores positivos, vermelho em negativos e âmbar em avisos. | Diferencia as funções, mas exige ajustar contraste e intensidade nos dois temas. |

### Decisão aprovada · [ADR-240](../adr/ADR-240.md)

**Opção B.** Usar azul para a identidade principal, ações primárias, seleções e navegação ativa. Reservar verde para valores positivos e sucesso, vermelho para valores negativos, erros e ações destrutivas, e âmbar para avisos. Usar superfícies neutras e definir as cores por finalidade na [biblioteca compartilhada](../adr/ADR-237.md). Manter sinais e rótulos legíveis mesmo sem cor. Por exemplo, o botão “Registrar despesa” usa azul, enquanto o saldo positivo é apresentado com sinal de mais e verde. A [UX-25](../ux/25-paleta.md) aprovou em 31/12/2026 a paleta azul-marinho nos temas claro e escuro do desktop e do portal, incluindo as séries dos gráficos. Conferir a legibilidade dos componentes na implementação.

## ARQ-11.06 — Como apresentar o fluxo de caixa realizado e projetado no dashboard?

Uma pessoa quer saber como o saldo evoluiu até hoje e se haverá recursos para os próximos vencimentos. Como apresentar as duas informações no [dashboard](../features/FEATURE-01.md) sem confundir a projeção com o saldo efetivo?

| Opção | Apresentação | Consequência |
|---|---|---|
| A · Gráficos separados | Mostrar o histórico realizado e a projeção em gráficos distintos, com a mesma moeda e escala. | Separa os períodos visualmente, mas exige comparar dois gráficos. |
| B · Gráfico com duas séries | Usar linha contínua para o realizado e tracejada para a projeção, com marcador no instante de referência e rótulos explícitos. | Facilita acompanhar a trajetória do saldo, mas exige distinguir as séries mesmo sem cor. |

### Decisão aprovada · [ADR-241](../adr/ADR-241.md)

**Opção B.** Apresentar um gráfico com linha contínua para o realizado, tracejada para o projetado e marcador vertical no instante de referência. Identificar as séries na legenda. Mostrar data, valor, moeda e natureza do saldo na consulta de cada ponto e na tabela acessível. Usar a mesma moeda e escala. Manter os valores de cada série separados, sem somar previsões ao realizado. Preservar os cálculos dos domínios responsáveis conforme a [REV-03](REVIEW.md). Se a projeção estiver indisponível, exibir o histórico e informar a limitação.

## ARQ-11.07 — Como comparar os cenários de projeção no dashboard?

O [fluxo de caixa](../features/FEATURE-13.md) prevê cenários provável, otimista e pessimista. O usuário quer verificar se o saldo pode ficar negativo no cenário pessimista. Como consultar as alternativas sem sobrecarregar o [gráfico integrado](../adr/ADR-241.md)?

| Opção | Apresentação | Consequência |
|---|---|---|
| A · Um cenário por vez | Exibir o provável por padrão e permitir substituí-lo pelo otimista ou pessimista. | Mantém o gráfico simples, mas exige alternar cenários para comparar uma mesma data. |
| B · Comparação opcional | Exibir o provável por padrão e permitir acrescentar o otimista, o pessimista ou ambos. | Facilita comparar trajetórias, mas exige distinguir linhas próximas e valores coincidentes. |

### Decisão aprovada · [ADR-242](../adr/ADR-242.md)

**Opção B.** Exibir o cenário provável por padrão e permitir acrescentar o otimista, o pessimista ou ambos. Manter uma única linha contínua para o realizado. Quando o usuário ativar a comparação, diferenciar as projeções por padrões de traço e rótulos. Mostrar os saldos dos cenários selecionados para a mesma data na consulta do gráfico e em colunas separadas na tabela. Preservar a mesma moeda e escala, sem somar cenários ou alterar o histórico.

## ARQ-11.08 — Como destacar déficits projetados no dashboard?

Na [comparação de cenários](../adr/ADR-242.md), o saldo provável permanece positivo, mas o pessimista fica negativo por alguns dias. Como mostrar quando o risco começa e qual a dimensão do déficit?

| Opção | Apresentação | Consequência |
|---|---|---|
| A · Destaque no gráfico | Destacar os trechos abaixo de zero e identificar os saldos negativos na tabela. | Ocupa menos espaço, mas exige consultar vários pontos para localizar o menor saldo. |
| B · Destaque e resumo por cenário | Além do destaque, mostrar a primeira data com saldo negativo e o menor saldo projetado com sua data para cada cenário visível com déficit. | Facilita avaliar o risco, mas acrescenta informações ao dashboard. |

### Decisão aprovada · [ADR-243](../adr/ADR-243.md)

**Opção B.** Destacar os trechos negativos no gráfico e os saldos negativos na tabela. Para cada cenário visível afetado, resumir a primeira data negativa e o menor saldo projetado com sua data. Atualizar o resumo conforme o período e os cenários selecionados. Identificar explicitamente a projeção e usar os indicadores fornecidos por Planning. Distinguir saldo negativo de saldo zero. Preservar a leitura por sinais e rótulos, sem depender apenas de cor. Essa decisão trata da apresentação no dashboard. Notificações seguem as regras dos [alertas proativos](../features/FEATURE-24.md) e os dois níveis da [RN-04.01](../business-rules/04-documentos-automacoes.md), independentemente dos filtros do dashboard.

## ARQ-11.09 — Como consultar a composição do saldo projetado?

O [resumo de déficits](../adr/ADR-243.md) indica o menor saldo do cenário pessimista em 22/08. O usuário quer entender quais entradas e saídas previstas contribuíram para esse saldo.

| Opção | Consulta | Consequência |
|---|---|---|
| A · Abrir o fluxo de caixa | Levar o usuário à tela de fluxo de caixa com data, período e cenário selecionados. | Reutiliza a tela completa, mas interrompe a comparação no dashboard. |
| B · Abrir painel lateral | Mostrar a composição no dashboard e oferecer acesso à tela completa com os mesmos filtros. | Preserva o contexto da comparação, mas exige manter o painel sincronizado com a seleção. |

### Decisão aprovada · [ADR-244](../adr/ADR-244.md)

**Opção B.** Abrir o painel lateral no dashboard pelo resumo de déficits, pelo gráfico ou pela tabela acessível. Oferecer “Ver fluxo de caixa completo” com a mesma data, período, cenário e filtros. Identificar data, cenário e moeda. Apresentar o saldo de partida, as entradas e saídas previstas até a data escolhida e o saldo projetado, distinguindo compromissos de estimativas. Usar os dados autorizados de Planning conforme o [ADR-045](../adr/ADR-045.md). Manter a consulta em modo de leitura e preservar os filtros ao fechar o painel.

## ARQ-11.10 — Como organizar a navegação principal do aplicativo desktop?

O usuário alterna entre dashboard, contas e fluxo de caixa enquanto consulta uma tabela com várias colunas. Como facilitar a troca de telas e preservar espaço para os dados?

| Opção | Navegação | Consequência |
|---|---|---|
| A · Menu superior | Agrupar módulos em menus no topo da janela. | Preserva a largura da tabela, mas exige abrir menus para localizar destinos internos. |
| B · Barra lateral recolhível | Agrupar módulos à esquerda, com ícones e nomes no modo expandido. Permitir recolher a barra para ampliar o conteúdo. | Mantém os destinos frequentes visíveis, mas ocupa largura quando expandida. |

### Decisão aprovada · [ADR-245](../adr/ADR-245.md)

**Opção B.** Usar barra lateral esquerda recolhível no desktop. Exibir ícones e nomes no modo expandido. No modo recolhido, identificar os ícones ao passar o ponteiro ou receber foco. Destacar a tela atual nos dois modos. Manter nomes acessíveis e navegação por teclado nos dois modos. Deixar o workspace ativo visível no cabeçalho e reservar o lado direito para consultas contextuais, como o [painel de composição](../adr/ADR-244.md). Exibir destinos conforme as permissões, mantendo a autorização no servidor. O [ADR-246](../adr/ADR-246.md) definiu os grupos do desktop. A navegação do portal administrativo permanece em aberto.

## ARQ-11.11 — Como organizar os grupos da barra lateral do desktop?

O [catálogo](../features/INDEX.md) reúne funcionalidades, inclusive recursos que atuam dentro de outras telas. Como facilitar o acesso às tarefas cotidianas na [barra lateral](../adr/ADR-245.md)?

| Opção | Organização | Consequência |
|---|---|---|
| A · Seguir o catálogo | Espelhar os grupos funcionais aplicáveis ao desktop e listar seus recursos. | Facilita localizar uma funcionalidade pelo nome do catálogo, mas cria entradas para funções usadas dentro de outros fluxos. |
| B · Agrupar por tarefa | Fixar destinos frequentes, agrupar as telas por objetivo e oferecer ações contextuais onde forem usadas. | Encurta a lista, mas exige tornar as ações contextuais fáceis de encontrar. |

### Decisão aprovada · [ADR-246](../adr/ADR-246.md)

**Opção B.** Organizar as 28 funcionalidades do desktop por tarefa, com os destinos e ações abaixo sujeitos às permissões do usuário.

| Área | Destinos ou ações | FEATURE |
|---|---|---|
| Acesso direto | Dashboard e assistente de IA | 01, 22 |
| Financeiro | Contas, receitas e despesas, transferências, contas a pagar e receber, cartões, recorrências e carteira de criptoativos | 02, 03, 04, 08, 09, 07, 32 |
| Planejamento | Orçamentos, fluxo de caixa, metas, projetos e simulador | 12 a 16 |
| Importação e documentos | Importar, conciliar e consultar documentos. Oferecer leitura de comprovantes durante a importação | 17, 18, 28, 19 |
| Análises | Comportamento financeiro, alertas e saúde financeira | 23, 24, 27 |
| Cadastros | Categorias, fornecedores e moedas | 05, 06, 29 |
| Rodapé | Configurações (incluindo personalização e aprendizado) e Central de Ajuda e Sugestões | 26, 30 |
| Dentro dos fluxos | Lançamento em linguagem natural no assistente e classificação inteligente nos lançamentos e importações | 20, 21 |

Manter a administração da plataforma (FEATURE 31) no portal web. As funcionalidades adiadas 10, 11 e 25 ficam fora da navegação da V1.0. A carteira de criptoativos permanece acessível independentemente da futura área de investimentos.

## ARQ-11.12 — Como expandir os grupos da barra lateral?

Uma pessoa alterna entre Cartões de crédito, em Financeiro, e Fluxo de caixa, em Planejamento. Ao abrir Planejamento na [barra lateral](../adr/ADR-246.md), o que acontece com Financeiro?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Um grupo por vez | Recolher o grupo anterior ao abrir outro. | Reduz a rolagem, mas exige reabrir o grupo a cada troca. |
| B · Grupos independentes | Permitir expandir e recolher cada grupo separadamente. | Facilita alternar entre destinos frequentes, mas pode exigir rolagem em janelas menores. |

### Decisão aprovada · [ADR-247](../adr/ADR-247.md)

**Opção B.** Permitir expandir vários grupos simultaneamente e recolher cada um de forma independente. Permitir rolar a lista central, preservando os acessos diretos e o rodapé. Se o grupo da tela atual for recolhido, indicar nele a localização ativa. Permitir operar os grupos pelo teclado e informar o estado expandido ou recolhido aos leitores de tela. A [ARQ-11.13](../adr/ADR-248.md) definiu a persistência entre sessões.

## ARQ-11.13 — Como preservar as preferências da barra lateral entre sessões?

Uma pessoa deixa Financeiro e Planejamento abertos no espaço familiar. Em outro workspace, usa principalmente Importação e documentos. Ao reabrir o desktop, como encontrar os [grupos da barra lateral](../adr/ADR-247.md)?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Estado inicial fixo | Aplicar a configuração padrão ao iniciar cada sessão. | Simplifica a inicialização, mas exige reorganizar a barra a cada acesso. |
| B · Restaurar a última configuração | Lembrar no dispositivo o estado da barra e dos grupos por usuário e workspace. | Preserva a organização de cada espaço, mas exige isolar as preferências e verificar as permissões atuais. |

### Decisão aprovada · [ADR-248](../adr/ADR-248.md)

**Opção B.** Salvar localmente apenas o estado expandido ou recolhido da barra e dos grupos. Restaurar após autenticação e validação do workspace, ignorando destinos sem permissão. Manter as escolhas isoladas por usuário e espaço, sem guardar dados financeiros. Essa preferência de layout é específica do dispositivo, preservando a [sincronização do tema](../adr/ADR-239.md) entre computadores.

## ARQ-11.14 — Qual tela abrir ao trocar de workspace no desktop?

Uma pessoa consulta os cartões do espaço pessoal e muda para o familiar. A [barra lateral](../adr/ADR-248.md) já reflete as permissões do novo espaço. Qual tela exibir?

| Opção | Destino | Consequência |
|---|---|---|
| A · Dashboard | Abrir a visão inicial autorizada do novo workspace em toda troca. | Torna a mudança previsível, mas exige navegar novamente até Cartões. |
| B · Mesma seção quando permitida | Abrir a tela inicial da seção atual no novo espaço quando autorizada. Caso contrário, voltar à visão inicial permitida. | Facilita repetir tarefas entre espaços, mas exige separar a seção dos dados e seleções anteriores. |

### Decisão aprovada · [ADR-249](../adr/ADR-249.md)

**Opção B.** Abrir a tela inicial da mesma funcionalidade quando autorizada no destino. Caso contrário, abrir o dashboard autorizado ou a visão inicial permitida. Restaurar o menu do novo workspace. No exemplo, abrir a lista de cartões do espaço familiar se o usuário tiver acesso. Manter somente a seção, sem transportar o cartão selecionado, filtros ou dados do espaço pessoal. Limpar o conteúdo anterior, ignorar respostas atrasadas e revalidar no servidor o acesso ao novo workspace e aos recursos. Manter o espaço ativo visível no cabeçalho. Aplicar o [ADR-250](../adr/ADR-250.md) antes de limpar um formulário com alterações não salvas.

## ARQ-11.15 — Como tratar alterações não salvas ao trocar de workspace?

O usuário está cadastrando uma despesa no espaço pessoal e seleciona o espaço familiar antes de salvar. Como evitar a perda do preenchimento ou o registro no espaço errado?

| Opção | Ações no aviso | Consequência |
|---|---|---|
| A · Duas ações | Continuar editando ou descartar as alterações e trocar. | Mantém o aviso simples, mas exige voltar ao formulário para salvar e solicitar a troca novamente. |
| B · Salvar na origem e trocar | Além das duas ações, permitir salvar no espaço de origem e prosseguir após a confirmação do servidor. | Evita repetir a navegação, mas exige identificar a origem com clareza e tratar falhas de salvamento. |

### Decisão aprovada · [ADR-250](../adr/ADR-250.md)

**Opção B.** Identificar os dois espaços no aviso. Oferecer “Salvar no espaço pessoal e trocar”, “Descartar e trocar” e “Continuar editando”. Só oferecer salvamento quando o fluxo permitir, preservando validações, permissões e a [confirmação de propostas da IA](../adr/ADR-046.md). Salvar exclusivamente na origem e aguardar o sucesso confirmado pelo servidor antes de trocar. Se houver erro ou resultado incerto, suspender a troca e preservar o preenchimento enquanto houver autorização. Nunca transferir os campos para o destino. Ao prosseguir, aplicar o [ADR-249](../adr/ADR-249.md).

## ARQ-11.16 — Como verificar um salvamento quando a conexão cai antes da resposta?

O usuário escolheu [salvar na origem e trocar](../adr/ADR-250.md). A conexão caiu depois do envio da despesa. O servidor pode ter concluído a gravação. Como recuperar o resultado sem duplicar a despesa?

| Opção | Verificação | Consequência |
|---|---|---|
| A · Manual | Exibir “Verificar salvamento” para o usuário consultar a operação quando a conexão voltar. | Evita consultas automáticas, mas exige uma ação adicional para retomar a troca. |
| B · Automática com alternativa manual | Consultar o resultado ao reconectar e oferecer verificação manual se a dúvida persistir. | Reduz o esforço do usuário, mas exige limitar as consultas e validar o contexto da operação. |

### Decisão aprovada · [ADR-251](../adr/ADR-251.md)

**Opção B.** Avisar sobre a interrupção e verificar automaticamente ao reconectar. Limitar as consultas automáticas e oferecer “Verificar novamente” se a dúvida persistir. Consultar apenas o resultado da operação original, com a mesma chave e revalidação de usuário, workspace e permissões conforme o [ADR-044](../adr/ADR-044.md). Não reenviar a despesa automaticamente. Manter a troca suspensa enquanto o resultado estiver indefinido. Se o sucesso for confirmado, prosseguir apenas se a solicitação de troca ainda estiver vigente e o destino autorizado. Em caso de falha confirmada, voltar à edição autorizada.

## ARQ-11.17 — Como verificar um salvamento pendente ao reabrir o desktop?

O usuário fecha o aplicativo antes de recuperar a conexão. Ao reabrir, quer saber se a despesa foi registrada. Como preservar a possibilidade de [verificar o resultado](../adr/ADR-251.md) sem armazenar a despesa no dispositivo?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Verificação limitada à sessão | Manter a referência apenas em memória. Após reiniciar, o usuário confere os lançamentos no espaço de origem. | Evita persistência local, mas dificulta distinguir duas despesas semelhantes. |
| B · Referência local temporária | Guardar no dispositivo apenas a referência técnica da operação pendente e o vínculo mínimo com usuário e espaço. Após autenticação e autorização, consultar o resultado original. | Permite verificar a operação exata, mas exige proteger, isolar e remover as referências locais. |

### Decisão aprovada · [ADR-252](../adr/ADR-252.md)

**Opção B.** No mesmo dispositivo, preservar apenas a referência necessária para consultar a operação, sem valores, descrições, credenciais ou campos do formulário. Restringir a recuperação ao usuário original autorizado no workspace de origem. Remover a referência após resultado conclusivo ou expiração. Não reenviar a gravação nem retomar automaticamente uma troca de espaço de uma sessão anterior. A duração e a proteção do armazenamento ficam para especificação.

## ARQ-11.18 — O que fazer com as referências pendentes ao sair da conta?

O usuário escolhe “Sair” em um computador compartilhado enquanto há um salvamento sem confirmação. Diferentemente de apenas [fechar o aplicativo](../adr/ADR-252.md), essa ação encerra a sessão. Em ambas as opções, [interromper as consultas da sessão encerrada](../adr/ADR-194.md) e preservar a operação no servidor.

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Preservar até expirar | Manter a referência protegida para consulta após novo acesso autorizado da mesma conta. | Facilita a conferência posterior, mas deixa um vínculo local após a saída explícita. |
| B · Apagar ao sair | Avisar sobre a pendência e remover as referências locais da conta ao sair, mesmo sem conexão. | Reduz os dados deixados no dispositivo, mas o usuário terá de conferir os lançamentos na origem ao voltar. |

### Decisão aprovada · [ADR-253](../adr/ADR-253.md)

**Opção B.** Informar que a despesa pode ter sido registrada e orientar a conferência antes de lançá-la novamente. Permitir sair sem esperar pela conexão. Apagar somente as referências da conta que saiu. A saída não cancela nem reenvia a gravação.

## ARQ-11.19 — O que fazer com as referências pendentes quando a sessão expira?

A sessão expira por tempo enquanto o usuário aguarda a confirmação de uma despesa. Ele não escolheu [sair da conta](../adr/ADR-253.md). Em ambas as opções, interromper as consultas e bloquear o acesso aos dados da sessão expirada. A questão não abrange revogação de acesso ou encerramento remoto.

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Apagar | Remover as referências da conta assim que a sessão expirar. | Reduz a permanência de dados locais, mas exige conferir os lançamentos manualmente. |
| B · Preservar até o prazo original | Manter as referências protegidas, sem renovar seu prazo. Consultar somente após nova autenticação da mesma conta e revalidação das permissões. | Permite identificar a operação exata, mas exige isolar as referências enquanto a sessão estiver bloqueada. |

### Decisão aprovada · [ADR-254](../adr/ADR-254.md)

**Opção B.** Preservar a [recuperação temporária](../adr/ADR-252.md) sem prolongar a sessão nem o prazo da referência. Não revelar pendências antes da autenticação e da autorização. Não reenviar a despesa nem retomar a troca de workspace anterior.

## ARQ-11.20 — O que fazer com as referências quando o usuário encerra a sessão remotamente?

Pelo celular, o usuário [encerra a sessão de um computador](../adr/ADR-193.md) que ficou em outro local. Em ambas as opções, o servidor bloqueia a sessão e [interrompe os fluxos](../adr/ADR-194.md). Se o computador estiver desconectado, a limpeza local depende de ele receber a confirmação do encerramento ou de a referência vencer.

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Preservar até o prazo original | Aplicar a regra de [expiração por tempo](../adr/ADR-254.md) e exigir nova autenticação e autorização para consultar. | Permite recuperar a operação exata, mas mantém o vínculo local após o encerramento deliberado. |
| B · Apagar ao confirmar o encerramento | Remover no computador as referências vinculadas à sessão encerrada assim que o cliente receber a confirmação. | Reduz os dados mantidos no dispositivo, mas exige conferência manual dos lançamentos ao voltar. |

### Decisão aprovada · [ADR-255](../adr/ADR-255.md)

**Opção B.** Apagar apenas as referências da sessão encerrada assim que o desktop receber a confirmação do servidor, respeitando o vencimento original se ocorrer antes. Preservar outras sessões e contas. Uma falha de rede isolada não comprova encerramento remoto. Não cancelar nem reenviar a gravação.

## ARQ-11.21 — O que fazer com as referências quando o usuário perde acesso a um workspace ou recurso?

O usuário continua conectado, mas perde a permissão de consultar uma conta financeira enquanto aguarda o resultado de um salvamento. Em ambas as opções, o servidor bloqueia o acesso ao resultado conforme a [REV-04](REVIEW.md). O desktop interrompe as consultas afetadas e oculta os dados ao receber a confirmação da revogação.

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Preservar até o prazo original | Manter a referência protegida e permitir consulta somente se o acesso for restabelecido e revalidado dentro do prazo. | Facilita a recuperação após uma revogação temporária, mas conserva um vínculo com o recurso restrito. |
| B · Apagar apenas as referências afetadas | Remover as referências abrangidas pela revogação confirmada e preservar as demais. | Reduz os vínculos locais, mas exige conferência manual se o acesso voltar. |

### Decisão aprovada · [ADR-256](../adr/ADR-256.md)

**Opção B.** Se o usuário perder acesso ao workspace inteiro, remover as referências dele naquele espaço. Se perder acesso a um único recurso, limitar a limpeza às operações afetadas. Uma falha de conexão não comprova revogação. Preservar as gravações no servidor.

## ARQ-11.22 — Para onde ir quando o usuário perde acesso ao workspace ativo?

O usuário está no espaço familiar e perde o acesso a ele, mas continua autenticado. Após a [revogação confirmada](../adr/ADR-256.md), limpar a tela e as seleções do espaço anterior, descartar respostas tardias e consultar os espaços autorizados. A questão trata da perda de acesso ao espaço inteiro.

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Abrir outro espaço automaticamente | Avisar e abrir a visão inicial do último espaço ainda autorizado. | Reduz os passos, mas pode exibir dados pessoais durante uma apresentação do espaço familiar. |
| B · Solicitar escolha explícita | Exibir uma tela neutra com um aviso e um seletor de espaços autorizados, mesmo que reste apenas um. | Evita abrir dados financeiros de outro espaço sem intenção do usuário, mas exige uma escolha adicional. |

### Decisão aprovada · [ADR-257](../adr/ADR-257.md)

**Opção B.** Informar em uma tela neutra que o acesso ao espaço foi encerrado. Exigir escolha explícita entre os espaços autorizados, mesmo que reste apenas um. Revalidar o destino escolhido no servidor antes de abrir a [visão autorizada](../adr/ADR-249.md). Se não houver espaços disponíveis, informar essa condição e oferecer acesso ao [suporte](../adr/ADR-235.md). Distinguir indisponibilidade de rede de uma lista vazia confirmada.

## ARQ-11.23 — Para onde ir quando o usuário perde acesso apenas ao recurso aberto?

O usuário consulta uma conta bancária familiar e perde a permissão de vê-la, mas continua autorizado no workspace. Em ambas as opções, [ocultar o conteúdo e interromper as consultas afetadas](../adr/ADR-256.md), descartar respostas tardias e avisar sobre a perda de acesso sem revelar detalhes do recurso.

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Voltar à visão inicial | Abrir o dashboard autorizado ou a visão inicial permitida do workspace. | Simplifica a navegação, mas exige reabrir a seção para continuar o trabalho. |
| B · Voltar à lista autorizada | Atualizar a lista da mesma seção com as permissões atuais, sem selecionar outro item. Se a seção ficar indisponível, abrir a visão inicial permitida. | Preserva o contexto, mas exige atualizar também filtros e totais afetados pela revogação. |

### Decisão aprovada · [ADR-258](../adr/ADR-258.md)

**Opção B.** Manter o workspace ativo e revalidar a seção e os recursos no servidor conforme a [REV-04](REVIEW.md). Voltar à lista autorizada de contas, carteiras de criptoativos, documentos ou projetos, sem selecionar outro item. Atualizar filtros e totais afetados. Se a seção ficar indisponível, abrir a visão inicial permitida. Se o acesso ao workspace inteiro também for revogado, aplicar a [escolha explícita de espaço](../adr/ADR-257.md).

Na [UX-42](../ux/42-simulacoes-salvas.md), se o espaço e a simulação continuarem acessíveis, permitir iniciar outra simulação com hipóteses ainda autorizadas e comprovadamente independentes das fontes restritas. Solicitar nova seleção de fontes. Omitir campos de origem incerta e impedir comparações que revelem dados revogados. Limpar dados afetados da tela e da memória local, descartar respostas tardias e manter a alternativa em branco. Se o acesso à própria simulação for revogado, aplicar o ADR-258.

## ARQ-11.24 — Como atualizar uma tela de consulta após reconectar ao servidor?

O usuário consultava a lista de contas quando a conexão com o servidor caiu. A [ARQ-01](ARQ-01-solution.md) exige conexão com o servidor. A questão trata apenas da retomada de uma consulta, sem formulário em edição ou [salvamento pendente](../adr/ADR-251.md).

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Atualização manual | Ao reconectar, avisar que a conexão voltou e oferecer “Atualizar”. | Evita consultas automáticas, mas exige uma ação para voltar a consultar os dados. |
| B · Atualização automática | Ao reconectar, revalidar sessão, workspace e permissões e atualizar a tela ativa. Oferecer “Tentar novamente” se a consulta falhar. | Permite retomar a leitura sem um clique extra, mas exige limitar as tentativas e descartar respostas antigas. |

### Decisão aprovada · [ADR-259](../adr/ADR-259.md)

**Opção B.** Atualizar automaticamente a consulta ativa após revalidar sessão, workspace e permissões no servidor. Descartar respostas antigas, limitar as tentativas conforme a [ARQ-03](ARQ-03-grpc.md) e oferecer “Tentar novamente” se a falha persistir. Restaurar apenas filtros ainda autorizados e exibir os dados atualizados após validação. Se houver revogação confirmada, aplicar o [destino autorizado](../adr/ADR-258.md). Não repetir gravações.

## ARQ-11.25 — Como tratar um formulário ainda não enviado quando a conexão cai?

O usuário preenche uma nova despesa e perde a conexão antes de clicar em “Salvar”. Nenhuma gravação foi enviada. O aplicativo permanece aberto. A [ARQ-01](ARQ-01-solution.md) exige conexão com o servidor. Em ambas as opções, bloquear a edição e o envio durante a queda, sem gravar o formulário em disco ou criar uma fila de envios.

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Reiniciar o preenchimento | Descartar os campos ao perder a conexão e reabrir o formulário vazio após a revalidação. | Reduz a permanência dos dados em memória, mas exige redigitar tudo mesmo após uma queda breve. |
| B · Preservar na memória da sessão | Ocultar o formulário durante a queda e manter os campos apenas na memória da sessão ativa. Após reconectar, revalidar o acesso e permitir revisar o preenchimento. | Evita redigitação, mas exige descartar dados se a sessão terminar ou o acesso for revogado. |

### Decisão aprovada · [ADR-260](../adr/ADR-260.md)

**Opção B.** Ocultar e bloquear o formulário durante a queda e preservar o preenchimento exclusivamente na memória da sessão. Permitir a revisão apenas na mesma sessão e no workspace de origem, após revalidar as permissões e os campos no servidor. Exigir que o usuário escolha “Salvar”. Descartar o preenchimento ao fechar o aplicativo, encerrar ou expirar a sessão ou perder a autorização necessária. Se a gravação já tiver sido enviada, aplicar a [verificação da operação original](../adr/ADR-251.md).

## ARQ-11.26 — Como tratar edições concorrentes após reconectar?

Duas pessoas editam uma despesa compartilhada. Uma delas perde a conexão antes de salvar. Enquanto isso, a outra salva uma alteração. Ao [retomar o formulário](../adr/ADR-260.md), o servidor detecta que a versão mudou. A primeira pessoa ainda tem permissão para consultar e editar a despesa.

Em ambas as opções, aplicar o [controle de versão](../adr/ADR-044.md), impedir a gravação desatualizada e exigir nova ação explícita para salvar. Não mesclar alterações automaticamente.

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Recarregar e reeditar | Avisar sobre o conflito e pedir confirmação antes de descartar a edição local e carregar a versão atual. | Simplifica a tela, mas exige redigitar as alterações desejadas. |
| B · Comparar e revisar | Exibir os campos divergentes da versão atual e da edição local. Permitir reaplicar alterações escolhidas sobre a versão atual antes de salvar. | Reduz a redigitação e torna o conflito visível, mas exige validar a combinação dos campos. |

### Decisão aprovada · [ADR-261](../adr/ADR-261.md)

**Opção B.** Comparar a versão atual e o preenchimento local somente nos campos autorizados. Preservar a versão atual em todos os campos que o usuário não escolher reaplicar. Permitir aceitar a versão atual sem gravar ou revisar os campos editáveis que o usuário deseja reaplicar. Ao salvar, revalidar versão, permissões e regras financeiras no servidor. Se houver outra alteração concorrente, renovar a comparação.

## ARQ-11.27 — Como comparar alterações feitas no mesmo campo?

João e Maria partiram de uma despesa editável de R$ 150,00. Maria salvou R$ 165,00 enquanto João alterou o valor localmente para R$ 180,00. Como mostrar o conflito durante a [revisão das edições](../adr/ADR-261.md)?

| Opção | Apresentação | Consequência |
|---|---|---|
| A · Dois valores | Mostrar o valor atual de R$ 165,00 e a edição local de R$ 180,00. | Ocupa menos espaço, mas o usuário precisa lembrar o valor de partida. |
| B · Três valores | Mostrar também os R$ 150,00 que estavam no formulário ao iniciar a edição. | Evidencia o que mudou de cada lado, mas exige manter o valor de partida protegido na memória da sessão. |

### Decisão aprovada · [ADR-262](../adr/ADR-262.md)

**Opção B.** Quando as duas partes alterarem o mesmo campo para valores diferentes, mostrar “Valor original”, “Valor atual” e “Sua edição”. Manter o original apenas na memória da sessão e usá-lo somente como referência. Permitir manter o valor atual ou reaplicar a edição local. Respeitar as [regras de descarte do formulário](../adr/ADR-260.md) e a autorização atual. Não somar diferenças nem sugerir uma média.

## ARQ-11.28 — Como orientar a escolha quando vários campos estão em conflito?

Duas pessoas alteraram tanto o valor quanto a categoria de uma despesa, com resultados diferentes. O usuário quer reaplicar parte da edição local. Como iniciar a [comparação](../adr/ADR-262.md)?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Valor atual pré-selecionado | Começar com a versão do servidor marcada em cada conflito. O usuário indica o que deseja reaplicar. | Reduz cliques, mas uma alteração local pode ser descartada por distração. |
| B · Escolha explícita por conflito | Iniciar sem seleção e exigir uma escolha em cada campo conflitante antes de salvar a revisão. | Evita decisões implícitas, mas exige mais ações quando há muitos conflitos. |

### Decisão aprovada · [ADR-263](../adr/ADR-263.md)

**Opção B.** Iniciar sem pré-seleção, mostrar o número de conflitos resolvidos em relação ao total e manter “Salvar alterações” desabilitado até que o usuário escolha uma opção em cada conflito. Aplicar essa exigência apenas aos campos em conflito. Preservar a opção de [aceitar toda a versão atual sem gravar](../adr/ADR-261.md). Validar o conjunto dos campos no servidor ao salvar.

## ARQ-11.29 — Como tratar uma nova alteração durante a revisão de conflitos?

João já escolheu como resolver os conflitos de valor e categoria. Antes de concluir, Maria muda novamente apenas a categoria. O servidor rejeita a versão desatualizada e o aplicativo [renova a comparação](../adr/ADR-261.md). Como tratar as escolhas anteriores?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Reiniciar todas as escolhas | Apresentar novamente todos os conflitos sem seleção. | Simplifica a revisão, mas exige repetir escolhas mesmo quando nada mudou naquele campo. |
| B · Preservar escolhas ainda válidas | Manter somente as escolhas explícitas cujos valores, permissões e dependências permaneçam inalterados. Reabrir os conflitos novos ou afetados sem seleção. | Evita repetir trabalho, mas exige identificar quando uma alteração afeta outros campos. |

### Decisão aprovada · [ADR-264](../adr/ADR-264.md)

**Opção B.** Informar que a versão mudou. Preservar e destacar apenas escolhas explícitas cujos valores, permissões e dependências permaneçam inalterados. Reabrir conflitos novos ou afetados sem seleção e atualizar o [progresso](../adr/ADR-263.md). Em caso de dúvida sobre uma dependência, pedir nova escolha nos campos afetados. Retirar da contagem os conflitos que deixaram de existir. Exigir nova ação para salvar e revalidar o conjunto no servidor.

## ARQ-11.30 — Onde permitir a ocultação de valores financeiros no desktop?

Durante um compartilhamento de tela, o usuário quer explicar como organiza suas contas sem exibir saldos ou valores de lançamentos. Como manter a privacidade ao navegar?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Apenas no dashboard | Oferecer “Ocultar valores” no [dashboard](../features/FEATURE-01.md), com indicação do alcance local. | Simplifica a aplicação, mas os valores voltam a aparecer ao abrir outra seção. |
| B · Em todas as telas de consulta | Oferecer o controle no [cabeçalho do desktop](../adr/ADR-245.md) e manter a ocultação ao navegar entre consultas. | Evita exposição ao trocar de tela, mas exige tratar também gráficos, detalhes, tabelas e leitores de tela. |

### Decisão aprovada · [ADR-265](../adr/ADR-265.md)

**Opção B.** Oferecer “Ocultar valores” e “Mostrar valores” no cabeçalho com ícone de olho e acesso por teclado. Manter a ocultação ao navegar entre consultas. Enquanto a ocultação estiver ativa, substituir os montantes por uma indicação neutra, inclusive em rótulos acessíveis e detalhes de gráficos. Ocultar visualizações que revelem os valores pela escala. Preservar as [permissões por recurso](REVIEW.md). A decisão cobre as consultas estruturadas do aplicativo. Formulários, documentos originais, texto livre e arquivos exportados ficam fora desta decisão.

## ARQ-11.31 — Como exibir os valores ao reabrir o desktop?

O usuário fecha o aplicativo com os valores visíveis e o reabre durante uma reunião. Como iniciar a primeira [consulta financeira](../adr/ADR-265.md) após a autenticação?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Lembrar a última escolha | Restaurar a preferência local da mesma conta no dispositivo. | Poupa uma ação frequente, mas pode expor valores se o usuário mudou de ambiente. |
| B · Sempre iniciar com valores ocultos | A cada abertura do aplicativo, manter os montantes ocultos até o usuário escolher “Mostrar valores”. | Evita exposição na primeira tela, mas exige uma ação a cada abertura para visualizar os valores. |

### Decisão aprovada · [ADR-266](../adr/ADR-266.md)

**Opção B.** A cada abertura, ocultar os valores antes do primeiro carregamento e anúncio acessível, independentemente da última escolha. Revelar montantes autorizados somente ao acionar “Mostrar valores”. Preservar a escolha durante a navegação e a [reconexão na mesma sessão](../adr/ADR-259.md).

## ARQ-11.32 — Como exibir os valores ao trocar de workspace?

Durante uma reunião, o usuário exibe os valores do espaço empresarial e [troca para o espaço pessoal](../adr/ADR-249.md). O aplicativo continua aberto. Se os valores já estiverem ocultos, ambas as opções mantêm a ocultação. O que fazer se estavam visíveis?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Manter a escolha da sessão | Exibir os valores autorizados no destino quando estiverem visíveis na origem. | Facilita alternar entre espaços, mas pode expor dados pessoais durante o compartilhamento de tela. |
| B · Ocultar a cada troca | Iniciar o destino com os valores ocultos, inclusive ao retornar a um espaço já visitado. | Evita transferir a escolha de exibição entre espaços, mas exige uma ação para mostrar valores após cada troca. |

### Decisão aprovada · [ADR-267](../adr/ADR-267.md)

**Opção B.** A cada troca, inclusive ao retornar a um workspace já visitado, aplicar a [ocultação](../adr/ADR-265.md) antes de exibir ou anunciar qualquer valor do destino. Se a troca for cancelada e o usuário continuar na origem, preservar a escolha vigente. A navegação dentro do mesmo espaço segue o [ADR-266](../adr/ADR-266.md).

## ARQ-11.33 — Como editar uma despesa com os valores ocultos?

Durante o compartilhamento de tela, o usuário abre uma despesa para corrigir a categoria. O [modo de privacidade](../adr/ADR-265.md) está ativo. Como permitir a edição sem revelar montantes por acidente?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Revelar pelo controle global | Exigir “Mostrar valores” antes de abrir o formulário. | Simplifica a edição, mas também revela os montantes das consultas do workspace. |
| B · Revelar apenas no formulário | Abrir com os montantes ocultos. Permitir editar campos como a categoria e oferecer “Mostrar valores neste formulário” para consultar ou alterar o valor. | Limita a exposição, mas exige separar a visibilidade do formulário da escolha global. |

### Decisão aprovada · [ADR-268](../adr/ADR-268.md)

**Opção B.** Permitir editar campos não monetários com a ocultação global ativa. Oferecer “Mostrar valores neste formulário” sem revelar valores nas demais telas. Manter os montantes ocultos também para leitores de tela até a escolha explícita. Exigir que o usuário veja e revise qualquer alteração de valor antes de confirmá-la. Ao fechar o formulário, encerrar a exibição local e preservar a ocultação nas consultas. A decisão abrange campos monetários estruturados. Texto livre e anexos ficam para avaliação separada.

## ARQ-11.34 — Como proteger descrições e observações com a privacidade ativa?

Uma despesa tem a observação “Entrada de R$ 2.000,00 para a reforma”. Mesmo com o [valor estruturado oculto](../adr/ADR-268.md), a observação revela o montante. Como tratar textos livres de lançamentos nas consultas e nos formulários?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Manter o texto visível | Ocultar apenas os campos monetários estruturados e avisar que descrições e observações podem conter valores. | Facilita identificar lançamentos, mas expõe números e detalhes pessoais escritos no texto. |
| B · Ocultar o texto inteiro | Ocultar descrições e observações por padrão e permitir revelar apenas o campo escolhido. | Protege também valores por extenso e informações pessoais, mas exige uma ação adicional para identificar lançamentos semelhantes. |

### Decisão aprovada · [ADR-269](../adr/ADR-269.md)

**Opção B.** Ocultar integralmente descrições e observações em consultas e formulários. Revelar apenas o campo escolhido daquele lançamento. Oferecer “Mostrar descrição” ou “Mostrar observação” por teclado ou clique. Manter o texto oculto também nos detalhes por foco e para leitores de tela até a escolha explícita. Encerrar a exibição ao sair da tela ou fechar o formulário. Manter independentes os controles de texto e de valores. Anexos e documentos originais ficam para avaliação separada.

## ARQ-11.35 — Como apresentar os anexos de um lançamento com a privacidade ativa?

O usuário abre uma despesa durante uma reunião. O nome de um comprovante inclui o beneficiário e o valor pago. Como listar os anexos sem expor o conteúdo dos arquivos?

Em ambas as opções, respeitar a [autorização independente por documento](../adr/ADR-174.md). Listar e contar apenas anexos autorizados. Ocultar miniaturas e trechos extraídos. A abertura do documento original fica para decisão separada.

| Opção | Apresentação | Consequência |
|---|---|---|
| A · Exibir os nomes | Mostrar os nomes originais sem prévias. | Facilita identificar o arquivo, mas o nome pode revelar informações pessoais ou valores. |
| B · Usar rótulos genéricos | Mostrar “Anexo 1”, “Anexo 2” e permitir revelar cada nome individualmente. | Protege os nomes durante a navegação, mas exige uma ação adicional para diferenciar arquivos. |

### Decisão aprovada · [ADR-270](../adr/ADR-270.md)

**Opção B.** Numerar apenas os anexos autorizados com rótulos genéricos, sem exibir nomes originais ou prévias. Oferecer “Mostrar nome” por clique ou teclado sem abrir o arquivo. Aplicar a proteção também aos leitores de tela e às dicas por foco ou ponteiro. Voltar a ocultar o nome ao sair da tela ou fechar o formulário, como nas [descrições e observações](../adr/ADR-269.md).

## ARQ-11.36 — Como abrir um documento original com a privacidade ativa?

Depois de [identificar um anexo](../adr/ADR-270.md), o usuário decide abrir um comprovante durante uma reunião. O original pode conter nomes, valores e dados bancários. Em ambas as opções, revalidar no servidor o [acesso ao documento](../adr/ADR-174.md) e avisar que o conteúdo original será exibido integralmente.

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Desativação global | Exigir que o usuário desative a privacidade antes de abrir o documento. | Simplifica a regra, mas expõe também os dados das consultas ao fundo. |
| B · Confirmação por documento | Oferecer “Abrir apenas este documento” e “Cancelar”. Manter a privacidade global ativa. | Limita a exposição ao arquivo escolhido, mas exige confirmação a cada abertura. |

### Decisão aprovada · [ADR-271](../adr/ADR-271.md)

**Opção B.** A cada abertura, avisar sobre o conteúdo sensível e oferecer “Abrir apenas este documento” ou “Cancelar”, mantendo a privacidade global ativa. Antes da confirmação, manter conteúdo, miniaturas e texto extraído ocultos, inclusive para leitores de tela. Ao confirmar, abrir somente o original autorizado. Ao fechar, voltar à lista protegida. Cancelar mantém o conteúdo fechado. A confirmação vale apenas para aquela abertura e não concede permissão de [exportação](../adr/ADR-202.md).

## ARQ-11.37 — Como confirmar uma exportação com a privacidade ativa?

O usuário quer exportar lançamentos enquanto compartilha a tela. O arquivo pode conter valores que estão ocultos na interface. Como deixar isso claro antes de gerar o pacote?

Em ambas as opções, preservar o [resumo e a confirmação da exportação](../adr/ADR-202.md), as permissões por recurso e a seleção explícita de anexos. O pacote contém os dados autorizados do escopo escolhido, sem aplicar a ocultação visual da tela.

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Exigir visibilidade global | Pedir que o usuário desative a privacidade antes de revisar e confirmar a exportação. | Permite revisar os valores diretamente, mas expõe também outras consultas. |
| B · Manter a privacidade ativa | Exibir o resumo protegido e destacar na confirmação que o arquivo conterá dados sem ocultação. Permitir revelar detalhes individualmente para revisão. | Preserva as demais telas, mas exige comunicar claramente a diferença entre a tela e o arquivo. |

### Decisão aprovada · [ADR-272](../adr/ADR-272.md)

**Opção B.** Proteger o resumo e permitir revelar detalhes individualmente. Avisar que o arquivo contém os dados reais autorizados, com a [precisão registrada](../adr/ADR-206.md). Integrar o aviso à confirmação existente, sem uma segunda janela. Oferecer “Cancelar” e “Confirmar exportação”. Manter a [privacidade das consultas](../adr/ADR-265.md) durante e após o pedido. A confirmação não amplia o acesso do usuário.

## ARQ-11.38 — Como lembrar o usuário sobre a privacidade ao baixar o ZIP?

O usuário confirmou a exportação em casa e abriu a [central de exportações](../adr/ADR-208.md) mais tarde, durante uma reunião. O modo de privacidade está ativo. Como lembrar que o conteúdo do ZIP pode revelar os valores ocultos na tela?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Aviso apenas na solicitação | Manter o aviso na [confirmação do pedido](../adr/ADR-272.md) e exibir apenas a ação de download na central. | Reduz o texto na central, mas o usuário pode ter esquecido o aviso. |
| B · Lembrete junto ao download | Exibir um aviso curto ao lado de “Baixar ZIP”, acessível também ao leitor de tela. | Relembra o risco no momento de salvar o arquivo e ocupa uma linha adicional na central. |

### Decisão aprovada · [ADR-273](../adr/ADR-273.md)

**Opção B.** Exibir “O ZIP contém dados sem ocultação. Salve-o em um local privado.” Associar o aviso ao botão “Baixar ZIP”, inclusive para leitores de tela. Manter a privacidade ativa sem exigir outra confirmação. Preservar a revalidação das permissões antes de cada download e o [prazo de disponibilidade](../adr/ADR-209.md).

## ARQ-11.39 — Como consultar uma conversa com o assistente financeiro durante o modo de privacidade?

O usuário abre o [assistente financeiro](../features/FEATURE-22.md) enquanto compartilha a tela. Tanto as perguntas quanto as respostas podem incluir saldos, nomes e trechos de documentos. Como consultar uma orientação sem expor o restante do histórico?

Em ambas as opções, ocultar inicialmente mensagens, títulos sensíveis e prévias, inclusive para leitores de tela. Manter a [privacidade global](../adr/ADR-265.md), a autorização atual por recurso e a [matriz de privacidade da IA](../adr/ADR-067.md).

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Revelar a conversa | Permitir exibir todo o histórico autorizado da conversa escolhida com uma ação. | Facilita acompanhar o contexto, mas pode revelar informações de outras mensagens. |
| B · Revelar por mensagem | Permitir exibir apenas a pergunta ou resposta escolhida por clique ou teclado. | Limita a exposição, mas exige mais ações para acompanhar uma troca longa. |

### Decisão aprovada · [ADR-274](../adr/ADR-274.md)

**Opção B.** Oferecer “Mostrar mensagem” por clique ou teclado para exibir apenas a mensagem autorizada escolhida, sem revelar automaticamente a pergunta ou a resposta relacionada. Ocultar novamente o conteúdo ao sair da conversa. A abertura de um [documento original](../adr/ADR-271.md) e a [confirmação de uma proposta financeira](../adr/ADR-046.md) continuam independentes.

## ARQ-11.40 — Como revisar uma proposta financeira da IA com a privacidade ativa?

Durante uma reunião, o usuário pede ao assistente que prepare o registro de uma despesa. Como revisar os efeitos da proposta sem expor outras informações?

Em ambas as opções, [mostrar uma mensagem](../adr/ADR-274.md) não confirma a operação. A [prévia versionada](../adr/ADR-046.md) deve apresentar a ação, os recursos, os valores, as moedas e os impactos antes e depois. O motor financeiro calcula os efeitos. A execução exige confirmação explícita da versão e revalidação no servidor.

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Visibilidade global | Exigir a desativação da privacidade para revisar a prévia. | Simplifica o controle, mas pode expor outras mensagens e consultas. |
| B · Exibição restrita à proposta | Oferecer “Revisar proposta” para revelar somente a prévia selecionada, mantendo a proteção das demais telas. | Limita a exposição aos dados necessários para decidir, mas exige um controle próprio de exibição. |

### Decisão aprovada · [ADR-275](../adr/ADR-275.md)

**Opção B.** Oferecer “Revisar proposta” para abrir somente a prévia selecionada e manter as demais mensagens e telas protegidas. Permitir cancelar sem revelar detalhes. Disponibilizar a confirmação somente com a prévia completa e atual aberta, inclusive para leitores de tela. Encerrar a exibição local ao sair da revisão. Se os efeitos mudarem, apresentar nova prévia e exigir nova confirmação.

## ARQ-11.41 — Como apresentar alertas financeiros no desktop com privacidade ativa?

Durante uma apresentação, o usuário recebe um [alerta de risco de saldo insuficiente](../features/FEATURE-24.md). O próprio título pode revelar a situação financeira, mesmo sem valores. Como chamar a atenção do usuário sem expor detalhes?

A decisão abrange os avisos dentro do aplicativo. Preservar as regras de geração, frequência, canais e autorização por recurso da [REV-04](REVIEW.md).

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Mostrar o tipo do alerta | Exibir “Risco de saldo insuficiente” sem valores, contas ou nomes. | Facilita avaliar o assunto de imediato, mas pode revelar uma dificuldade financeira. |
| B · Mostrar apenas a prioridade | Exibir um aviso genérico com a prioridade e oferecer “Ver alerta” para revelar apenas o item escolhido. | Protege o assunto, mas exige uma ação para entender a situação. |

### Decisão aprovada · [ADR-276](../adr/ADR-276.md)

**Opção B.** Ocultar o assunto e os detalhes. Identificar a prioridade em texto, inclusive para leitores de tela. Oferecer “Ver alerta” para revelar apenas o item escolhido. Revalidar o acesso antes de abrir os detalhes. Manter os demais alertas e consultas protegidos e ocultar novamente o conteúdo ao fechar. Preservar os [avisos de segurança da conta](../adr/ADR-197.md).

## ARQ-11.42 — Oferecer notificações financeiras do sistema operacional na V1.0?

O usuário minimiza o aplicativo e recebe um alerta de vencimento. Além do [aviso dentro do desktop](../adr/ADR-276.md), devemos permitir uma notificação do sistema operacional?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Sem notificações nativas | Manter os avisos no aplicativo e os demais canais configurados. | Evita exposição na tela bloqueada, mas o usuário pode perceber o alerta mais tarde. |
| B · Notificação nativa opcional | Com o desktop em execução, permitir ativação por usuário e dispositivo. Exibir apenas um aviso genérico, mesmo com a privacidade global desativada. | Chama a atenção com a janela minimizada, mas o aviso pode aparecer na tela bloqueada ou no histórico do sistema. |

### Decisão aprovada · [ADR-277](../adr/ADR-277.md)

**Opção B.** Oferecer notificações nativas em Windows, macOS e Linux enquanto o aplicativo estiver em execução, inclusive minimizado. Começar com o canal desativado por usuário e dispositivo. Respeitar a permissão do sistema e as [preferências de alertas](../features/FEATURE-24.md). Usar “Você tem um novo alerta no MyFinance”, sem assunto, prioridade, valores, nomes ou workspace. Ao clicar, abrir o aplicativo e exigir sessão válida e autorização atual antes de consultar alertas. Manter os detalhes no aplicativo. Dispensar serviço adicional e interromper a entrega nativa quando o aplicativo for encerrado.

A [UX-21](../ux/21-alertas.md) separa “Para mim neste espaço” de “Só neste computador”. Mostrar o estado da permissão do sistema junto à preferência local. Informar o resultado de cada grupo sem desfazer alterações confirmadas no outro. Preservar a leitura e os demais canais.

A [UX-32](../ux/32-alertas-planejamento.md) permite ativar separadamente avisos preventivos de orçamento, metas e projetos por usuário e espaço. Todos começam desligados. O desvio confirmado independe da preferência preventiva e atualiza a mesma ocorrência com nova revisão, mesmo se a previsão já tiver sido lida. Distinguir “Risco previsto” de “Desvio confirmado” por texto e valor nos detalhes autorizados. Com privacidade ativa, preservar o aviso genérico.

Na [UX-31](../ux/31-alertas-cripto.md), informar se a referência já atinge o limite. Com privacidade ativa, usar aviso genérico até revelar os detalhes autorizados. Exibir fonte, moeda, preço e horário nos detalhes. Mostrar “Aguardando cotação válida” se faltar referência elegível.

A [PB-37](../contracts/37-alertas.md) sincroniza a leitura quando o destinatário visualiza os detalhes autorizados. Antes de emitir o aviso nativo, descartar revisões já lidas. Uma leitura atrasada não elimina avisos de agravamento posteriores. Preservar preferências locais.

## ARQ-11.43 — O que deve acontecer ao fechar a janela principal do desktop?

O usuário quer liberar espaço na tela e continuar recebendo [notificações nativas](../adr/ADR-277.md). Minimizar já mantém o aplicativo em execução. Como tratar o botão de fechar a janela principal?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Sempre encerrar | Fechar a janela encerra o aplicativo. Para continuar recebendo avisos nativos, o usuário precisa minimizar. | Simplifica o encerramento, mas um clique em fechar interrompe os avisos. |
| B · Permitir execução em segundo plano | Encerrar por padrão e oferecer uma preferência local para continuar em execução ao fechar a janela. | Mantém os avisos para quem escolher essa opção, mas consome recursos e exige indicar que o aplicativo continua ativo. |

### Decisão aprovada · [ADR-278](../adr/ADR-278.md)

**Opção B.** Encerrar o aplicativo por padrão ao fechar a janela. Oferecer a preferência local “Continuar executando em segundo plano ao fechar a janela”, inicialmente desativada, somente onde houver um controle acessível na bandeja ou barra de menus para “Abrir MyFinance” e “Encerrar aplicativo”. Sem esse controle, manter o encerramento padrão. Explicar a diferença entre fechar a janela e encerrar o aplicativo. Respeitar a validade da sessão e as preferências de notificação. Ativar notificações não ativa a execução em segundo plano.

## ARQ-11.44 — Como proteger os valores ao reabrir a janela pelo ícone do aplicativo?

O usuário deixou os saldos visíveis, fechou a janela e manteve o [desktop em segundo plano](../adr/ADR-278.md). Durante uma reunião, escolhe “Abrir MyFinance”. A sessão continua válida. Como apresentar as consultas financeiras?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Preservar a escolha | Manter a visibilidade anterior se a sessão e o workspace continuarem os mesmos. | Facilita retomar o trabalho, mas pode expor saldos em outro ambiente. |
| B · Ocultar ao reabrir a janela | Restaurar a ocultação antes da primeira exibição ou anúncio acessível, mesmo com o processo ainda em execução. | Evita exposição acidental, mas exige acionar “Mostrar valores” para voltar a ver os montantes. |

### Decisão aprovada · [ADR-279](../adr/ADR-279.md)

**Opção B.** Ao reabrir pela bandeja ou barra de menus, ocultar os valores antes da primeira exibição ou anúncio acessível. Aplicar às consultas a mesma proteção da [abertura do aplicativo](../adr/ADR-266.md). Se a sessão tiver expirado, exigir autenticação antes de consultar dados. A questão abrange a reabertura após fechar a janela e manter o processo ativo. Restaurar uma janela apenas minimizada fica fora desta decisão.

## ARQ-11.45 — Como restaurar uma janela apenas minimizada?

O usuário minimiza a janela para conferir uma planilha e volta ao MyFinance na mesma sessão. A janela permaneceu aberta, diferentemente da [reabertura pela bandeja após fechamento](../adr/ADR-279.md).

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Preservar a escolha | Manter a visibilidade anterior ao restaurar a janela no mesmo workspace e sessão válida. | Facilita alternar entre aplicativos, mas pode revelar saldos se o usuário começou a compartilhar a tela. |
| B · Ocultar ao restaurar | Restabelecer a privacidade antes de exibir ou anunciar os valores após cada minimização. | Reduz o risco de exposição, mas exige acionar “Mostrar valores” a cada retorno para consultar os montantes. |

### Decisão aprovada · [ADR-280](../adr/ADR-280.md)

**Opção B.** A cada restauração de uma janela minimizada, restabelecer a privacidade antes de exibir ou anunciar os valores. Alternar o foco entre janelas abertas sem minimizar preserva a escolha. Em ambos os casos, exigir nova autenticação se a sessão tiver expirado.

## ARQ-11.46 — Como preparar os clientes para internacionalização na V1.0?

A [L08](GAPS.md) trata de idioma e formatação regional. Para o desktop e o portal administrativo, as duas opções propõem lançar a interface em português brasileiro. Como organizar os textos e formatos?

| Opção | Abordagem | Consequência |
|---|---|---|
| A · Formatos fixos na interface | Escrever textos e definir os formatos brasileiros diretamente nas telas. | Reduz o trabalho inicial, mas exige revisar cada tela para incluir novos idiomas ou alterar formatos. |
| B · Textos e formatos centralizados | Usar um catálogo de mensagens em português brasileiro e funções compartilhadas para apresentar datas, números e moedas. | Facilita manter os clientes consistentes, mas exige organizar as mensagens e testar a formatação desde o início. |

### Decisão aprovada · [ADR-281](../adr/ADR-281.md)

**Opção B.** Disponibilizar apenas português brasileiro na V1.0. Centralizar textos, mensagens de erro e rótulos acessíveis no catálogo. Compartilhar a formatação de datas, números, moedas e criptoativos entre desktop e portal. Separar idioma, formato regional e moeda da operação. A apresentação deve respeitar a precisão e a moeda de origem, sem conversão cambial ou alteração dos [valores históricos](../adr/ADR-037.md). Outros idiomas ficam para versões futuras.

## ARQ-11.47 — Como escolher o formato regional na V1.0?

Uma pessoa usa o MyFinance em português brasileiro e trabalha com planilhas no formato dos Estados Unidos. Como apresentar datas e números no desktop e no portal? Nas duas opções, o [idioma da interface](../adr/ADR-281.md) continua em português brasileiro.

| Opção | Apresentação | Consequência |
|---|---|---|
| A · Formato brasileiro fixo | Usar 27/12/2026 e 1.234,56 em ambos os clientes. | Simplifica a conferência e os testes, mas exige adaptar a leitura ao comparar dados com outras convenções. |
| B · Formato regional selecionável | Começar no formato brasileiro e permitir escolher o formato dos Estados Unidos, com 12/27/2026 e 1,234.56. | Facilita comparar dados com planilhas externas, mas exige prevenir ambiguidades de datas e separadores. |

### Decisão aprovada · [ADR-282](../adr/ADR-282.md)

**Opção B.** Oferecer Brasil e Estados Unidos no desktop e no portal. Mostrar exemplos de data e número antes da escolha. Manter o padrão brasileiro até uma alteração explícita. Limitar a preferência à apresentação, preservando o idioma, as moedas, a precisão decimal, o fuso financeiro e os [formatos de exportação](../adr/ADR-206.md). A interpretação de entradas digitadas ou importadas fica para decisão própria.

## ARQ-11.48 — Como interpretar números digitados ou colados com separadores ambíguos?

O usuário cola `1.234` em um campo de quantidade de BTC. No formato brasileiro, isso representa 1 234 BTC. No formato dos Estados Unidos, representa um inteiro e 234 milésimos de BTC. As duas leituras podem respeitar a [escala do ativo](../adr/ADR-051.md).

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Usar o formato escolhido | Interpretar conforme o [formato regional ativo](../adr/ADR-282.md), indicar a convenção e rejeitar entradas incompatíveis. | Agiliza o preenchimento, mas um valor colado de outra região pode ser válido e ter significado diferente. |
| B · Esclarecer ambiguidades | Se as duas convenções produzirem valores válidos e diferentes, exibir ambas as leituras e exigir uma escolha antes de salvar. | Evita assumir uma quantidade incorreta, mas adiciona uma ação em entradas ambíguas. |

### Decisão aprovada · [ADR-283](../adr/ADR-283.md)

**Opção B.** Se houver duas interpretações válidas e diferentes, mostrar as duas leituras na convenção de exibição do usuário, com a unidade e sem pré-seleção. Manter a gravação bloqueada até a escolha. Rejeitar entradas inválidas nos dois formatos e preservar a [validação decimal no servidor](../adr/ADR-037.md). A decisão trata de números digitados ou colados em campos individuais. Datas e importação de arquivos ficam para decisões próprias.

## ARQ-11.49 — Como interpretar datas ambíguas digitadas ou coladas?

O usuário cola `03/04/2026` no vencimento de uma conta. A data pode representar 3 de abril ou 4 de março. Como tratar o caso em um campo individual?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Usar a região escolhida | Interpretar a data conforme o [formato regional ativo](../adr/ADR-282.md) e mostrar o mês por extenso. | Agiliza o preenchimento, mas uma data copiada de outra região pode gerar um vencimento incorreto. |
| B · Pedir escolha quando houver dúvida | Se as duas convenções resultarem em datas válidas distintas, exibir ambas com o mês por extenso, sem pré-seleção. | Evita trocar dia e mês silenciosamente, mas exige uma escolha adicional em datas ambíguas. |

### Decisão aprovada · [ADR-284](../adr/ADR-284.md)

**Opção B.** Quando houver duas datas válidas distintas, mostrar ambas com o mês por extenso, sem pré-seleção. Bloquear o salvamento até a escolha. Aceitar sem pergunta extra uma data inequívoca ou selecionada no calendário. Rejeitar datas impossíveis e validar a [data civil no servidor](../adr/ADR-048.md), sem deslocá-la por fuso horário. A importação de arquivos fica para decisão separada.

## ARQ-11.50 — Como interpretar formatos regionais em importações CSV e XLSX?

Uma planilha contém datas brasileiras como `27/12/2026` e valores em texto como `1,234.56`. Como definir a convenção de origem na [pré-visualização da importação](../features/FEATURE-17.md)?

A questão abrange campos textuais de datas e números. Preservar células já identificadas como datas ou números no XLSX. Em ambas as opções, validar no servidor e impedir a efetivação de registros com interpretação pendente.

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Uma região por arquivo | Escolher Brasil ou Estados Unidos para todas as colunas de texto. | Simplifica a configuração, mas arquivos mistos podem exigir ajustes antes de importar. |
| B · Padrão do arquivo com ajustes por coluna | Sugerir uma região para o arquivo e permitir escolher outra para cada coluna de datas ou números. | Permite importar planilhas mistas, mas exige conferir as interpretações na prévia. |

### Decisão aprovada · [ADR-285](../adr/ADR-285.md)

**Opção B.** Sugerir automaticamente o formato de origem do arquivo e permitir ajustes por coluna textual de datas ou números. Mostrar exemplos lado a lado com o texto original e a interpretação proposta. Exigir escolha explícita quando a convenção estiver ambígua. Sinalizar linhas incompatíveis sem alternar automaticamente a convenção entre linhas. Preservar a [precisão decimal](../adr/ADR-037.md) e a [data civil](../adr/ADR-048.md). A configuração da importação não altera a preferência regional da interface.

## ARQ-11.51 — Como reutilizar formatos regionais nos modelos de importação?

O usuário importa todo mês uma planilha da mesma corretora, com datas brasileiras e valores no formato dos Estados Unidos. Ao salvar um [modelo de importação](../features/FEATURE-17.md), quais configurações poderá reaproveitar?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Salvar apenas o mapeamento | Reutilizar a associação das colunas e sugerir os formatos novamente em cada arquivo. | Evita depender de uma configuração regional antiga, mas repete a conferência dos formatos. |
| B · Salvar também os formatos | Guardar o padrão de origem e os ajustes por coluna no modelo. Revalidar a compatibilidade com cada arquivo antes de reutilizá-los. | Reduz o trabalho repetitivo, mas exige detectar mudanças no layout ou nas convenções da origem. |

### Decisão aprovada · [ADR-286](../adr/ADR-286.md)

**Opção B.** Salvar o mapeamento, o formato regional padrão e os ajustes por coluna, sem copiar os dados de exemplo. Revalidar a estrutura e os formatos a cada arquivo. Identificar na [prévia](../adr/ADR-285.md) os formatos recuperados do modelo. Se houver incompatibilidade ou ambiguidade pendente, pedir revisão antes de efetivar os registros afetados. Não alterar silenciosamente o modelo nem a [versão aceita de uma rotina automática](../adr/ADR-180.md).

## ARQ-11.52 — Como guardar correções feitas na prévia de uma importação?

Uma corretora muda o formato da coluna de preços. O usuário corrige a interpretação na [prévia do arquivo atual](../adr/ADR-285.md), mas ainda não sabe se a mudança será permanente. Como aproveitar a correção nas próximas importações?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Corrigir somente o arquivo | Aplicar a correção ao lote atual. Para reutilizá-la, editar o modelo separadamente. | Evita mudanças acidentais, mas exige repetir a configuração se a alteração for permanente. |
| B · Oferecer uma nova versão | Aplicar a correção ao arquivo atual por padrão e oferecer “Salvar como nova versão do modelo”. | Evita repetir a configuração e preserva a versão anterior, mas exige distinguir as versões na próxima importação. |

### Decisão aprovada · [ADR-287](../adr/ADR-287.md)

**Opção B.** Aplicar as correções somente ao arquivo atual por padrão. Oferecer “Salvar como nova versão do modelo” mediante escolha explícita, preservando a versão anterior. Mostrar as diferenças de configuração antes de salvar a nova versão, sem copiar dados financeiros. Manter a [revalidação por arquivo](../adr/ADR-286.md). Criar uma versão não importa o lote nem substitui a [configuração aceita de uma rotina automática](../adr/ADR-180.md).

## ARQ-11.53 — Como escolher a versão do modelo na próxima importação manual?

Uma corretora mudou a posição das colunas em dezembro. O usuário [salvou uma segunda versão do modelo](../adr/ADR-287.md) e agora quer importar uma planilha de novembro, ainda no formato antigo.

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Seleção manual | Listar as versões e pedir que o usuário escolha uma antes de validar a prévia. | Mantém o controle direto, mas exige reconhecer o formato de arquivos antigos. |
| B · Sugestão por compatibilidade | Comparar o arquivo com as versões autorizadas e sugerir uma quando houver uma única compatível. | Facilita importar arquivos antigos, mas exige tratar empates e incompatibilidades. |

### Decisão aprovada · [ADR-288](../adr/ADR-288.md)

**Opção B.** Comparar as versões autorizadas pela estrutura do arquivo, nomes e posições das colunas, tipos de dados e formatos regionais. Se houver uma única compatível, sugerir a versão e justificar na prévia. Se várias versões forem compatíveis, mostrar as diferenças e pedir uma escolha sem pré-seleção. Se nenhuma servir, oferecer ajuste manual. Manter a [validação por arquivo](../adr/ADR-286.md) e a confirmação do lote. A sugestão não altera rotinas automáticas.

## ARQ-11.54 — Como tratar linhas pendentes em uma importação manual?

Após a [validação dos formatos](../adr/ADR-285.md) de um CSV com 100 lançamentos, três linhas apresentam datas ou números incompatíveis. As outras 97 são válidas e independentes. Como prosseguir?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Aguardar a correção do lote | Exigir a resolução das três pendências antes de confirmar o lote. | Facilita a conferência integral, mas atrasa a importação dos registros válidos. |
| B · Permitir importação parcial explícita | Oferecer a escolha entre corrigir tudo primeiro ou confirmar somente os registros válidos e independentes. | Permite avançar, mas exige destacar que o resultado está incompleto e evitar duplicações na retomada. |

### Decisão aprovada · [ADR-289](../adr/ADR-289.md)

**Opção B.** Mostrar as contagens, as linhas e os motivos das pendências na prévia. Permitir corrigir antes de importar, importar apenas registros válidos e independentes ou cancelar. Exigir confirmação explícita para importar parcialmente. Bloquear também registros dependentes das linhas pendentes. Identificar o lote como parcial e permitir revisar o restante com [controle de duplicidade](../adr/ADR-044.md). Se não for possível garantir a independência, aguardar a correção antes de efetivar o grupo afetado.

Na [UX-06](../ux/06-revisao-importacao.md), abrir a revisão de CSV e XLSX com pendências agrupadas por motivo principal. Contar cada linha uma vez, exibir todos os motivos no detalhe e permitir consultar a ordem original. Filtrar a lista preserva os totais e o escopo da confirmação.

## ARQ-11.55 — Como corrigir linhas pendentes de uma importação manual?

O usuário volta ao [lote parcialmente importado](../adr/ADR-289.md) para corrigir duas datas e um valor. Como resolver as pendências sem repetir os lançamentos já efetivados?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Corrigir no arquivo | Solicitar uma nova versão do arquivo e conferir a correspondência com as linhas pendentes. | Centraliza a correção na origem, mas exige editar e reenviar o arquivo mesmo para um único erro. |
| B · Permitir também a correção no aplicativo | Exibir a linha original, o motivo e os campos corrigíveis. Manter a alternativa de enviar um arquivo corrigido. | Agiliza ajustes pontuais, mas exige registrar as diferenças e preservar a origem para conferência. |

### Decisão aprovada · [ADR-290](../adr/ADR-290.md)

**Opção B.** Permitir a correção individual no aplicativo ou o reenvio do arquivo. Mostrar o original e a correção lado a lado, preservar a origem e registrar a autoria. Atualizar o progresso do lote original sem duplicar lançamentos. Aplicar as regras de [números](../adr/ADR-283.md) e [datas](../adr/ADR-284.md) ambíguos. Revalidar no servidor as linhas corrigidas e suas dependências. Exigir confirmação antes da efetivação. Se a correspondência de uma linha reenviada for incerta, solicitar revisão em vez de vinculá-la automaticamente.

## ARQ-11.56 — Como tratar linhas novas no reenvio de um arquivo corrigido?

Ao [reenviar a planilha](../adr/ADR-290.md) para corrigir três pendências do lote de 100 linhas, o usuário inclui cinco lançamentos novos. Como aproveitar essas linhas sem misturá-las com a correção?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Solicitar outra importação | Informar que cinco linhas ficaram fora da correção e orientar o usuário a importá-las separadamente. | Simplifica a retomada, mas exige preparar e enviar outro arquivo. |
| B · Oferecer um novo lote | Separar as cinco linhas identificadas como novas e oferecer uma prévia independente, com confirmação própria. | Evita outro envio, mas exige distinguir linhas novas de correspondências incertas e registros já efetivados. |

### Decisão aprovada · [ADR-291](../adr/ADR-291.md)

**Opção B.** Aproveitar o arquivo reenviado para oferecer uma prévia das linhas novas em lote independente, com confirmação própria. Preservar as 100 linhas do lote original e permitir concluir as correções independentemente do novo lote. Exigir revisão das correspondências incertas antes de classificá-las. Aplicar a [validação e o controle de duplicidade](../adr/ADR-044.md) ao novo lote sem importar automaticamente nenhuma linha adicional.

## ARQ-11.57 — Como apresentar divergências em registros já efetivados no reenvio?

Um lançamento já contabilizado de R$ 150,00 aparece no arquivo reenviado com o mesmo identificador de origem e o valor de R$ 180,00. A correspondência é segura. Como orientar o usuário?

Em ambas as opções, preservar o histórico e excluir a linha do [lote de novos registros](../adr/ADR-291.md). Uma correção financeira exige revisão explícita e segue as [regras de reversão vinculada](../adr/ADR-024.md).

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Sinalizar no resumo | Informar a divergência e orientar o usuário a localizar o lançamento no histórico. | Simplifica a prévia, mas exige localizar o registro e comparar os dados manualmente. |
| B · Comparar e encaminhar para revisão | Mostrar os campos divergentes lado a lado e oferecer acesso à revisão do lançamento autorizado. | Facilita a conferência, mas exige separar a correção financeira das confirmações da importação. |

### Decisão aprovada · [ADR-292](../adr/ADR-292.md)

**Opção B.** Comparar lado a lado os campos divergentes do registro atual e do arquivo recebido. Exigir confirmação da correção separada da importação. Permitir manter o registro atual ou abrir a revisão, com revalidação das permissões. Abrir a revisão não efetiva correções. Se a identidade da linha for incerta, resolver a [correspondência](../adr/ADR-290.md) antes de oferecer a comparação.

## ARQ-11.58 — Como apresentar uma divergência já revisada em outro reenvio?

O usuário escolheu [manter o registro atual](../adr/ADR-292.md) de R$ 150,00. Ao reenviar a planilha para corrigir outra linha, a mesma despesa aparece novamente com R$ 180,00. Como evitar trabalho repetido sem ocultar mudanças?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Revisar a cada reenvio | Apresentar a divergência novamente como pendente. | Simplifica o controle, mas exige repetir uma escolha mesmo quando os dados são idênticos. |
| B · Identificar como já revisada | No mesmo lote, mostrar a decisão anterior e permitir reabrir a revisão quando a origem, a versão do lançamento e os dados comparados permanecerem iguais. | Evita repetir a escolha, mas exige detectar mudanças nos dois lados da comparação. |

### Decisão aprovada · [ADR-293](../adr/ADR-293.md)

**Opção B.** Mostrar “Já revisada” e oferecer “Reabrir revisão” no resumo. Reutilizar a decisão explícita de manter o registro apenas para o mesmo usuário autorizado no mesmo workspace e lote, com origem e identidade confirmadas. Se mudar a versão do lançamento, a interpretação dos dados ou o conteúdo recebido, solicitar nova revisão. Se a identidade da linha estiver incerta, [verificar a correspondência](../adr/ADR-290.md). Revalidar as permissões e nunca aplicar uma correção automaticamente.

## ARQ-11.59 — Como verificar se há uma nova versão do desktop?

A [L10](GAPS.md) abrange distribuição, atualização e recuperação do aplicativo Electron. Como avisar o usuário de que há uma nova versão disponível na V1.0?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Consulta manual | Disponibilizar “Verificar atualizações” nas configurações. | Reduz as consultas em segundo plano, mas depende de o usuário lembrar de procurar novas versões. |
| B · Consulta automática e manual | Verificar em segundo plano ao iniciar e periodicamente durante o uso. Manter a ação manual. | Facilita descobrir novas versões, mas exige limitar a frequência e tratar falhas de conexão. |

### Decisão aprovada · [ADR-294](../adr/ADR-294.md)

**Opção B.** Verificar em segundo plano ao iniciar e periodicamente durante o uso, com frequência controlada. Manter “Verificar atualizações” nas configurações. Preservar o trabalho em andamento e exibir um aviso discreto com a versão disponível e acesso às notas da versão. Distinguir falha na consulta de confirmação de que o aplicativo está atualizado. A verificação não inicia o download, a instalação ou o reinício. Definir esses comportamentos separadamente e coordenar a infraestrutura de distribuição e recuperação com a ARQ-12.

## ARQ-11.60 — Como iniciar o download de uma atualização do desktop?

A [verificação de atualizações](../adr/ADR-294.md) encontrou uma nova versão. O usuário pode estar em uma conexão com franquia de dados. Como decidir quando baixar o pacote?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Sempre manual | Exigir “Baixar atualização” para cada nova versão. | Dá controle sobre cada transferência, mas exige uma ação a cada versão. |
| B · Automação opcional | Começar com download manual e permitir ativar “Baixar atualizações automaticamente” neste dispositivo. | Poupa ações recorrentes, mas pode consumir dados e espaço em disco sem novo aviso prévio após a ativação. |

### Decisão aprovada · [ADR-295](../adr/ADR-295.md)

**Opção B.** Manter o download manual e oferecer automação por dispositivo, desativada por padrão e independente da verificação de disponibilidade. Baixar em segundo plano sem interromper o trabalho. Mostrar o tamanho do pacote quando conhecido, o progresso e a opção de cancelar a transferência. A conclusão do download não autoriza instalar ou reiniciar. Ver instalação na ARQ-11.61 e recuperação na ARQ-11.64.

## ARQ-11.61 — Quando instalar uma atualização opcional do desktop?

O [download](../adr/ADR-295.md) terminou enquanto o usuário revisava uma importação. Como permitir que ele escolha o momento de instalar a versão já baixada e validada?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Instalar agora ou adiar | Oferecer “Instalar e reiniciar agora” e “Lembrar depois”. | Simplifica a escolha, mas exige voltar ao aviso para instalar após terminar o trabalho. |
| B · Permitir também a instalação ao encerrar | Acrescentar “Instalar ao encerrar” para a versão escolhida, com opção de desfazer o agendamento. | Permite concluir o trabalho no próprio ritmo, mas exige distinguir o encerramento efetivo do fechamento da janela. |

### Decisão aprovada · [ADR-296](../adr/ADR-296.md)

**Opção B.** Oferecer “Instalar e reiniciar agora”, “Instalar ao encerrar” e “Lembrar depois”. Permitir cancelar o agendamento da versão escolhida. Antes de interromper a sessão de trabalho, tratar alterações não salvas e operações em andamento. Ao escolher “Instalar ao encerrar”, aguardar o encerramento efetivo do aplicativo. Minimizar ou [fechar a janela mantendo o processo ativo](../adr/ADR-278.md) não dispara a instalação. A ARQ-11.63 define as atualizações obrigatórias. A ARQ-11.64 define a recuperação assistida.

## ARQ-11.62 — Como tratar pendências antes da instalação no desktop?

Uma importação pode depender de um arquivo local ou já estar sob responsabilidade do servidor. Como orientar o usuário quando a instalação puder interromper o trabalho?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Aviso simples | Informar que há pendências locais e pedir que o usuário volte após resolvê-las. | Simplifica a interface, mas exige localizar cada pendência. |
| B · Revisão guiada | Listar os itens que impedem a saída e oferecer acesso direto a cada um. Conferir novamente antes de prosseguir. | Facilita a resolução, mas exige acompanhar o estado de cada operação. |

### Decisão aprovada · [ADR-297](../adr/ADR-297.md)

**Opção B.** Apresentar cada pendência com acesso direto à resolução. Proteger formulários e transferências locais e repetir a verificação antes de prosseguir. Uma tarefa já confirmada pelo servidor que possa continuar sem o cliente não bloqueia a instalação. Em caso de dúvida, consultar o estado sem reenviar a operação. A instalação não autoriza salvar, descartar alterações ou [cancelar tarefas](../adr/ADR-154.md) automaticamente.

## ARQ-11.63 — Quando exigir uma atualização obrigatória do desktop?

Como tratar uma versão que perderá suporte enquanto o usuário ainda trabalha no aplicativo?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Bloqueio imediato | Bloquear novas operações assim que a atualização for marcada como obrigatória. | Simplifica a regra, mas pode interromper o trabalho mesmo quando a versão ainda é compatível. |
| B · Prazo conforme o risco | Informar o motivo e o prazo enquanto a versão puder operar com segurança. Bloquear novas operações ao vencer o prazo ou imediatamente em caso de risco crítico ou incompatibilidade. | Permite planejar a instalação e exige critérios de bloqueio definidos no servidor. |

### Decisão aprovada · [ADR-298](../adr/ADR-298.md)

**Opção B.** O servidor aplica a versão mínima ao vencer o prazo ou imediatamente em caso de risco crítico ou incompatibilidade. Informar o motivo e o prazo restante. Manter acessíveis a atualização e a [revisão das pendências](../adr/ADR-297.md), respeitando as restrições de acesso. Preservar o trabalho local sem forçar reinício. Detalhar os critérios de distribuição e recuperação com a ARQ-12.

## ARQ-11.64 — Como recuperar o desktop após uma falha de atualização?

Uma instalação falhou e o aplicativo não abre. Como permitir a recuperação sem liberar operações em uma [versão bloqueada](../adr/ADR-298.md)?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Recuperação manual | Orientar o usuário a baixar e reinstalar uma versão permitida. | Simplifica a distribuição, mas exige intervenção manual mesmo em falhas recuperáveis. |
| B · Recuperação assistida | Oferecer nova tentativa e, quando viável, restaurar a versão anterior validada, compatível com os dados locais e ainda permitida. Manter a reinstalação manual como alternativa. | Reduz a dependência de suporte, mas exige verificar compatibilidade e testar a recuperação mesmo quando o aplicativo não abre. |

### Decisão aprovada · [ADR-299](../adr/ADR-299.md)

**Opção B.** Detectar instalações incompletas e oferecer nova tentativa mesmo quando o aplicativo não abrir. Preservar dados e configurações locais e evitar tentativas em ciclo. Restaurar apenas uma versão anterior validada, compatível e permitida. Se a versão anterior estiver bloqueada ou sua compatibilidade for incerta, orientar a reinstalação de uma versão permitida. Detalhar o mecanismo de recuperação na ARQ-12.

## ARQ-11.65 — Como orientar a escolha do instalador do desktop?

Tanto na primeira instalação quanto na [reinstalação manual](../adr/ADR-299.md), como ajudar o usuário a obter o pacote correto na página oficial de downloads?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Lista manual | Listar os instaladores por sistema operacional e arquitetura do processador. | Simplifica a página, mas exige que o usuário identifique a configuração do computador. |
| B · Sugestão com escolha manual | Destacar o pacote recomendado quando houver informação suficiente e manter todos os instaladores disponíveis para seleção manual. | Facilita a escolha, mas exige tratar detecções incertas e downloads para outro computador. |

### Decisão aprovada · [ADR-300](../adr/ADR-300.md)

**Opção B.** Sugerir o instalador quando a identificação for confiável e manter a escolha manual para qualquer computador de destino. Mostrar sistema, arquitetura, versão, tamanho e acesso às notas da versão antes de baixar. Se houver dúvida, apresentar as opções com instruções para identificar o computador de destino. Iniciar o download somente por ação do usuário.

## ARQ-11.66 — Quais sistemas e arquiteturas receberão instaladores na V1.0?

O [ADR-277](../adr/ADR-277.md) contempla notificações nativas em Windows, macOS e Linux. Quais pacotes devem integrar a [página de downloads](../adr/ADR-300.md) no lançamento?

| Opção | Instaladores propostos | Consequência |
|---|---|---|
| A · Quatro combinações | Windows x64, macOS Intel e Apple Silicon, Linux x64. | Reduz o conjunto de testes, mas adia o instalador nativo para Windows ARM64. |
| B · Cinco combinações | As quatro da opção A e Windows ARM64. | Amplia a cobertura nativa e exige validar mais um pacote em cada lançamento. |

### Decisão aprovada · [ADR-301](../adr/ADR-301.md)

**Opção B.** Incluir Windows x64 e ARM64, macOS Intel e Apple Silicon e Linux x64 na V1.0. Para cada combinação, testar instalação, desinstalação, compatibilidade dos componentes, notificações, atualização e recuperação antes da publicação. Detalhar versões mínimas dos sistemas, distribuições Linux e infraestrutura de publicação separadamente.

## ARQ-11.67 — Como manter a lista de versões dos sistemas operacionais suportadas?

Para as [cinco combinações aprovadas](../adr/ADR-301.md), como comunicar quais versões dos sistemas são compatíveis com cada lançamento do desktop?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Requisitos fixos na V1.0 | Definir os requisitos no lançamento e mantê-los durante toda a V1.0. | Facilita o planejamento do usuário, mas pode limitar a atualização dos componentes. |
| B · Compatibilidade por lançamento | Publicar as versões validadas por sistema e arquitetura a cada lançamento, com aviso prévio de retirada de suporte. | Permite acompanhar mudanças de compatibilidade e exige manter os testes e a documentação em dia. |

### Decisão aprovada · [ADR-302](../adr/ADR-302.md)

**Opção B.** Publicar os requisitos na página de downloads e preservar o histórico por lançamento. Avisar e orientar os usuários afetados antes de retirar o suporte. Conferir a compatibilidade antes de oferecer atualizações e impedir a instalação de pacotes incompatíveis. Definir as versões mínimas e distribuições Linux após validar os componentes. A [versão mínima do aplicativo](../adr/ADR-298.md) continua sob controle do servidor.

## ARQ-11.68 — Como avisar sobre o fim de suporte a uma versão do sistema operacional?

A [matriz de compatibilidade](../adr/ADR-302.md) prevê a retirada de suporte a uma versão do sistema. Como garantir que o usuário afetado tenha tempo para se preparar?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Aviso único | Exibir um aviso antecipado e manter os detalhes nas configurações. | Reduz interrupções, mas o usuário pode esquecer a data. |
| B · Avisos por etapas | Exibir o aviso inicial, um lembrete próximo da data e a situação atualizada após o encerramento. | Ajuda no planejamento, mas exige limitar repetições. |

### Decisão aprovada · [ADR-303](../adr/ADR-303.md)

**Opção B.** Comunicar a mudança por etapas, com aviso inicial, lembretes e atualização da situação após o encerramento. Mostrar no aplicativo a configuração afetada, a data e as alternativas de migração. Permitir dispensar cada aviso e consultar os detalhes nas configurações. O fim de suporte ao sistema operacional, por si só, não altera a [versão mínima do aplicativo](../adr/ADR-298.md).

## ARQ-11.69 — Como distribuir atualizações opcionais do desktop?

Uma nova versão passou pelas verificações de compatibilidade. Como oferecê-la pelo [atualizador](../adr/ADR-294.md) se ainda houver risco de falha em condições específicas de uso?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Liberação simultânea | Oferecer a versão a todas as instalações compatíveis de uma vez. | Simplifica a distribuição, mas uma falha pode atingir todos os usuários antes da suspensão. |
| B · Liberação gradual | Oferecer a versão a grupos de instalações compatíveis, ampliando ou pausando a oferta conforme os resultados. | Limita o impacto de falhas, mas exige acompanhar cada etapa e pode atrasar o acesso para parte dos usuários. |

### Decisão aprovada · [ADR-304](../adr/ADR-304.md)

**Opção B.** Distribuir atualizações opcionais por etapas no aplicativo. Acompanhar falhas de instalação e inicialização por sistema e arquitetura. Permitir pausar a expansão ou retirar uma versão problemática da oferta. Preservar a escolha de [quando instalar](../adr/ADR-296.md) e manter as [atualizações obrigatórias](../adr/ADR-298.md) sob a política de risco. Detalhar critérios de expansão e pausa na ARQ-12.

## ARQ-11.70 — Como tratar uma atualização retirada após o download?

O usuário escolheu [instalar ao encerrar](../adr/ADR-296.md), mas a versão foi [retirada da oferta](../adr/ADR-304.md) enquanto ele trabalhava. Como lidar com o pacote local se o aplicativo estiver sem conexão?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Usar a última consulta | Permitir instalar se a última consulta indicava que o pacote estava liberado. | Permite instalar sem conexão, mas uma retirada recente pode passar despercebida. |
| B · Confirmar antes de instalar | Consultar a situação da versão antes da instalação imediata ou agendada. Se a consulta falhar, adiar a instalação e permitir encerrar o aplicativo. | Reduz o risco de instalar uma versão retirada, mas exige conexão para confirmar a liberação. |

### Decisão aprovada · [ADR-305](../adr/ADR-305.md)

**Opção B.** Exigir nova confirmação do servidor antes de cada instalação imediata ou agendada. Se a retirada for confirmada, impedir a instalação do pacote, cancelar seu agendamento e informar o usuário. Uma falha de consulta apenas adia a instalação. Preservar a possibilidade de encerrar o aplicativo. Uma pausa na expansão para novos grupos mantém a oferta aos grupos já incluídos.

## ARQ-11.71 — Como orientar quem já instalou uma versão retirada?

A [retirada da oferta](../adr/ADR-304.md) ocorreu depois da instalação. A versão ainda é permitida pelo servidor. Como comunicar o problema aos usuários afetados?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Aviso nas configurações | Mostrar a situação e as orientações na área de atualizações. | Evita interrupções, mas o usuário pode demorar a consultar essa área. |
| B · Aviso no aplicativo e nas configurações | Exibir um aviso aos usuários afetados com o impacto conhecido, a orientação disponível e acesso à correção quando liberada. Manter os detalhes nas configurações. | Antecipar a orientação exige identificar as instalações afetadas e evitar avisos repetitivos. |

### Decisão aprovada · [ADR-306](../adr/ADR-306.md)

**Opção B.** Avisar os usuários afetados no aplicativo e manter detalhes nas configurações. Apresentar os impactos conhecidos, as orientações temporárias e o acesso à correção quando liberada. Preservar o trabalho sem reversão automática. Quando ainda não houver correção, informar essa condição. O bloqueio de novas operações continua sujeito à [política de risco](../adr/ADR-298.md).

## ARQ-11.72 — Como solicitar suporte a partir do aviso de versão retirada?

O usuário viu o [aviso](../adr/ADR-306.md) e precisa de ajuda. Como facilitar a abertura de um chamado na [Central de Ajuda e Sugestões](../adr/ADR-235.md)?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Formulário em branco | Abrir o formulário de suporte para o usuário descrever o problema e informar sua configuração. | Simplifica o fluxo, mas pode exigir que o administrador geral peça a versão e o sistema depois. |
| B · Rascunho revisável | Oferecer um rascunho com versão do aplicativo, sistema operacional e arquitetura. Permitir editar ou remover esses dados antes do envio. | Reduz a digitação e exige mostrar claramente quais dados serão enviados. |

### Decisão aprovada · [ADR-307](../adr/ADR-307.md)

**Opção B.** Abrir o rascunho localmente ao escolher “Solicitar suporte”. Permitir editar ou remover a versão do aplicativo, o sistema operacional e a arquitetura. Criar o chamado apenas após envio explícito. Excluir registros de execução, documentos, conversas, avaliações e dados financeiros do preenchimento automático. Preservar as permissões e a separação entre suporte e [feedback administrativo](../adr/ADR-234.md).

## ARQ-11.73 — Como avisar o usuário sobre novas respostas do suporte?

O usuário enviou um chamado e voltou ao trabalho. Como indicar que há uma resposta na [Central de Ajuda e Sugestões](../adr/ADR-235.md)?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Consulta manual | Mostrar as respostas em “Minhas solicitações”. | Simplifica a interface, mas exige que o usuário consulte a lista periodicamente. |
| B · Indicador no aplicativo | Sinalizar respostas não lidas na Central e destacar os chamados correspondentes em “Minhas solicitações”. | Facilita o acompanhamento e exige controlar a leitura por usuário. |

### Decisão aprovada · [ADR-308](../adr/ADR-308.md)

**Opção B.** Usar um indicador discreto na Central e destacar os chamados com respostas não lidas em “Minhas solicitações”, sem expor assunto ou conteúdo fora do chamado. Marcar a resposta como lida quando o autor abrir o chamado e visualizar a resposta. Revalidar a autoria no servidor conforme a [REV-04](REVIEW.md).

## ARQ-11.74 — Como avisar sobre respostas do suporte com o desktop minimizado?

Além do [indicador na Central](../adr/ADR-308.md), devemos oferecer notificações pelo sistema operacional enquanto o aplicativo estiver em execução?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Apenas no aplicativo | Manter o indicador e o destaque em “Minhas solicitações”. | Evita avisos na tela do sistema, mas o usuário só percebe a resposta ao voltar ao aplicativo. |
| B · Notificação nativa opcional | Permitir ativação por usuário e dispositivo, separada dos [alertas financeiros](../adr/ADR-277.md). Exibir uma mensagem genérica. | Avisa mesmo com o aplicativo minimizado, mas pode revelar a existência de uma interação em uma tela compartilhada. |

### Decisão aprovada · [ADR-309](../adr/ADR-309.md)

**Opção B.** Oferecer ativação por usuário e dispositivo, independente dos alertas financeiros. Começar com o canal desativado e respeitar a permissão do sistema. Validar sessão e autoria antes do envio. Exibir “Você tem uma nova resposta no MyFinance.” sem assunto, protocolo ou conteúdo. Ao acionar o aviso, revalidar sessão e autoria no servidor antes de abrir o chamado. Registrar a leitura somente após visualizar a resposta.

## ARQ-11.75 — Como o usuário acompanha uma sugestão de melhoria?

A [Central de Ajuda e Sugestões](../adr/ADR-235.md) já permite acompanhar os próprios envios. Quais informações da triagem pelo administrador geral devem aparecer em “Minhas solicitações”?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Andamento resumido | Mostrar recebimento, análise e conclusão. | Simplifica a triagem, mas deixa dúvidas sobre o destino da sugestão. |
| B · Andamento com resultado | Distinguir recebimento, análise, planejamento, implementação e decisão de não priorizar no momento. Permitir uma breve mensagem do administrador geral ao autor. | Esclarece o resultado e exige manter as etapas atualizadas sem prometer prazos. |

### Decisão aprovada · [ADR-310](../adr/ADR-310.md)

**Opção B.** Oferecer seis estados para a sugestão (Recebida, Em análise, Planejada, Em desenvolvimento, Implementada e Não priorizada). O administrador geral pode explicar a decisão ao autor. Em “Minhas solicitações”, mostrar apenas os próprios envios e as mensagens destinadas ao autor. Manter notas internas e [feedback administrativo](../adr/ADR-234.md) restritos. Indicar que o planejamento pode mudar e que a inclusão no plano não garante data de entrega.

## ARQ-11.76 — Como organizar sugestões semelhantes de usuários diferentes?

Vários usuários propõem a mesma melhoria. Como facilitar a triagem pelo administrador geral preservando o [acompanhamento individual](../adr/ADR-310.md)?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Avaliação individual | Analisar cada sugestão separadamente. | Simplifica o fluxo, mas exige comparar manualmente pedidos recorrentes. |
| B · Agrupamento interno | Permitir ao administrador geral vincular sugestões a um tema e consultar a quantidade de solicitações relacionadas. | Facilita identificar recorrência, mas exige revisar os vínculos para evitar juntar necessidades distintas. |

### Decisão aprovada · [ADR-311](../adr/ADR-311.md)

**Opção B.** Permitir ao administrador geral criar grupos por tema, consultar os originais, agrupar e desagrupar manualmente no portal. Usar a quantidade de solicitações distintas por tema como indicador de demanda. Preservar o protocolo, a situação, as mensagens e o histórico de cada sugestão. Manter os vínculos restritos ao administrador geral, sem expor outros autores ou alterar automaticamente suas solicitações.

## ARQ-11.77 — A IA deve auxiliar na identificação de sugestões semelhantes?

Como apoiar a busca de temas semelhantes preservando a [decisão manual do administrador geral](../adr/ADR-311.md)?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Triagem manual | Manter a comparação de sugestões inteiramente manual na V1.0. | Evita custo de IA nessa etapa, mas exige mais trabalho quando o volume aumenta. |
| B · Recomendações sob demanda | A pedido do administrador geral, sugerir temas existentes e explicar brevemente a semelhança. Exigir confirmação individual para vincular. | Facilita encontrar temas, mas pode gerar falsos positivos e exige limitar os dados e o custo da consulta. |

### Decisão aprovada · [ADR-312](../adr/ADR-312.md)

**Opção B.** A pedido do administrador geral, recomendar temas existentes com justificativa. Permitir confirmar cada vínculo, escolher outro tema ou ignorar a proposta. Usar apenas o título e a descrição necessários da sugestão e os temas autorizados, sem identificar autores nem incluir notas internas, chamados ou feedback. Tratar os textos como dados, sem executar instruções contidas neles. Revalidar no servidor a permissão e o vínculo proposto antes da confirmação. Manter a triagem manual disponível em caso de falha ou orçamento insuficiente, conforme a [ARQ-06](ARQ-06-ai.md) e as [REV-04 e REV-05](REVIEW.md).

## ARQ-11.78 — Como atualizar a situação de várias sugestões do mesmo tema?

Uma melhoria foi disponibilizada, mas atende apenas parte das [sugestões agrupadas](../adr/ADR-311.md). Como o administrador geral deve registrar o resultado?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Atualização individual | Alterar a situação de uma sugestão por vez. | Facilita a revisão isolada, mas exige repetir a ação para pedidos equivalentes. |
| B · Atualização em lote com revisão | Selecionar as sugestões atendidas, revisar a situação atual e a proposta para cada uma e confirmar o conjunto. | Reduz a repetição, mas exige evitar alterações em solicitações não atendidas ou modificadas após a revisão. |

### Decisão aprovada · [ADR-313](../adr/ADR-313.md)

**Opção B.** Manter a edição individual e oferecer a ação em lote apenas ao administrador geral. Exigir seleção explícita e revisão da situação atual e proposta antes da confirmação. Revalidar cada item no servidor, preservar alterações concorrentes e apresentar resultados e falhas por protocolo. Preservar o [histórico individual](../adr/ADR-310.md). A ação não altera vínculos nem envia mensagens em nome do administrador.

## ARQ-11.79 — Como comunicar uma melhoria aos autores de várias sugestões?

Após [atualizar a situação de várias sugestões](../adr/ADR-313.md), o administrador geral quer explicar aos autores como usar a melhoria. Como evitar que uma mensagem revele dados de outras solicitações?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Mensagens individuais | Redigir e enviar a resposta em cada protocolo. | Facilita personalizar cada resposta, mas exige repetir orientações comuns. |
| B · Mensagem em lote com entrega individual | Selecionar protocolos, revisar o texto comum e confirmar o envio separadamente da atualização de situação. Registrar a mensagem em cada solicitação selecionada. | Reduz a repetição, mas exige conferir a seleção, isolar os destinatários e evitar duplicidades. |

### Decisão aprovada · [ADR-314](../adr/ADR-314.md)

**Opção B.** Manter o envio individual e restringir o lote ao administrador geral. Exigir seleção explícita, prévia do texto e contagem dos protocolos antes de confirmar o envio separadamente da mudança de situação. Registrar cada mensagem no histórico individual. Revalidar cada destino no servidor. Exibir ao autor apenas a mensagem em sua própria solicitação, sem lista de destinatários ou notas internas. Informar ao administrador o resultado por protocolo e permitir repetir apenas os envios pendentes sem duplicar mensagens.

## ARQ-11.80 — Como avisar o autor sobre novidades em suas sugestões?

Uma sugestão [mudou de situação](../adr/ADR-310.md) ou recebeu uma [mensagem do administrador geral](../adr/ADR-314.md). Como facilitar o acompanhamento no desktop?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Consulta manual | Mostrar a situação e as mensagens ao consultar “Minhas solicitações”. | Simplifica a interface, mas o autor pode demorar a perceber uma atualização. |
| B · Indicador na Central | Destacar sugestões com mudanças de situação ou mensagens ainda não vistas, separadamente das [respostas do suporte](../adr/ADR-308.md). | Facilita o acompanhamento e exige controlar quais novidades o autor visualizou. |

### Decisão aprovada · [ADR-315](../adr/ADR-315.md)

**Opção B.** Separar os indicadores de suporte e sugestões e mostrar o total na Central de Ajuda e Sugestões. Contar cada protocolo uma vez enquanto houver novidades não visualizadas. Registrar a leitura somente após a visualização. Preservar o conteúdo das mensagens dentro da solicitação. Revalidar a autoria no servidor e excluir notas internas e mudanças de agrupamento dos avisos.

## ARQ-11.81 — Como avisar sobre novidades nas sugestões com o desktop minimizado?

Além dos [indicadores na Central](../adr/ADR-315.md), devemos oferecer avisos pelo sistema operacional enquanto o aplicativo estiver em execução?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Apenas na Central | Manter os indicadores internos para mudanças de situação e mensagens. | Evita interrupções, mas o autor só percebe as novidades ao voltar ao aplicativo. |
| B · Notificação nativa opcional | Oferecer uma preferência independente das [respostas do suporte](../adr/ADR-309.md) e dos [alertas financeiros](../adr/ADR-277.md). | Avisa o autor com o desktop minimizado, mas pode revelar uma interação em tela compartilhada. |

### Decisão aprovada · [ADR-316](../adr/ADR-316.md)

**Opção B.** Oferecer uma preferência independente, desativada por padrão por usuário e dispositivo. Avisar sobre mudanças de situação e mensagens do administrador geral enquanto o aplicativo estiver em execução, inclusive minimizado ou em segundo plano. Respeitar a permissão do sistema e exibir apenas “Há novidades na sua sugestão no MyFinance.” Revalidar sessão e autoria antes de enviar o aviso e ao abrir a sugestão. Registrar a leitura somente após a visualização.

## ARQ-11.82 — Como tratar avisos consecutivos da mesma solicitação?

Uma [sugestão](../adr/ADR-316.md) muda de situação e recebe uma mensagem logo depois. Um [chamado de suporte](../adr/ADR-309.md) também pode receber várias respostas em sequência. Quantas notificações nativas exibir?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Uma por novidade | Emitir um aviso para cada evento distinto. | Sinaliza cada mudança, mas pode interromper o usuário várias vezes em poucos segundos. |
| B · Agrupar por protocolo | Exibir o primeiro aviso e reunir as novidades seguintes do mesmo protocolo por um intervalo curto. | Reduz interrupções, mas o usuário precisa abrir a solicitação para conferir todas as novidades. |

### Decisão aprovada · [ADR-317](../adr/ADR-317.md)

**Opção B.** Exibir o primeiro aviso nativo autorizado e agrupar, por um intervalo curto, as novidades seguintes da mesma conta, categoria e protocolo. Preservar as preferências do dispositivo, o histórico completo e a [leitura individual das novidades](../adr/ADR-315.md). Manter protocolos diferentes separados e os alertas financeiros fora desse agrupamento. Definir o intervalo na especificação.

## ARQ-11.83 — Como evitar interrupções de suporte e sugestões em horários escolhidos pelo usuário?

Uma pessoa quer receber [avisos de suporte](../adr/ADR-309.md) e [novidades em sugestões](../adr/ADR-316.md) durante o dia, mantendo os alertas financeiros com suas preferências atuais.

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Controles do sistema operacional | Manter os controles por categoria já aprovados e deixar os horários a cargo do sistema. | Simplifica as configurações do aplicativo, mas o controle do sistema pode atingir outros avisos. |
| B · Horário de silêncio opcional | Permitir definir por usuário e dispositivo um período diário sem avisos nativos de suporte e sugestões. | Permite preservar os alertas financeiros e exige tratar períodos que atravessam a meia-noite. |

### Decisão aprovada · [ADR-318](../adr/ADR-318.md)

**Opção A.** Deixar os horários de silêncio a cargo do sistema operacional. Manter as preferências por categoria e os indicadores internos. O silêncio do sistema pode abranger também os [alertas financeiros](../adr/ADR-277.md).

## ARQ-11.84 — Como localizar um chamado ou uma sugestão em “Minhas solicitações”?

O autor quer reencontrar uma solicitação antiga na [Central de Ajuda e Sugestões](../adr/ADR-235.md). Como facilitar a consulta quando ele já tem muitos protocolos?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Lista por atualização | Exibir os envios mais recentemente atualizados primeiro e permitir localizar pelo protocolo. | Simplifica a consulta, mas exige percorrer a lista quando o autor não lembra o protocolo. |
| B · Busca e filtros | Manter a ordenação e a busca por protocolo, acrescentar busca por título ou assunto e filtros por tipo, situação, período e novidades não lidas. | Facilita localizar pedidos antigos, mas exige combinar filtros e tratar resultados vazios. |

### Decisão aprovada · [ADR-319](../adr/ADR-319.md)

**Opção B.** Ordenar pela atualização mais recente. Combinar pesquisa por protocolo, título ou assunto com filtros por tipo, situação, período e novidades não lidas. Consultar apenas solicitações do autor autenticado e validar no servidor a autoria dos resultados e dos totais. Permitir limpar filtros e manter a [leitura das novidades](../adr/ADR-315.md) independente da busca. Preservar o conteúdo das mensagens dentro da solicitação.

## ARQ-11.85 — Qual data usar no filtro de período de “Minhas solicitações”?

Um chamado foi aberto em novembro e recebeu uma resposta em dezembro. Ao [filtrar por dezembro](../adr/ADR-319.md), como distinguir pedidos abertos no mês de pedidos atualizados no mês?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Data de abertura | Aplicar o período sempre à criação da solicitação. | Simplifica o formulário, mas exclui chamados antigos que receberam respostas recentes. |
| B · Data selecionável | Oferecer “Data de abertura” e “Última atualização”, com a segunda opção selecionada por padrão. | Permite as duas consultas e exige indicar claramente a data usada. |

### Decisão aprovada · [ADR-320](../adr/ADR-320.md)

**Opção B.** Permitir escolher “Data de abertura” ou “Última atualização”. Usar por padrão a última atualização visível ao autor, em sintonia com a ordenação da lista. Desconsiderar notas internas e mudanças de agrupamento. Manter a ordenação aprovada independentemente da data escolhida para filtrar.

## ARQ-11.86 — Como navegar por uma lista longa em “Minhas solicitações”?

Mesmo após aplicar os [filtros](../adr/ADR-319.md), o autor pode encontrar muitos protocolos. Como permitir que ele consulte resultados mais antigos?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Anterior e próxima | Substituir os resultados da página atual ao avançar ou voltar. | Limita a quantidade de itens na tela, mas exige voltar de página para comparar solicitações. |
| B · Carregar mais | Acrescentar o próximo conjunto à lista quando o usuário acionar o botão. | Facilita comparar resultados, mas exige preservar a posição e o foco ao ampliar a lista. |

### Decisão aprovada · [ADR-321](../adr/ADR-321.md)

**Opção B.** Usar a [paginação por cursor](ARQ-03-grpc.md) com um botão “Carregar mais” acessível pelo teclado. Preservar filtros, ordenação, posição e foco. Anunciar aos leitores de tela quantos itens foram adicionados, indicar o fim da lista e permitir tentar novamente após falha sem duplicar protocolos. Revalidar a autoria em cada consulta.

## ARQ-11.87 — Como apresentar novidades durante a consulta de solicitações?

O usuário está lendo resultados antigos em uma [lista já ampliada](../adr/ADR-321.md). Uma resposta do suporte levaria um chamado para o topo. Quando reorganizar a lista?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Reordenar imediatamente | Atualizar a posição dos protocolos assim que chegar uma novidade. | Mantém a lista sempre atualizada, mas pode deslocar o item que o usuário está lendo. |
| B · Avisar e deixar o usuário atualizar | Atualizar os indicadores e oferecer “Ver atualizações” sem deslocar os resultados durante a leitura. | Preserva a posição, mas a ordem exibida pode ficar temporariamente desatualizada. |

### Decisão aprovada · [ADR-322](../adr/ADR-322.md)

**Opção B.** Atualizar imediatamente os [indicadores de novidades](../adr/ADR-315.md) e anunciar “Ver atualizações” sem deslocar os resultados ou retirar o foco do usuário. Ao acioná-la, reaplicar os filtros e a ordenação, sem marcar mensagens como lidas. Aplicar imediatamente eventuais restrições de acesso.

## ARQ-11.88 — Como abrir os detalhes de uma solicitação no desktop?

O autor está consultando uma [lista filtrada](../adr/ADR-319.md) e quer ler o histórico de um chamado ou de uma sugestão. Como facilitar a consulta e o retorno à lista?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Tela dedicada | Abrir a solicitação em uma tela própria e restaurar a lista ao voltar. | Oferece mais espaço para o histórico, mas exige alternar entre telas. |
| B · Painel lateral expansível | Abrir os detalhes ao lado da lista e permitir expandir para a tela inteira. | Facilita consultar vários protocolos, mas exige cuidar do foco e das janelas estreitas. |

### Decisão aprovada · [ADR-323](../adr/ADR-323.md)

**Opção B.** Abrir um painel lateral expansível com navegação entre solicitações, acessível por teclado e leitores de tela. Mostrar protocolo, tipo, situação, histórico e campo de resposta quando permitido. Usar a tela inteira quando faltar espaço. Ao fechar, preservar filtros e posição e devolver o foco ao protocolo de origem se ainda estiver disponível. Revalidar a autoria antes de exibir os detalhes e registrar apenas a [leitura das novidades visualizadas](../adr/ADR-315.md).

## ARQ-11.89 — Como proteger uma resposta de suporte ainda não enviada?

O autor começa a escrever em um chamado e tenta fechar o [painel](../adr/ADR-323.md) ou consultar outro protocolo. Como evitar a perda do texto ou seu envio ao chamado errado?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Confirmar a saída | Oferecer “Continuar editando” ou “Descartar e sair”. | Simplifica o tratamento do texto, mas exige concluir ou descartar a resposta antes de consultar outro chamado. |
| B · Rascunho temporário por chamado | Manter o texto em memória durante a sessão e restaurá-lo ao voltar ao mesmo protocolo autorizado. Permitir descarte explícito. | Facilita consultar outras solicitações, mas exige isolar os textos e limpá-los ao encerrar a sessão. |

### Decisão aprovada · [ADR-324](../adr/ADR-324.md)

**Opção B.** Guardar o rascunho exclusivamente em memória por sessão, autor e protocolo. Ao voltar ao chamado, restaurar automaticamente após revalidar o acesso. Descartar o texto após envio confirmado, descarte explícito, revogação de acesso ou fim da sessão. Informar que o rascunho não sobrevive ao encerramento do aplicativo. Nunca enviar automaticamente.

## ARQ-11.90 — Como confirmar o envio de uma resposta após falha de conexão?

O autor clicou em “Enviar” e a conexão caiu antes da confirmação. Como distinguir uma mensagem já registrada de um [rascunho](../adr/ADR-324.md) que ainda precisa ser enviado?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Verificação manual | Indicar “Envio não confirmado” e oferecer “Verificar envio” ao reconectar. | Evita consultas automáticas, mas depende da iniciativa do autor. |
| B · Verificação automática | Consultar o resultado do envio original ao reconectar e manter a opção de verificação manual. | Reduz a incerteza e exige limitar as consultas e tratar respostas tardias. |

### Decisão aprovada · [ADR-325](../adr/ADR-325.md)

**Opção B.** Verificar o envio automaticamente ao reconectar, limitar as tentativas e manter a consulta manual disponível. Revalidar sessão e autoria no servidor e consultar a operação original sem reenviar a mensagem. Se o envio for confirmado, atualizar o histórico uma única vez e limpar o rascunho correspondente. Se houver falha confirmada, permitir revisar e reenviar por ação explícita. Enquanto o resultado permanecer incerto, manter a indicação de pendência e evitar duplicidades, conforme as [REV-04 e REV-08](REVIEW.md).

## ARQ-11.91 — Quais situações apresentar nos chamados de suporte?

Na [Central de Ajuda e Sugestões](../adr/ADR-235.md), como indicar ao autor e ao administrador geral quem precisa agir e se o atendimento já terminou?

| Opção | Situações | Consequência |
|---|---|---|
| A · Fluxo simples | Aberto, Em atendimento e Encerrado. | Exige menos atualizações, mas o autor precisa consultar o histórico para saber se há algo a fazer. |
| B · Fluxo detalhado | Aberto, Em atendimento, Aguardando usuário, Aguardando suporte, Resolvido e Encerrado. | Explicita quem deve responder e separa a solução proposta do encerramento. Exige manter os estados coerentes nos dois clientes. |

### Decisão aprovada · [ADR-326](../adr/ADR-326.md)

**Opção B.** Registrar o histórico por protocolo nos dois clientes. Distinguir “Aberto” de “Em atendimento” pelo início da análise. Usar “Aguardando usuário” quando o administrador geral pedir informações e “Aguardando suporte” quando a resposta do autor estiver registrada e depender de retorno do administrador geral. Usar “Resolvido” para uma solução apresentada e “Encerrado” para o fim do atendimento. Manter os [estados das sugestões](../adr/ADR-310.md) independentes. Definir as regras de encerramento e reabertura separadamente.

## ARQ-11.92 — Quando encerrar um chamado resolvido?

O administrador geral apresentou uma solução e o chamado está [Resolvido](../adr/ADR-326.md). Como proceder se o autor não responder?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Confirmação do autor | Manter o chamado resolvido até o autor confirmar a solução. | Evita encerrar sem retorno, mas pode deixar atendimentos pendentes indefinidamente. |
| B · Confirmação ou prazo com aviso | Permitir ao autor confirmar a solução ou informar que o problema persiste. Na ausência de resposta, avisar antes de encerrar automaticamente após um prazo. | Reduz o acúmulo de chamados resolvidos, mas o autor pode precisar de mais tempo para verificar a solução. |

### Decisão aprovada · [ADR-327](../adr/ADR-327.md)

**Opção B.** Encerrar quando o autor confirmar a solução. Somente em “Resolvido”, enviar lembrete prévio e encerrar automaticamente se o prazo vencer sem resposta. Se o autor informar que o problema persiste, cancelar o encerramento previsto e retornar a “Aguardando suporte”. Antes de encerrar, conferir a situação e as respostas registradas no servidor. Distinguir no histórico a confirmação do autor do encerramento por prazo. Definir a duração e as regras de reabertura separadamente.

## ARQ-11.93 — Qual prazo adotar para o encerramento automático?

Quanto tempo o autor terá para testar a solução antes do [encerramento por ausência de resposta](../adr/ADR-327.md)?

| Opção | Prazo a partir da entrada em “Resolvido” | Consequência |
|---|---|---|
| A · Três dias corridos | Enviar lembrete 24 horas antes do encerramento. | Reduz mais cedo a fila de resolvidos, mas um fim de semana pode consumir boa parte do prazo. |
| B · Sete dias corridos | Enviar lembrete 48 horas antes do encerramento. | Dá ao autor uma semana para testar a solução, mas mantém o protocolo em acompanhamento por mais tempo. |

### Decisão aprovada · [ADR-328](../adr/ADR-328.md)

**Opção B.** Contar sete dias corridos a partir da entrada em “Resolvido” e enviar o lembrete 48 horas antes do vencimento. Informar a data e a hora previstas ao apresentar a solução. Cancelar o encerramento se o problema persistir. Se o lembrete atrasar, garantir pelo menos 48 horas após o envio efetivo do aviso. Contar um novo prazo quando o administrador geral apresentar uma nova solução após a retomada do atendimento.

## ARQ-11.94 — Como retomar um chamado após o encerramento?

O autor percebe que o mesmo problema voltou após o [encerramento por confirmação ou prazo](../adr/ADR-327.md). Como permitir que ele retome o atendimento?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Novo chamado vinculado | Abrir outro protocolo com referência ao anterior em todos os casos. | Mantém cada atendimento encerrado, mas divide o histórico mesmo quando o problema volta logo depois. |
| B · Reabertura por prazo limitado | Permitir reabrir o mesmo protocolo por sete dias corridos após o encerramento. Depois, oferecer novo chamado vinculado. | Preserva a conversa para recorrências recentes e exige distinguir cada ciclo no histórico. |

### Decisão aprovada · [ADR-329](../adr/ADR-329.md)

**Opção B.** Permitir ao autor reabrir o mesmo protocolo por sete dias corridos após o encerramento efetivo, automático ou confirmado, informando o motivo. Depois, oferecer novo chamado vinculado para o mesmo problema. Revalidar autoria, prazo e situação no servidor. Preservar o histórico completo, registrar data e motivo da reabertura e devolver o chamado à fila em “Aguardando suporte”. Para outro problema, orientar a abertura de um chamado separado.

## ARQ-11.95 — Como consultar o histórico de chamados vinculados?

Após o [prazo de reabertura](../adr/ADR-329.md), o autor abriu outro chamado sobre o mesmo problema. Como facilitar a consulta ao atendimento anterior sem expor dados a quem não tem acesso?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Referência por protocolo | Mostrar o número do chamado relacionado quando autorizado e exigir pesquisa manual para consultá-lo. | Simplifica a interface, mas exige localizar o atendimento anterior em outra consulta. |
| B · Navegação entre protocolos | Oferecer acesso direto ao chamado anterior e ao posterior quando autorizados, com históricos separados. | Facilita retomar o contexto, mas exige verificar as permissões de cada destino. |

### Decisão aprovada · [ADR-330](../adr/ADR-330.md)

**Opção B.** Permitir navegação nos dois sentidos nos detalhes do aplicativo e do portal apenas a quem puder consultar os dois protocolos. Preservar os históricos individuais. Revalidar o acesso no servidor antes da abertura. Manter as mensagens no chamado de origem, sem cópia automática. Vincular protocolos não amplia as permissões do administrador geral.

## ARQ-11.96 — Como classificar os chamados de suporte na abertura?

Ao [solicitar suporte](../adr/ADR-235.md), como o autor pode ajudar o administrador geral a identificar a área do problema sem precisar conhecer a organização interna do atendimento?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Triagem pelo administrador geral | O autor descreve o problema e o administrador geral define a categoria ao iniciar o atendimento. | Simplifica a abertura, mas exige ler cada descrição para organizar a fila por assunto. |
| B · Categoria opcional | Oferecer categorias em linguagem simples, com “Não sei” e “Outro”. Permitir que o administrador geral ajuste a classificação. | Ajuda a organizar a fila desde a abertura, mas exige tratar escolhas imprecisas. |

### Decisão aprovada · [ADR-331](../adr/ADR-331.md)

**Opção B.** Oferecer uma categoria opcional com “Outro” e “Não sei identificar”. Permitir o envio sem escolher uma categoria e a reclassificação pelo administrador geral. Usar a classificação para filtrar a fila, sem alterar as permissões de atendimento nem o histórico de mensagens. Definir a lista de categorias na especificação.

## ARQ-11.97 — Como identificar o impacto do problema na triagem de chamados?

Dois chamados da mesma [categoria](../adr/ADR-331.md) podem ter impactos diferentes. Um autor tem uma dúvida sobre importação e outro está impedido de concluir a tarefa. Como ajudar o administrador geral a distinguir esses casos?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Avaliação pelo administrador geral | O administrador geral avalia o impacto e define a prioridade pela descrição do chamado. | Simplifica a abertura, mas pode exigir nova mensagem para entender o impedimento. |
| B · Impacto informado pelo autor | Oferecer uma pergunta opcional sobre o que o autor ainda consegue fazer. O administrador geral avalia a resposta e define a prioridade. | Ajuda na triagem inicial, mas a percepção do autor pode exigir revisão. |

### Decisão aprovada · [ADR-332](../adr/ADR-332.md)

**Opção B.** Permitir abrir o chamado sem responder. Distinguir dúvida, dificuldade de uso, impedimento de concluir uma tarefa, impossibilidade de usar o aplicativo e “Não sei identificar”. Destacar o relato na fila e permitir ao administrador geral revisar o impacto. Reservar ao administrador geral a definição da prioridade, sem prometer prazo ou alterar a fila automaticamente pela resposta do autor.

## ARQ-11.98 — Quais níveis de prioridade usar na fila de suporte?

Depois de avaliar o [impacto informado pelo autor](../adr/ADR-332.md), como o administrador geral deve diferenciar um bloqueio individual de uma indisponibilidade generalizada?

| Opção | Níveis | Consequência |
|---|---|---|
| A · Três níveis | Baixa, Normal e Alta. | Simplifica a classificação, mas reúne bloqueios individuais e incidentes de grande alcance no mesmo nível. |
| B · Quatro níveis | Baixa, Normal, Alta e Crítica. | Permite distinguir incidentes graves, mas exige critérios claros para evitar o uso excessivo de “Crítica”. |

### Decisão aprovada · [ADR-333](../adr/ADR-333.md)

**Opção B.** Usar Baixa, Normal, Alta e Crítica. Considerar impacto real, quantidade de usuários afetados, existência de alternativa, gravidade e urgência. Reservar “Crítica” para incidentes graves, como indisponibilidade generalizada ou risco de perda de dados. Manter a decisão com o administrador geral. A prioridade não representa compromisso de prazo.

## ARQ-11.99 — Como escalonar um chamado classificado como crítico?

O administrador geral confirmou a [prioridade Crítica](../adr/ADR-333.md). Como manter esse chamado em destaque?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Escalonamento manual | O administrador geral destaca o caso manualmente no portal. | Permite escolher quais casos destacar, mas exige uma ação adicional. |
| B · Alerta interno automático | Ao confirmar a prioridade Crítica, destacar o chamado na fila e avisar o administrador geral no portal. | Reduz o risco de esquecimento, mas exige evitar alertas duplicados e verificar a autorização. |

### Decisão aprovada · [ADR-334](../adr/ADR-334.md)

**Opção B.** Após a confirmação da prioridade Crítica pelo administrador geral, destacar imediatamente o chamado na fila e alertar o administrador geral no portal. Registrar a data e a hora do escalonamento. Revalidar a permissão sobre o chamado antes de notificar e ao abrir o protocolo. Evitar novos avisos pela repetição da mesma operação, conforme as [REV-04 e REV-08](REVIEW.md). Definir prazos de atendimento separadamente.

## ARQ-11.100 — Como acompanhar o tempo até a primeira resposta do suporte?

A fila já distingue [quatro prioridades](../adr/ADR-333.md). Como ajudar o administrador geral a perceber quando um chamado aguarda a primeira resposta há tempo demais?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Tempo de espera | Exibir o tempo desde a abertura e a prioridade na fila. | Simplifica a operação, mas o administrador geral precisa avaliar quando intervir. |
| B · Metas internas por prioridade | Exibir o tempo de espera e destacar chamados próximos da meta ou acima dela. | Facilita identificar atrasos, mas exige definir metas adequadas à capacidade do administrador geral. |

### Decisão aprovada · [ADR-335](../adr/ADR-335.md)

**Opção A.** Exibir o tempo desde a abertura e a prioridade dos chamados que aguardam a primeira resposta. Deixar a avaliação com o administrador geral, sem metas internas ou indicadores de vencimento. Manter o [escalonamento de chamados críticos](../adr/ADR-334.md) imediato.

## ARQ-11.101 — Como atribuir chamados aos atendentes?

A [fila de suporte](../adr/ADR-235.md) tem chamados sem responsável e um atendente precisará se ausentar. Quem pode assumir ou redistribuir o atendimento?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · O próprio atendente assume | Cada atendente pode assumir um chamado disponível ou devolvê-lo à fila autorizada. | Simplifica a distribuição, mas dificulta a transferência se o responsável estiver ausente. |
| B · Atribuição e transferência pelo administrador geral | Manter a opção de assumir e devolver. Permitir que o administrador geral também atribua ou transfira o chamado entre atendentes autorizados. | Facilita cobrir ausências, mas exige validar cada transferência e registrar as mudanças. |

### Decisão original · [ADR-336](../adr/ADR-336.md)

> Substituída na V1.0 pelo [ADR-345](../adr/ADR-345.md). O texto abaixo é histórico.

**Opção A.** Cada atendente autorizado pode assumir um chamado disponível e devolver um chamado próprio à fila. Validar a disponibilidade e a permissão no servidor. Manter um responsável por vez. O administrador geral não atribui nem transfere chamados a terceiros.

## ARQ-11.102 — Como tratar a perda de acesso do responsável pelo chamado?

Um atendente [assumiu um chamado](../adr/ADR-336.md) e depois perdeu a permissão para atendê-lo. O acesso deve cessar imediatamente. Como manter o atendimento disponível à equipe autorizada?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Retorno automático à fila | Remover a responsabilidade ativa e disponibilizar o chamado em andamento na mesma fila autorizada. | Permite a retomada imediata por outro atendente, mas exige distinguir revogação de uma desconexão temporária. |
| B · Revisão antes do retorno | Remover a responsabilidade ativa e aguardar validação da fila por um responsável autorizado antes de disponibilizar o chamado. | Oferece uma conferência adicional, mas pode atrasar a retomada. |

### Decisão original · [ADR-337](../adr/ADR-337.md)

> Substituída na V1.0 pelo [ADR-345](../adr/ADR-345.md). O texto abaixo é histórico.

**Opção A.** Após revogação confirmada, bloquear imediatamente o acesso do antigo responsável e devolver automaticamente os chamados em andamento afetados à mesma fila autorizada. Preservar o protocolo, a situação, a prioridade e o histórico. Liberar o chamado para outro atendente autorizado assumir voluntariamente, sem escolher um substituto. Uma queda de conexão ou saída da sessão não caracteriza perda de permissão.

## ARQ-11.103 — Como devolver chamados antes de uma ausência planejada?

Um atendente vai sair de férias e precisa [devolver à fila](../adr/ADR-336.md) vários chamados sob sua responsabilidade. Como facilitar essa operação sem transferir chamados diretamente a terceiros?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Devolução individual | Devolver cada chamado separadamente. | Facilita a revisão de cada caso, mas exige repetir a operação em todos os protocolos. |
| B · Devolução individual ou em lote | Permitir ao atendente selecionar seus chamados, revisar a lista e confirmar a devolução em conjunto. | Reduz a repetição, mas exige validar cada protocolo e informar eventuais falhas. |

### Decisão original · [ADR-338](../adr/ADR-338.md)

> Substituída na V1.0 pelo [ADR-345](../adr/ADR-345.md). O texto abaixo é histórico.

**Opção B.** Permitir a devolução individual ou em lote dos próprios chamados. Exigir seleção explícita, revisão e confirmação pelo atendente. Revalidar no servidor a permissão e a responsabilidade atual por protocolo. Preservar situação, prioridade e histórico. Mostrar quais chamados retornaram à fila e quais exigem revisão. Manter a escolha voluntária de quem assumirá cada atendimento.

## ARQ-11.104 — Como registrar orientações para quem retomar um atendimento?

Antes de [devolver um chamado à fila](../adr/ADR-338.md), o atendente quer registrar o que já verificou e quais etapas ainda faltam. Onde o próximo responsável poderá consultar essas informações?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Histórico da conversa | Usar as mensagens trocadas com o autor para retomar o caso. | Simplifica a interface, mas pode levar à repetição de verificações internas. |
| B · Notas internas por chamado | Permitir à equipe autorizada registrar verificações e próximos passos em uma área separada das respostas ao autor. | Facilita a continuidade, mas exige separar os dois tipos de comunicação e restringir o acesso. |

### Decisão original · [ADR-339](../adr/ADR-339.md)

> Ajustada na V1.0 pelo [ADR-345](../adr/ADR-345.md). O texto abaixo é histórico.

**Opção B.** Separar visualmente as notas internas das respostas ao usuário e preservá-las no chamado durante a troca de responsável. Identificar autor, data e hora de cada nota. Exigir permissão sobre o chamado em cada consulta e registro. Manter as notas fora das mensagens, pesquisas e notificações do usuário. Preservar o acesso exclusivo do administrador geral às [notas de sugestões](../adr/ADR-310.md) e ao [feedback administrativo](../adr/ADR-234.md).

## ARQ-11.105 — Como corrigir uma nota interna de suporte?

Um atendente percebe que registrou uma informação incorreta em uma [nota interna](../adr/ADR-339.md). Como indicar a correção sem perder o contexto das decisões anteriores?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Edição com histórico | O autor edita a nota e o portal mantém as versões anteriores para consulta autorizada. | Facilita ler o texto atualizado, mas exige comparar versões para entender uma mudança. |
| B · Correção vinculada | O atendente autorizado registra uma correção vinculada à nota original. O portal destaca a correção e sinaliza a nota corrigida. | Preserva a sequência das decisões, mas pode alongar a leitura quando há várias correções. |

### Decisão original · [ADR-340](../adr/ADR-340.md)

> Ajustada na V1.0 pelo [ADR-345](../adr/ADR-345.md). O texto abaixo é histórico.

**Opção B.** Preservar a nota original, sinalizá-la como corrigida e destacar a correção vinculada com autor, data e hora. Permitir que outro atendente autorizado corrija uma orientação anterior. Manter ambas restritas ao atendimento. Tratar a remoção de conteúdo sensível separadamente das correções comuns.

## ARQ-11.106 — Como tratar conteúdo sensível registrado por engano em uma nota interna?

Uma [nota ou correção](../adr/ADR-340.md) contém uma credencial ou informação financeira desnecessária. Como interromper a exposição sem reproduzir o dado no histórico?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Remoção integral | Ocultar imediatamente o registro sinalizado e, após revisão autorizada, remover todo o texto se a exposição for confirmada. | Simplifica a remoção, mas pode eliminar orientações úteis. |
| B · Remoção seletiva ou integral | Ocultar imediatamente o registro sinalizado. Após revisão autorizada, remover os trechos sensíveis ou o texto inteiro quando não for possível separá-los com segurança. | Pode preservar orientações úteis, mas exige conferir o texto restante antes de liberá-lo. |

### Decisão original · [ADR-341](../adr/ADR-341.md)

> Ajustada na V1.0 pelo [ADR-345](../adr/ADR-345.md). O texto abaixo é histórico.

**Opção B.** Ocultar imediatamente o registro sinalizado. Restringir a revisão a quem tiver permissão específica sobre o chamado. Remover os trechos sensíveis ou todo o texto se não for possível separá-los com segurança. Conferir também as correções vinculadas. Registrar responsável, data, hora e motivo da ação sem copiar o conteúdo sensível. Aplicar a restrição no servidor e manter as demais notas autorizadas disponíveis.

## ARQ-11.107 — Quem pode revisar e remover conteúdo sensível sinalizado?

A [ocultação imediata](../adr/ADR-341.md) já está aprovada. Quem pode receber a permissão específica para consultar e tratar o registro oculto?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Revisão exclusiva | Reservar a revisão ao administrador geral autorizado sobre o chamado. | Limita a exposição, mas a fila depende da disponibilidade do administrador. |
| B · Delegação por chamado | Permitir também revisores com acesso ao chamado e permissão específica concedida pelo administrador geral para aquele protocolo. | Distribui a revisão, mas exige controlar e auditar concessões e revogações. |

### Decisão original · [ADR-342](../adr/ADR-342.md)

> Substituída na V1.0 pelo [ADR-345](../adr/ADR-345.md). O texto abaixo é histórico.

**Opção B.** Permitir que o administrador geral autorizado revise o registro e delegue a revisão a quem já tenha acesso ao chamado. Auditar concessões e revogações por protocolo. Revalidar no servidor o acesso ao chamado e a permissão específica em cada leitura e remoção. Atribuir o chamado a um atendente não concede essa permissão. Manter a [revisão de feedback da IA](../adr/ADR-224.md) exclusiva do administrador geral.

## ARQ-11.108 — Quem pode sinalizar conteúdo sensível em notas internas?

Um atendente encontra uma credencial em uma nota de outro colega. Quem pode iniciar a [ocultação imediata](../adr/ADR-341.md)?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Apenas revisores | Reservar a sinalização a quem já pode revisar o registro. | Reduz ocultações indevidas, mas o texto fica exposto até a intervenção de um revisor. |
| B · Qualquer atendente com acesso à nota | Permitir que o atendente sinalize a nota ou correção e indique o motivo sem repetir o dado. | Interrompe a exposição mais cedo, mas um engano pode ocultar temporariamente uma orientação útil. |

### Decisão original · [ADR-343](../adr/ADR-343.md)

> Ajustada na V1.0 pelo [ADR-345](../adr/ADR-345.md). O texto abaixo é histórico.

**Opção B.** Qualquer atendente com acesso à nota ou correção pode sinalizá-la. Validar o acesso ao registro no servidor, ocultá-lo imediatamente e registrar quem sinalizou e o motivo predefinido sem copiar o texto. A sinalização por si só não concede [permissão para revisar ou remover o conteúdo](../adr/ADR-342.md).

## ARQ-11.109 — Como tratar uma sinalização improcedente?

Um [revisor autorizado](../adr/ADR-342.md) confirma que o código sinalizado é apenas um identificador de exemplo. Quando a equipe poderá consultar a nota novamente?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Segunda revisão | Exigir a confirmação de outro revisor autorizado antes de liberar o registro. | Reduz o risco de reexposição por engano, mas pode bloquear a liberação se houver apenas um revisor disponível. |
| B · Liberação pelo revisor | Permitir que o próprio revisor justifique a decisão e restabeleça a visibilidade do registro. | Recupera a orientação mais cedo, mas uma avaliação incorreta pode expor o dado novamente. |

### Decisão original · [ADR-344](../adr/ADR-344.md)

> Ajustada na V1.0 pelo [ADR-345](../adr/ADR-345.md). O texto abaixo é histórico.

**Opção B.** Permitir que o próprio revisor libere o registro mediante justificativa obrigatória, sem segunda aprovação. Preservar o histórico da sinalização. Revalidar a permissão no servidor e liberar apenas o registro conferido, respeitando os acessos atuais. Manter outras ocorrências pendentes ocultas. Registrar responsável, data, hora e justificativa sem copiar o texto da nota ou correção.

## ARQ-11.110 — Como simplificar o atendimento na V1.0?

A proposta inicial comparava acompanhar sinalizações por chamado ou em uma fila restrita de revisão. O proprietário dispensou a função de revisor e definiu o atendimento direto pelo administrador geral.

### Decisão aprovada · [ADR-345](../adr/ADR-345.md)

**Diretriz do proprietário.** O usuário abre o chamado e acompanha a conversa em “Minhas solicitações”. O administrador geral é o único responsável pelo suporte. Abre o protocolo na lista de chamados e responde, pede informações ou apresenta a solução. Não há etapa de assumir, distribuir, transferir ou devolver chamados. Os alertas críticos destinam-se ao administrador geral.

A [UX-19](../ux/19-suporte.md) abre “Suporte” em “Minha ação” com os chamados em Aberto, Em atendimento ou Aguardando suporte. A aba “Todos” reúne as seis situações. O filtro não atribui chamados nem cria uma etapa de revisão. Destacar críticos fora do filtro e manter as contagens autorizadas.

Notas internas são opcionais. O administrador geral trata correções, remoções e liberações justificadas no próprio chamado, sem revisor ou fila separada. Preservar a autorização por protocolo, a privacidade das notas e a auditoria. Na ausência do administrador geral, o atendimento aguarda seu retorno.

Esta decisão substitui as ARQ-11.101 a ARQ-11.103 e a ARQ-11.107 na V1.0. As ARQ-11.104 a ARQ-11.106 e as ARQ-11.108 e ARQ-11.109 aplicam-se apenas ao administrador geral.

## ARQ-11.111 — Como organizar a navegação do portal administrativo?

Como acessar as áreas da [administração da plataforma](../features/FEATURE-31.md) sem expor funções restritas?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Página inicial com atalhos | Abrir cada área a partir do painel inicial. | Poupa espaço, mas exige voltar ao painel para mudar de área. |
| B · Menu lateral compacto | Manter as áreas autorizadas acessíveis em um menu lateral recolhível. | Permite trocar de área diretamente, mas ocupa espaço quando aberto. |

### Decisão aprovada · [ADR-346](../adr/ADR-346.md)

**Opção B.** Usar um menu lateral compacto e recolhível. Para o administrador geral, abrir a lista de chamados diretamente em “Suporte”. Manter “Sugestões” e “Feedback da IA” separados. Mostrar somente destinos autorizados e revalidar cada acesso no servidor.

## ARQ-11.112 — O que mostrar no painel inicial do portal administrativo?

Com o [menu lateral](../adr/ADR-346.md) disponível, como ajudar o administrador a identificar o que exige atenção ao entrar no portal?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Indicadores gerais | Mostrar totais de atividade por área autorizada. | Oferece uma visão geral, mas exige abrir cada área para localizar pendências. |
| B · Pendências com acesso direto | Mostrar contagens de pendências que abrem as listas correspondentes já filtradas. | Reduz os passos até a ação, mas exige manter os critérios de contagem e os filtros alinhados. |

### Decisão aprovada · [ADR-347](../adr/ADR-347.md)

**Opção B.** Abrir diretamente a lista correspondente a cada indicador com o mesmo filtro da contagem. Começar com poucos indicadores, como chamados aguardando resposta do administrador, sugestões recebidas e falhas de rotinas que exigem intervenção. Contar somente itens autorizados no servidor, sem prévias de mensagens ou dados privados. Revalidar o acesso ao abrir a lista.

## ARQ-11.113 — Quando atualizar as contagens do painel administrativo?

O administrador respondeu a um chamado e voltou ao [painel de pendências](../adr/ADR-347.md). Quando deve ver a nova contagem?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Atualização manual após a entrada | Carregar ao entrar no portal e oferecer “Atualizar” para novas consultas. | Reduz consultas, mas pode manter contagens antigas após uma ação. |
| B · Atualização ao voltar ao painel | Carregar ao entrar, consultar novamente ao voltar de outra área e manter “Atualizar” disponível. | Reflete as ações recentes ao retornar, com uma consulta adicional por retorno. |

### Decisão aprovada · [ADR-348](../adr/ADR-348.md)

**Opção B.** Atualizar ao entrar no portal, ao retornar ao painel de outra área e pelo botão “Atualizar”. Revalidar as permissões em cada consulta, sem consultas periódicas em segundo plano. Indicar quando a atualização falhar e permitir nova tentativa, sem apresentar uma falha como zero pendências.

## ARQ-11.114 — Como apresentar uma falha parcial no painel administrativo?

Durante a [atualização](../adr/ADR-348.md), as contagens de chamados e sugestões chegam normalmente, mas a consulta de falhas de rotinas fica indisponível. O que mostrar?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Aviso único | Substituir todas as contagens por um aviso com a opção de tentar novamente. | Simplifica a apresentação, mas interrompe o acesso pelo painel às listas que continuam disponíveis. |
| B · Aviso por indicador | Mostrar as contagens confirmadas e marcar apenas o indicador afetado como “Indisponível”. | Mantém os atalhos úteis, mas exige distinguir o resultado de cada indicador. |

### Decisão aprovada · [ADR-349](../adr/ADR-349.md)

**Opção B.** Preservar as contagens confirmadas e seus atalhos. Marcar apenas a contagem que falhou como “Indisponível”. Usar o botão “Atualizar” já previsto para tentar novamente. Mostrar o aviso individual apenas para áreas com acesso confirmado. Se a autorização não puder ser verificada, omitir os indicadores correspondentes.

## ARQ-11.115 — Como validar a acessibilidade no desktop e no portal?

Um diálogo pode funcionar bem isoladamente e, ao fechar, deixar o foco em um ponto inesperado da tela. Como verificar a experiência de quem usa teclado ou leitor de tela?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Componentes | Concentrar a validação nos [componentes compartilhados](../adr/ADR-236.md) e nos controles específicos de cada cliente. | Reduz o esforço inicial, mas pode deixar passar problemas na transição entre telas. |
| B · Componentes e fluxos essenciais | Também percorrer tarefas completas com teclado e leitor de tela nos dois clientes. | Exige mais verificações, mas permite identificar perda de foco e mensagens de erro que passam despercebidas. |

### Decisão aprovada · [ADR-350](../adr/ADR-350.md)

**Opção B.** Validar os componentes e os fluxos completos com teclado e leitor de tela. Começar com um fluxo por cliente. No desktop, cadastrar, conferir e confirmar um lançamento manual. No portal, abrir e responder a um chamado. Verificar ordem e visibilidade do foco, identificação dos controles, anúncio de erros e retorno do foco ao fechar diálogos.

## ARQ-11.116 — Como adaptar as telas quando o usuário amplia a interface?

Ao aumentar o zoom, o usuário pode perder de vista o botão de confirmação de um formulário. Como preservar o acesso aos controles nos [fluxos essenciais](../adr/ADR-350.md)?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Manter a disposição | Preservar as colunas e permitir rolagem horizontal e vertical quando necessário. | Simplifica a disposição dos elementos, mas pode afastar os controles dos respectivos campos. |
| B · Reorganizar pelo espaço disponível | Empilhar campos e ações quando faltar largura. Nas tabelas que precisem manter colunas lado a lado, limitar a rolagem horizontal à própria tabela. | Facilita acompanhar o formulário ampliado, mas exige conferir a ordem de leitura e do foco em cada disposição. |

### Decisão aprovada · [ADR-351](../adr/ADR-351.md)

**Opção B.** No desktop e no portal, empilhar campos e ações quando faltar largura. Limitar a rolagem horizontal às tabelas que precisem manter colunas lado a lado. Preservar dados digitados, foco e acesso às ações ao ampliar a interface ou redimensionar a janela. Conferir o comportamento no lançamento manual e na resposta ao chamado, inclusive com mensagens de erro visíveis.

Na [UX-38](../ux/38-cadastros.md), “Criar e selecionar” confirma o cadastro separadamente. Informar antes que ele permanece salvo mesmo se a operação principal for cancelada. Revalidar a seleção ao confirmar a operação. Preservar o formulário autorizado e devolver o foco ao campo de origem.

A [UX-01](../ux/01-area-de-trabalho.md) aplica o painel lateral adaptável aos dois fluxos iniciais do ADR-350. Preservar filtros e posição ao retornar. Expandir ou redimensionar mantém foco, dados e estado de envio, respeitando o acesso vigente.

## ARQ-11.117 — Como oferecer controles de zoom no desktop?

Com a [reorganização das telas](../adr/ADR-351.md) definida, como o usuário poderá ajustar a ampliação no aplicativo desktop?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Atalhos de teclado | Oferecer atalhos para ampliar, reduzir e restaurar o zoom padrão. | Exige poucos controles, mas o usuário precisa conhecer ou consultar os atalhos. |
| B · Menu e atalhos | Oferecer as mesmas ações pelo teclado e no menu “Exibir”, com indicação do zoom atual. | Facilita descobrir as ações e conferir o nível de zoom, mas exige manter o menu e os atalhos sincronizados. |

### Decisão aprovada · [ADR-352](../adr/ADR-352.md)

**Opção B.** Mostrar “Ampliar”, “Reduzir” e “Restaurar zoom” no menu “Exibir”, com os atalhos correspondentes e o percentual atual. Manter o ajuste disponível sem sair da tarefa em andamento.

## ARQ-11.118 — Como tratar a preferência de zoom entre sessões no desktop?

Um usuário amplia a interface no notebook e usa o nível padrão em outro computador. Ao voltar ao notebook, como o aplicativo deve recuperar o [zoom](../adr/ADR-352.md)?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Voltar ao padrão | Iniciar cada sessão no nível padrão. | Dispensa armazenamento, mas exige repetir o ajuste a cada entrada. |
| B · Lembrar por usuário e dispositivo | Guardar localmente o último nível escolhido e restaurá-lo após a autenticação da mesma conta no dispositivo. | Evita ajustes repetidos e exige separar preferências entre contas no mesmo computador. |

### Decisão aprovada · [ADR-353](../adr/ADR-353.md)

**Opção B.** Restaurar o último zoom local após autenticar o usuário. Usar o mesmo zoom nos workspaces da conta naquele dispositivo. Guardar apenas o percentual, sem sincronização entre computadores. Ao trocar de conta, aplicar a preferência do novo usuário ou o padrão se não houver ajuste salvo. “Restaurar zoom” também apaga a preferência local dessa conta.

## ARQ-11.119 — Qual tecnologia adotar para o aplicativo móvel futuro?

A [ARQ-03](ARQ-03-grpc.md) indicou Flutter e Dart como candidatos prioritários e reservou a escolha para a ARQ-11. O aplicativo móvel permanece fora da V1.0 em ambas as opções.

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Adiar a escolha | Manter Flutter e Dart como candidatos e decidir ao planejar a versão móvel. | Permite avaliar as necessidades da época, mas deixa em aberto a escolha prevista para a ARQ-11. |
| B · Definir Flutter e Dart | Adotar Flutter e Dart como base do futuro cliente móvel. | Orienta o planejamento das versões para Android e iOS, mas exige manter uma tecnologia de interface adicional à usada no desktop e no portal. |

### Decisão aprovada · [ADR-354](../adr/ADR-354.md)

**Opção A.** Decidir a tecnologia ao planejar a versão móvel. Flutter e Dart continuam candidatos prioritários. Preservar os contratos do servidor, a autorização por recurso e os cálculos no motor financeiro. O aplicativo móvel continua fora da V1.0.

## ARQ-11.120 — Como organizar o estado da interface e os dados do servidor?

Durante uma [atualização de consulta](../adr/ADR-259.md), como manter os filtros e os campos em edição separados dos dados que chegam do servidor no desktop e no portal?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Gerenciamento por tela | Cada tela coordena os controles locais, a consulta e a atualização de resultados. | Exige menos estrutura inicial, mas repete regras para descartar respostas antigas e limpar dados. |
| B · Separação por responsabilidade | Cada cliente mantém o estado da interface separado de uma camada comum às suas consultas, com cache temporário de apresentação. | Centraliza regras de atualização e descarte, mas exige identificar o contexto de cada consulta. |

### Decisão aprovada · [ADR-355](../adr/ADR-355.md)

**Opção B.** Centralizar as consultas de cada cliente em uma camada própria com cache temporário de apresentação. Manter filtros, seleção e edições em andamento sob controle da interface. Identificar consultas por sessão, workspace quando aplicável, recurso e parâmetros. Descartar respostas de contextos anteriores e invalidar dados ao perder acesso. Preservar as regras dos [formulários em edição](../adr/ADR-260.md) e a autorização no servidor. A [ARQ-11.121](../adr/ADR-356.md) define a biblioteca de consultas.

## ARQ-11.121 — Como implementar a camada de consultas no desktop e no portal?

Qual abordagem usar para coordenar o [cache temporário e a atualização de consultas](../adr/ADR-355.md) em cada cliente?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Implementação própria | Desenvolver a coordenação das consultas, do cache e da invalidação em código próprio. | Evita uma dependência adicional, mas amplia o código de infraestrutura a manter e testar. |
| B · TanStack Query | Adotar a biblioteca nos dois clientes, com instâncias independentes e operações específicas de cada aplicativo. | Reduz a necessidade de desenvolver mecanismos comuns, mas exige configurar e validar as regras de atualização e descarte. |

### Decisão aprovada · [ADR-356](../adr/ADR-356.md)

**Opção B.** Usar TanStack Query para consultas com instâncias independentes no desktop e no portal, mantendo a [comunicação de cada cliente](ARQ-03-grpc.md) e a autorização no servidor. Configurar as atualizações e tentativas de acordo com cada fluxo, inclusive o [painel administrativo](../adr/ADR-348.md). Impedir que uma atualização de leitura repita gravações. A escolha para o estado da interface permanece separada.

## ARQ-11.122 — Como gerenciar o estado da interface compartilhado entre componentes?

Como manter, por exemplo, o cabeçalho e a barra lateral em sintonia quando o usuário recolhe o menu? A [camada de consultas](../adr/ADR-356.md) já está definida.

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Recursos do React | Usar estado local e contexto do React quando vários componentes precisarem do mesmo estado. | Evita uma dependência adicional, mas exige organizar os contextos conforme a interface cresce. |
| B · React e Zustand | Preservar o estado local para controles isolados e usar Zustand apenas para o estado de interface compartilhado entre componentes distantes. | Centraliza as mudanças compartilhadas, mas acrescenta uma dependência e exige delimitar o que pode ser compartilhado. |

### Decisão aprovada · [ADR-357](../adr/ADR-357.md)

**Opção B.** Usar React para controles locais e manter o estado de cada aplicativo separado. Usar Zustand para estados visuais compartilhados, como a expansão do menu. Manter os rascunhos no formulário e os resultados do servidor no TanStack Query. Excluir dados financeiros do Zustand. Respeitar as regras já aprovadas de preferência por conta, dispositivo e workspace.

## ARQ-11.123 — Qual abordagem adotar para os gráficos na V1.0?

Como apresentar o [fluxo de caixa realizado e projetado](../adr/ADR-241.md) e manter padrões visuais consistentes entre gráficos?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Gráficos próprios | Construir os gráficos em SVG com componentes React próprios. | Oferece controle direto sobre o desenho, mas exige manter e testar escalas, eixos e interações. |
| B · Recharts | Adotar Recharts como base de componentes de apresentação reutilizáveis. | Permite concentrar o trabalho nas convenções financeiras, mas acrescenta uma dependência e exige validar a acessibilidade e o desempenho. |

### Decisão aprovada · [ADR-358](../adr/ADR-358.md)

**Opção B.** Adotar Recharts em componentes reutilizáveis, responsivos e compatíveis com os temas claro e escuro. Começar pelo gráfico de fluxo de caixa. Distinguir o realizado do projetado pelo traçado e pela legenda, fornecer tabela acessível e respeitar a [ocultação de valores](../adr/ADR-265.md). Preservar os valores decimais originais nos detalhes e na tabela. Manter cálculos e projeções no servidor.

## ARQ-11.124 — Como exibir séries extensas no gráfico de fluxo de caixa?

Quando há mais pontos do que espaço no [gráfico](../adr/ADR-358.md), como preservar a leitura de um déficit breve em um período longo?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Série completa | Desenhar todos os pontos e espaçar apenas os rótulos do eixo. | Simplifica a correspondência com a tabela, mas pode sobrepor pontos e tornar a interação lenta. |
| B · Visão resumida com detalhe | Ajustar a quantidade de pontos desenhados à largura disponível e permitir ampliar um trecho para consultar os pontos originais. | Facilita a leitura de períodos extensos, mas exige preservar os eventos relevantes e validar o desempenho. |

### Decisão aprovada · [ADR-359](../adr/ADR-359.md)

**Opção B.** Ajustar a quantidade de pontos desenhados à largura disponível e permitir ampliar um trecho para consultar os pontos originais. Limitar a redução ao desenho. Preservar extremos, entradas e saídas de déficit e a transição entre realizado e projetado. Manter a série completa na tabela acessível e os [indicadores de déficit](../adr/ADR-243.md) calculados por Planning sobre o período original. Identificar a visão resumida e permitir selecionar o intervalo pelo teclado.

## ARQ-11.125 — Como selecionar um intervalo para ampliar o gráfico de fluxo de caixa?

Na [visão resumida](../adr/ADR-359.md), como consultar um trecho sem alterar os filtros do dashboard?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Campos de data | Informar início e fim pelo teclado ou calendário e aplicar a ampliação. | Simplifica os controles, mas exige identificar as datas antes de ampliar um trecho. |
| B · Campos e seleção no gráfico | Manter os campos e permitir também arrastar sobre o gráfico para marcar o intervalo. | Facilita investigar uma oscilação visível, mas exige sincronizar a seleção com as datas informadas. |

### Decisão aprovada · [ADR-360](../adr/ADR-360.md)

**Opção B.** Ampliar automaticamente o intervalo ao concluir o arraste no gráfico. Sincronizar a seleção com os campos de início e fim e permitir ajustes pelo teclado ou calendário. Oferecer “Ver período completo” para desfazer a ampliação. Preservar filtros, cenários e indicadores do período original.

## ARQ-11.126 — Como usar o intervalo ampliado como filtro do dashboard?

Após [ampliar um trecho](../adr/ADR-360.md) de um gráfico anual, o usuário quer consultar os indicadores daquele intervalo. Em ambas as opções a ampliação isolada preserva o período original.

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Filtro de período existente | Selecionar as datas novamente no filtro do dashboard. | Mantém um único controle de período, mas exige repetir a seleção. |
| B · Aplicação explícita | Oferecer “Aplicar período ao dashboard” junto às datas do trecho ampliado. | Reaproveita a seleção, mas exige distinguir claramente a mudança de filtro da ampliação visual. |

### Decisão aprovada · [ADR-361](../adr/ADR-361.md)

**Opção B.** Oferecer “Aplicar período ao dashboard” junto às datas selecionadas. “Ver período completo” desfaz apenas a ampliação visual. Somente ao acionar o comando, alterar o período do dashboard e atualizar as consultas e os [indicadores de déficit](../adr/ADR-243.md) pelo servidor. Preservar os demais filtros e cenários autorizados.

## ARQ-11.127 — Como retornar ao período anterior após aplicar um intervalo ao dashboard?

O usuário [aplicou março e abril](../adr/ADR-361.md) ao dashboard e quer voltar ao ano inteiro. Como recuperar o filtro anterior?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Filtro geral | Selecionar novamente o período anterior no filtro de datas. | Mantém a interface simples, mas exige lembrar as datas anteriores. |
| B · Desfazer a última aplicação | Oferecer “Desfazer alteração de período” com as datas anteriores. | Permite voltar em uma ação, mas exige guardar o intervalo anterior e distingui-lo da ampliação visual. |

### Decisão aprovada · [ADR-362](../adr/ADR-362.md)

**Opção B.** Oferecer “Desfazer alteração de período” com as datas anteriores. Guardar apenas esse par de datas em memória. Descartá-lo após a restauração, ao mudar manualmente o período geral, sair do dashboard, trocar de workspace ou encerrar a sessão. Ao desfazer, consultar novamente o servidor com as datas anteriores e manter os demais filtros e cenários autorizados.

## ARQ-11.128 — Quais atalhos de período oferecer no dashboard?

Como facilitar a consulta de períodos recorrentes pelo filtro geral do [dashboard](../features/FEATURE-01.md)?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Datas personalizadas | Escolher início e fim pelos campos de data ou pelo calendário. | Mantém poucos controles, mas exige repetir a seleção de períodos comuns. |
| B · Atalhos e datas personalizadas | Incluir “Mês atual”, “Mês anterior” e “Ano atual” no seletor, mantendo o intervalo personalizado. | Reduz o trabalho em consultas frequentes, mas exige deixar claros os limites de cada período. |

### Decisão aprovada · [ADR-363](../adr/ADR-363.md)

**Opção B.** Oferecer “Mês atual”, “Mês anterior”, “Ano atual” e “Período personalizado”. Mostrar as datas de início e fim antes da aplicação, considerando o fuso financeiro do workspace. Usar meses e anos completos, distinguindo realizado e projetado. Tratar a aplicação de um atalho como alteração manual do filtro geral, descartando a [referência de desfazer do gráfico](../adr/ADR-362.md).

## ARQ-11.129 — Qual período mostrar ao abrir o dashboard em uma nova sessão?

Com os [atalhos de período](../adr/ADR-363.md) disponíveis, como definir a primeira consulta do usuário em cada workspace?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Mês atual | Abrir sempre no mês atual do workspace. | Oferece uma abertura previsível, mas quem acompanha o ano precisa mudar o filtro a cada sessão. |
| B · Atalho inicial configurável | Começar no mês atual e permitir ao usuário escolher explicitamente um dos três atalhos como padrão para aquele workspace. | Evita ajustes repetidos, mas exige separar a preferência das consultas temporárias. |

### Decisão aprovada · [ADR-364](../adr/ADR-364.md)

**Opção B.** Abrir no mês atual por padrão. Permitir escolher explicitamente “Mês atual”, “Mês anterior” ou “Ano atual”. Guardar apenas o atalho escolhido por usuário e workspace. Determinar as datas a cada nova sessão pelo fuso financeiro do espaço. Consultas pontuais, intervalos personalizados e ampliações do gráfico preservam a preferência. Manter a [ocultação inicial dos valores](../adr/ADR-266.md).

## ARQ-11.130 — Como recuperar o período inicial do dashboard em outro dispositivo?

O usuário definiu [“Ano atual” como período inicial](../adr/ADR-364.md) no notebook. O que deve acontecer ao abrir o mesmo workspace em outro computador?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Preferência local | Guardar o atalho por usuário e workspace em cada dispositivo. | Permite padrões distintos por computador, mas exige repetir a configuração em cada instalação. |
| B · Preferência sincronizada | Guardar o atalho no servidor por usuário e workspace e recuperá-lo após autenticar e validar o acesso. | Mantém a escolha entre computadores, mas exige controlar a leitura e a alteração da preferência no servidor. |

### Decisão aprovada · [ADR-365](../adr/ADR-365.md)

**Opção B.** Guardar no servidor somente o atalho escolhido por usuário e workspace. Recuperá-lo automaticamente em cada nova sessão após autenticação e validação do acesso. Preservar os filtros temporários de sessões já abertas. Restringir a leitura e a alteração ao próprio usuário com acesso ao workspace e descartar respostas de uma sessão ou espaço anterior.

## ARQ-11.131 — Como personalizar os indicadores do dashboard?

A [FEATURE 01](../features/FEATURE-01.md) prevê a personalização dos indicadores. Como permitir que o usuário priorize as informações mais úteis em cada workspace?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Escolher indicadores | Permitir exibir ou ocultar indicadores opcionais em uma ordem predefinida. | Simplifica a configuração, mas limita o que pode aparecer primeiro. |
| B · Escolher e ordenar | Permitir também reorganizar os indicadores opcionais e restaurar a disposição padrão. | Permite destacar prioridades pessoais, mas exige oferecer controles de ordenação acessíveis. |

### Decisão aprovada · [ADR-366](../adr/ADR-366.md)

**Opção B.** Em “Personalizar dashboard”, permitir escolher e ordenar indicadores opcionais e restaurar a disposição padrão por usuário e workspace. Usar uma lista simples com ações de mostrar, ocultar, mover para cima e mover para baixo, acessíveis pelo teclado. Restringir as escolhas aos indicadores autorizados para o usuário e o workspace. Preservar a [ocultação de valores](../adr/ADR-265.md) em qualquer disposição.

A [UX-03](../ux/03-dashboard.md) prioriza saldo livre e próximos vencimentos antes do resultado realizado ao iniciar sem personalização ou restaurar o padrão. Preservar a ordem salva nas demais situações.

## ARQ-11.132 — Como recuperar a disposição dos indicadores em outro dispositivo?

O usuário [reorganizou os indicadores](../adr/ADR-366.md) no notebook. Ao abrir o mesmo workspace em outro computador, qual disposição deve encontrar?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Configuração local | Guardar as escolhas por usuário e workspace em cada dispositivo. | Permite uma organização diferente por tela, mas exige repetir a configuração em outra instalação. |
| B · Configuração sincronizada | Guardar no servidor os identificadores, a visibilidade e a ordem por usuário e workspace. | Preserva as escolhas entre dispositivos, mas exige adaptar a disposição à largura da tela e revalidar permissões. |

### Decisão aprovada · [ADR-367](../adr/ADR-367.md)

**Opção B.** Seguir o modelo do [período inicial](../adr/ADR-365.md). Guardar no servidor somente identificadores, visibilidade e ordem dos indicadores por usuário e workspace, sem valores financeiros. Recuperar as escolhas após autenticação, respeitar o acesso vigente e adaptar as colunas à largura disponível sem alterar a ordem escolhida.

## ARQ-11.133 — Como apresentar novos indicadores opcionais em um dashboard personalizado?

Uma atualização disponibiliza um novo indicador autorizado para um usuário que já [personalizou o dashboard](../adr/ADR-366.md). Onde ele deve aparecer?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Exibir ao final | Acrescentar o indicador ao fim do dashboard e permitir ocultá-lo. | Facilita a descoberta, mas altera a disposição escolhida sem solicitação. |
| B · Oferecer na personalização | Identificar o indicador como “Novo” em “Personalizar dashboard” e aguardar a escolha do usuário para exibi-lo. | Preserva a disposição atual, mas a novidade pode passar despercebida. |

### Decisão aprovada · [ADR-368](../adr/ADR-368.md)

**Opção B.** Sinalizar o botão “Personalizar dashboard” apenas quando houver novos indicadores autorizados. Identificá-los na lista com o selo “Novo” e aguardar a escolha do usuário para adicioná-los ao painel. Manter a ordem e a visibilidade dos itens existentes. Aplicar a regra somente a indicadores opcionais em dashboards já personalizados.

## ARQ-11.134 — Quando retirar o selo “Novo” dos indicadores?

O usuário abre a [lista de personalização](../adr/ADR-368.md) e consulta apenas a primeira de três novidades. Quais avisos devem permanecer?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Ao abrir a lista | Retirar todos os selos e o aviso do botão ao abrir a personalização. | Simplifica o fluxo, mas itens fora da área visível podem passar despercebidos. |
| B · Por indicador | Retirar o selo ao adicionar o indicador ou marcá-lo como visto. Oferecer “Marcar todos como vistos”. | Preserva o destaque dos itens pendentes, mas exige acompanhar quais novidades cada usuário já viu. |

### Decisão aprovada · [ADR-369](../adr/ADR-369.md)

**Opção B.** Retirar o selo ao adicionar o indicador ou marcá-lo como visto. Oferecer “Marcar todos como vistos”. Manter o aviso do botão enquanto houver novidades autorizadas pendentes naquele workspace. Marcar como visto apenas remove o selo. O indicador continua disponível para inclusão posterior.

## ARQ-11.135 — Como tratar as marcações de novidades entre dispositivos?

O usuário [marcou um indicador como visto](../adr/ADR-369.md) no notebook sem adicioná-lo. Ao abrir o mesmo workspace em outro computador, o selo deve reaparecer?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Marcação local | Registrar a marcação por usuário e workspace em cada dispositivo. | Simplifica o armazenamento no servidor, mas o aviso pode reaparecer em outra instalação. |
| B · Marcação sincronizada | Registrar no servidor quais novidades o usuário já marcou como vistas em cada workspace. | Evita avisos repetidos entre dispositivos, mas exige validar o acesso na leitura e na atualização das marcações. |

### Decisão aprovada · [ADR-370](../adr/ADR-370.md)

**Opção B.** Registrar as marcações no servidor por usuário e workspace. Recuperar as marcações após autenticação e validação do acesso ao workspace. Manter a marcação separada da [disposição dos indicadores](../adr/ADR-367.md) para que dispensar um aviso não inclua o indicador no dashboard. Sincronizar somente as referências necessárias, sem valores financeiros.

## ARQ-11.136 — Como oferecer a retomada da configuração inicial no dashboard?

O usuário interrompeu a [configuração do espaço pessoal](../adr/ADR-088.md) e voltou ao dashboard. Como facilitar a retomada sem bloquear o uso do aplicativo?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Atalho nas configurações | Disponibilizar “Continuar configuração” nas configurações do espaço pessoal. | Mantém o painel livre, mas o usuário precisa localizar o atalho. |
| B · Lembrete opcional no dashboard | Além do atalho, mostrar um lembrete discreto com “Continuar configuração” e “Dispensar”. | Facilita retomar o percurso, mas ocupa espaço até ser dispensado ou concluído. |

### Decisão aprovada · [ADR-371](../adr/ADR-371.md)

**Opção B.** Oferecer “Continuar configuração” e “Dispensar” no dashboard sem bloquear o aplicativo. Remover o lembrete ao concluir. Mostrar o lembrete apenas ao titular do progresso pendente no espaço pessoal correspondente. Dispensar o lembrete preserva o progresso e o acesso pelas configurações. Permitir continuar pelo formulário manual ou com o assistente opcional, respeitando o [contexto mínimo](../adr/ADR-228.md). Retomar não aplica alterações financeiras.

## ARQ-11.137 — O lembrete dispensado deve voltar em uma nova sessão?

O usuário dispensou o [lembrete de configuração](../adr/ADR-371.md) no notebook. Ao entrar novamente, inclusive em outro dispositivo, o que deve acontecer?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Apenas nesta sessão | Voltar a mostrar o lembrete na próxima sessão se a configuração continuar pendente. | Ajuda quem adiou a tarefa, mas pode repetir um aviso indesejado. |
| B · Manter a dispensa | Registrar a dispensa no servidor por usuário e espaço pessoal e respeitá-la entre sessões e dispositivos. | Evita avisos repetidos, mas o usuário precisa acessar as configurações para retomar. |

### Decisão aprovada · [ADR-372](../adr/ADR-372.md)

**Opção B.** Registrar a dispensa no servidor por usuário e espaço pessoal, separadamente do progresso privado. Respeitar a escolha entre sessões e dispositivos para a configuração pendente e informar como continuar pelas configurações do espaço pessoal.

## ARQ-11.138 — Como apresentar o progresso ao retomar a configuração inicial?

Ao escolher [“Continuar configuração”](../adr/ADR-371.md) após alguns dias, como o usuário pode se orientar sem repetir etapas já concluídas?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Retomada direta | Abrir a próxima etapa sugerida pelo servidor com a opção de voltar. | Ocupa menos espaço, mas exige navegar para conferir o que já foi feito. |
| B · Resumo na própria etapa | Abrir a próxima etapa com um resumo compacto das etapas concluídas e pendentes e uma ação para revisar escolhas. | Ajuda a recuperar o contexto, mas exige manter o resumo atualizado e conciso. |

### Decisão aprovada · [ADR-373](../adr/ADR-373.md)

**Opção B.** Abrir a próxima etapa com o resumo do progresso adaptado aos objetivos do usuário. Oferecer “Revisar escolhas” e permitir continuar sem confirmação intermediária. Distinguir rascunhos de configurações já aplicadas, preservar a privacidade dos dados e manter a [revisão final](../adr/ADR-088.md) antes de confirmar alterações.

## ARQ-11.139 — Como apresentar etapas opcionais puladas na configuração inicial?

O usuário pulou a configuração de metas. Ao retomar, como essa escolha deve aparecer no [resumo do progresso](../adr/ADR-373.md)?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Ocultar do resumo | Manter a etapa acessível por “Revisar escolhas”, fora do resumo principal. | Encurta a lista, mas pode dificultar a redescoberta da etapa. |
| B · Identificar como opcional | Mostrar a etapa como “Pulada · opcional”, com uma ação para retomá-la. | Facilita voltar à etapa, mas ocupa uma linha adicional no resumo. |

### Decisão aprovada · [ADR-374](../adr/ADR-374.md)

**Opção B.** Manter as etapas puladas no resumo com o rótulo “Pulada · opcional” e a ação “Retomar”. Excluí-las da contagem de pendências. Permitir concluir a configuração sem preenchê-las e retomá-las por escolha do usuário. Pular uma etapa não autoriza aplicar dados em rascunho.

## ARQ-11.140 — Onde retomar etapas opcionais após concluir a configuração?

O usuário concluiu a configuração inicial e agora quer cadastrar metas, uma das [etapas que pulou](../adr/ADR-374.md). Como facilitar o acesso?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Pela funcionalidade | Acessar a etapa diretamente na área correspondente, como “Metas”. | Mantém um único caminho, mas exige saber onde encontrar cada opção. |
| B · Também pelas configurações | Além do acesso direto, listar as etapas puladas em “Configurações → Espaço financeiro”, com atalhos para as respectivas áreas. | Facilita localizar as opções, mas exige atualizar a lista quando o usuário configurar uma delas diretamente. |

### Decisão aprovada · [ADR-375](../adr/ADR-375.md)

**Opção B.** Manter o menu principal e listar as etapas puladas em “Configurações → Espaço financeiro → Configurações opcionais”. Reconhecer configurações feitas pelo menu e oferecer atalhos para as funcionalidades autorizadas, sem reiniciar a configuração inicial nem reativar o lembrete do dashboard. Conferir os cadastros existentes antes de sugerir uma nova inclusão.

## ARQ-11.141 — Como retomar uma etapa opcional com rascunho disponível?

O usuário começou a preencher uma meta e pulou a etapa. Ao [voltar à funcionalidade](../adr/ADR-375.md), como proceder se ainda houver um rascunho privado válido?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Retomar automaticamente | Abrir o formulário com os dados revalidados e permitir começar de novo. | Poupa uma ação, mas pode exibir informações antigas que o usuário não pretende reutilizar. |
| B · Oferecer a escolha | Mostrar “Retomar rascunho” e “Começar do zero” antes de preencher o formulário. | Evita reutilização inesperada, mas exige uma escolha quando há rascunho. |

### Decisão aprovada · [ADR-376](../adr/ADR-376.md)

**Opção B.** Mostrar “Retomar rascunho” e “Começar do zero” antes de preencher o formulário. Oferecer a escolha apenas ao titular, após validar o acesso e conferir os cadastros existentes. Abrir um formulário em branco não apaga automaticamente o rascunho anterior. Nenhuma das ações aplica alterações financeiras.

## ARQ-11.142 — O que fazer ao salvar outro rascunho da mesma etapa?

Após escolher “Começar do zero”, o usuário preenche outros dados e decide salvar o novo rascunho. O anterior continua disponível até esse momento.

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Manter ambos | Salvar os dois rascunhos e permitir selecionar um na retomada. | Preserva alternativas, mas exige identificar e gerenciar cada rascunho. |
| B · Confirmar a substituição | Manter um rascunho por usuário, workspace e etapa. Pedir confirmação antes de substituir o anterior. | Simplifica a retomada, mas a versão substituída deixa de estar disponível. |

### Decisão aprovada · [ADR-377](../adr/ADR-377.md)

**Opção B.** Manter um único rascunho por usuário, workspace e etapa opcional. Pedir confirmação antes de substituí-lo. Cancelar preserva o anterior. Ao confirmar, revalidar no servidor o acesso e a versão do rascunho. Se outro dispositivo o alterou, bloquear a substituição e pedir nova escolha após a atualização. Salvar um rascunho não confirma mudanças financeiras.

## ARQ-11.143 — Permitir descartar um rascunho sem salvar outro?

O usuário desistiu de configurar uma meta e quer deixar de receber a oferta de retomada daquele rascunho.

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Apenas substituir | Manter as ações de retomar e começar do zero, sem descarte manual independente. | Simplifica a interface, mas a oferta pode reaparecer enquanto o rascunho for válido. |
| B · Permitir descarte manual | Oferecer “Descartar rascunho” como ação secundária e exigir confirmação. | Permite retirar um rascunho obsoleto, com risco de perda se o usuário confirmar por engano. |

### Decisão aprovada · [ADR-378](../adr/ADR-378.md)

**Opção B.** Oferecer “Descartar rascunho” como ação secundária e exigir confirmação. Explicar que o rascunho deixará de estar disponível para retomada. Revalidar titularidade, acesso e versão no servidor antes do descarte. Preservar a etapa opcional, os cadastros efetivos e os demais rascunhos.

## ARQ-11.144 — Mostrar quando o rascunho foi salvo pela última vez?

Ao voltar à etapa, o titular pode querer distinguir um rascunho antigo de outro atualizado recentemente em um segundo dispositivo.

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Aviso simples | Informar apenas que há um rascunho da etapa. | Mantém o aviso curto, mas o usuário pode precisar abrir o rascunho para reconhecê-lo. |
| B · Exibir o último salvamento | Incluir a data e a hora do último salvamento confirmado pelo servidor. | Ajuda a avaliar se os dados ainda são úteis, mas exige uma linha adicional. |

### Decisão aprovada · [ADR-379](../adr/ADR-379.md)

**Opção B.** Mostrar a data e a hora do último salvamento confirmado pelo servidor ao titular autorizado, sem antecipar valores financeiros. Atualizar a informação se houver conflito de versão. Manter a verificação de versão no servidor independente do horário exibido.

## ARQ-11.145 — Qual fuso usar para mostrar o último salvamento?

Durante uma viagem, o fuso do dispositivo pode ser diferente do fuso do espaço financeiro. O mesmo salvamento pode até cair em dias diferentes.

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Fuso do dispositivo | Mostrar o horário local de quem consulta. | Facilita reconhecer uma ação recente na viagem, mas o horário pode variar entre dispositivos. |
| B · Fuso do espaço financeiro | Mostrar o horário no fuso configurado no espaço e identificá-lo no aviso. | Mantém a mesma referência entre dispositivos, mas pode divergir do relógio local. |

### Decisão aprovada · [ADR-380](../adr/ADR-380.md)

**Opção B.** Exibir a data e a hora no fuso do espaço financeiro e identificá-lo ao lado do horário. Se o espaço ainda estiver sem fuso definido, usar o do dispositivo e indicar “horário local”. A escolha afeta apenas a apresentação do salvamento, preservando o instante registrado e as datas financeiras.

## ARQ-11.146 — Como organizar a revisão final da configuração inicial?

O [resumo editável](../adr/ADR-088.md) deve permitir conferir o que será aplicado antes de confirmar. Como organizar as informações quando o usuário percorreu várias etapas?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Por etapa | Seguir a ordem do percurso e indicar a situação de cada item. | Facilita localizar uma resposta, mas exige percorrer as etapas para identificar todas as mudanças. |
| B · Por situação | Apresentar “A confirmar”, “Já aplicado” e “Etapas puladas”, identificando a etapa de cada item. | Destaca as mudanças propostas, mas altera a ordem do percurso. |

### Decisão aprovada · [ADR-381](../adr/ADR-381.md)

**Opção B.** Organizar a revisão em “A confirmar”, “Já aplicado” e “Etapas puladas”. Identificar a etapa de origem de cada item e permitir editar as propostas. Manter os itens já aplicados e as [etapas puladas](../adr/ADR-374.md) fora da confirmação. Preservar a [prévia versionada e a confirmação explícita](../adr/ADR-046.md) das mudanças financeiras e a ação separada para convites.

## ARQ-11.147 — Como editar uma proposta durante a revisão final?

Ao conferir o resumo, o usuário percebe que informou o saldo inicial errado. Como permitir a correção sem perder as demais escolhas?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Editar no resumo | Abrir os campos editáveis no próprio item. | Agiliza correções simples, mas pode sobrecarregar o resumo quando há campos dependentes. |
| B · Abrir a etapa de origem | Ir diretamente ao formulário preenchido da etapa e voltar ao item revisado após a edição. | Reutiliza o formulário e suas validações, mas exige uma mudança de tela. |

### Decisão aprovada · [ADR-382](../adr/ADR-382.md)

**Opção B.** Oferecer “Editar” em cada proposta. Abrir o formulário preenchido da etapa de origem e retornar automaticamente ao item revisado. Ao voltar, preservar as demais escolhas válidas e destacar os efeitos da correção. Cancelar a edição mantém a proposta anterior se ainda for válida. Alterar uma proposta financeira exige [nova prévia e confirmação explícita](../adr/ADR-046.md).

## ARQ-11.148 — Como destacar as correções ao voltar à revisão final?

Uma proposta de saldo inicial passou de R$ 5.000,00 para R$ 4.500,00 durante a edição. Como mostrar a correção no resumo sem confundir valores propostos com o saldo efetivo?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Mostrar a proposta atual | Marcar o item como “Editado” e mostrar a proposta atual e seus efeitos. | Ocupa menos espaço, mas exige lembrar o valor proposto anteriormente. |
| B · Comparar as propostas | Mostrar “Proposta anterior” e “Proposta atual” para os campos alterados, junto aos efeitos da correção. | Facilita conferir a edição, mas exige distinguir a comparação da prévia financeira. |

### Decisão aprovada · [ADR-383](../adr/ADR-383.md)

**Opção B.** Mostrar “Proposta anterior” e “Proposta atual” apenas nos campos corrigidos no retorno à revisão. Manter a [prévia dos efeitos financeiros](../adr/ADR-046.md) separada e respeitar a [privacidade ativa](../adr/ADR-275.md) para ambos os valores.

## ARQ-11.149 — Qual referência usar após edições sucessivas?

Na mesma revisão, o usuário corrige o saldo inicial proposto de R$ 5.000,00 para R$ 4.500,00 e depois para R$ 4.800,00. Quais valores comparar após a segunda edição?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Início da revisão | Comparar R$ 5.000,00 com R$ 4.800,00. | Mostra a mudança acumulada, mas pode ocultar a última correção. |
| B · Última proposta anterior | Comparar R$ 4.500,00 com R$ 4.800,00. | Facilita conferir a última edição, mas a comparação deixa de mostrar o valor inicial. |

### Decisão aprovada · [ADR-384](../adr/ADR-384.md)

**Opção B.** Comparar a versão imediatamente anterior à edição concluída com a proposta atual. Cancelar uma edição ou sair sem alterações preserva a comparação existente. Manter a [prévia dos efeitos financeiros](../adr/ADR-046.md) baseada nos dados efetivos.

## ARQ-11.150 — Para onde levar o usuário após concluir a configuração inicial?

O servidor confirmou a conclusão da [configuração inicial](../adr/ADR-088.md). Como apresentar o resultado e dar acesso ao espaço financeiro?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Ir direto ao dashboard | Abrir o dashboard com um aviso breve de conclusão. | Reduz uma ação, mas o usuário pode perder o aviso e precisar conferir os resultados em várias telas. |
| B · Mostrar um resumo de conclusão | Listar brevemente o que foi aplicado e oferecer “Ir para o dashboard”. | Facilita conferir o resultado, mas acrescenta uma tela ao percurso. |

### Decisão aprovada · [ADR-385](../adr/ADR-385.md)

**Opção B.** Exibir uma única vez o resumo dos resultados confirmados pelo servidor e autorizados para o usuário, com a ação “Ir para o dashboard”. Oferecer acesso às [configurações opcionais](../adr/ADR-375.md) quando houver etapas puladas, sem tratá-las como pendências. Abrir o dashboard sem repetir operações ou reativar o lembrete de configuração.

## Revisão de encerramento

Em 29/12/2026, o proprietário aprovou a [revisão das 150 decisões](ARQ-11-review.md) e autorizou a abertura da [ARQ-12](ARQ-12-operations.md).

### Pauta original

- Organização dos clientes, navegação, acessibilidade, componentes e identidade visual.
- Comunicação, estado, cache, troca de workspace, encerramento de sessão e falhas de conexão.
- [Internacionalização e distribuição do Electron](GAPS.md), incluindo L08 e L10. Coordenar atualização e recuperação com a ARQ-12.
- Apresentação de valores, documentos, fontes, respostas da IA e confirmações financeiras.
- Fluxos administrativos e atendimento.

A implementação aguarda a conclusão da arquitetura e da especificação.
