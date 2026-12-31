# Guia rápido do harness

**Guia v0.6 · Harness v0.1 · 31/12/2026** · [Estado do projeto](../PROJECT_STATUS.md) · [16 skills](../../.agents/skills/README.md) · [Terminal](#terminal-em-um-minuto)

## Primeira sessão

![Leia a memória global e a do módulo ativo. Compare a SPEC com o diff e a última evidência. Indique a pendência e o resultado esperado. Na SPEC-001 Proponha como iniciar, sinalizar prontidão e encerrar o servidor.](fluxos/sessao.svg)

Abra a pasta **orgfin4u** no Codex. O **agente** é o assistente com quem você conversa. Uma **skill** orienta o agente em uma especialidade. Você pode pedir em português ou indicar a skill pelo nome com `$`. Veja a sequência no [fluxograma da entrega](#fluxo-de-uma-entrega). Um mesmo agente pode seguir o fluxo inteiro.

**1. Descubra onde começar.** Cole esta mensagem no chat.

> $orgfin-workflow Use $orgfin-memory para retomar o projeto. Confira o estado global, o módulo ativo e as evidências. Explique em três linhas onde paramos, o que falta e qual é a próxima ação. Não altere arquivos.

**2. Confira a resposta.** Na migração, a [SPEC-001 v0.2.0](../specs/foundation/SPEC-001.md) entrou em revisão com entrada, sinal de prontidão e encerramento propostos. A TASK-0001 permanece planejada. Confira a [memória vigente](../development/MEMORY.md).

**3. Faça a primeira revisão.**

> $orgfin-review Com $orgfin-backend, revise a SPEC-001 e sua relação com a SPEC-004. Confira o sinal READY, o encerramento, as falhas parciais e os cinco CTs. Liste bloqueios antes de programar.

Siga para [revisão e aprovação](#revisar-e-aprovar) quando as pendências estiverem resolvidas.

## Escolha seu caminho

![É uma ideia, uma mudança ou uma falha? Busque a situação na tabela e abra o link. Adapte o exemplo com a skill e o ID da tarefa. Só quer entender? Peça uma análise sem editar arquivos nem gravar um checkpoint.](fluxos/caminho.svg)

**FEATURE** é uma capacidade do produto. **SPEC** descreve um comportamento que pode ser testado. **TASK** identifica o trabalho de implementação. **CT** é o cenário que demonstra se o comportamento funciona. Uma funcionalidade pode exigir várias SPECs.

| Meu ponto de partida | Primeira skill | Para onde ir |
|---|---|---|
| Tenho uma ideia e ainda não sei se faz parte do produto | `$orgfin-workflow` | [Criar uma funcionalidade](#criar-uma-funcionalidade) |
| O escopo já foi definido, mas falta especificar a operação | `$orgfin-specification` | [Criar uma SPEC](#criar-uma-spec) |
| Já existe uma SPEC e quero mudar o comportamento | `$orgfin-integration` | [Alterar uma SPEC](#alterar-uma-spec) |
| Tenho um rascunho pronto para decisão | `$orgfin-review` | [Revisar e aprovar](#revisar-e-aprovar) |
| Tenho uma TASK e uma SPEC aprovada | `$orgfin-workflow` | [Implementar e testar](#implementar-e-testar) |
| Encontrei uma falha | `$orgfin-testing` | [Corrigir um erro](#corrigir-um-erro) |
| Preciso parar ou continuar em outra conversa | `$orgfin-memory` | [Pausar e retomar](#pausar-e-retomar) |

Uma consulta termina na resposta. Para uma correção de texto sem mudança de comportamento, peça diretamente “Corrija a grafia deste título e valide os links”. Dispense o fluxo completo.

## Fluxo de uma entrega

![Localize a FEATURE e delimite a operação. O escopo muda? Peça a decisão do proprietário. Vincule a TASK e os CTs às regras. Já existe uma versão? Reutilize o ID e confira os impactos. Confira a versão aprovada e a autorização. Falta uma decisão? Registre o bloqueio antes de parar. Altere só o que a SPEC aprovada prevê. A regra precisa mudar? Volte à etapa 2 e revise a SPEC. Execute os CTs e confira as alterações. O código falhou? Volte à etapa 4 e repita os testes. Confira o aceite e salve a próxima ação. Falta evidência de algum CT? Mantenha a tarefa em aberto.](fluxos/entrega.svg)

Leia a coluna da esquerda de cima para baixo. À direita, confira o que fazer se houver uma dúvida ou um bloqueio. Se a SPEC aprovada já cobre a operação, vá à etapa 3.

**Exemplo da primeira sessão** — Comece na etapa 3 para [revisar a SPEC-001](#revisar-e-aprovar). Se for necessário [alterar a proposta](#alterar-uma-spec), volte à etapa 2.

Você pode [pausar e retomar](#pausar-e-retomar) em qualquer etapa. Se um teste ficou sem execução, registre o que falta para verificar o resultado.

## Criar uma funcionalidade

![Busque a ideia entre as FEATUREs e no backlog. Identifique os domínios, os riscos e os custos. Escolha uma operação que possa ser testada. Mudança de escopo? Apresente as opções ao proprietário antes de registrar a decisão.](fluxos/funcionalidade.svg)

1. `$orgfin-workflow` procura a ideia no [catálogo de funcionalidades](../features/INDEX.md) e no [backlog](../roadmap/BACKLOG.md). Se a capacidade já existe, reutilize o ID.
2. `$orgfin-architecture` e `$orgfin-integration` avaliam os domínios, consumidores, custos e riscos. Para uma nova interação, inclua `$orgfin-ux-design`.
3. Confira o que entra e o que fica fora da entrega. Se houver mudança de escopo ou arquitetura, apresente as opções ao proprietário. Após a decisão, registre a FEATURE ou a alteração na existente, o backlog e as referências afetadas.
4. Escolha a primeira operação testável e passe para [criar uma SPEC](#criar-uma-spec) ou [alterar uma existente](#alterar-uma-spec).

> $orgfin-workflow Quero repetir uma despesa anterior como rascunho. Verifique se isso já existe. Consulte $orgfin-architecture e $orgfin-integration para mapear impactos. Mostre opções, riscos de duplicidade e o menor recorte útil. Não altere o escopo nem escreva código.

**Resultado esperado** — Uma proposta com decisão pendente ou uma FEATURE identificada e um recorte autorizado. O exemplo é hipotético.

## Criar uma SPEC

![Confira os contratos e as decisões vigentes. Defina regras, exclusões e a TASK vinculada. Para cada regra, descreva CTs de sucesso e falha. A operação já tem SPEC? Abra a versão vigente e siga o roteiro de alteração.](fluxos/criar-spec.svg)

1. `$orgfin-specification` consulta o [índice de SPECs](../specs/INDEX.md), os contratos e as decisões vigentes. Se a operação já tem SPEC, abra essa versão.
2. Peça um rascunho com IDs livres para SPEC e TASK. O agente usa `new`, preenche o [template](templates/SPEC.md) e inclui o link no índice.
3. `$orgfin-integration` aponta as relações afetadas. O [especialista técnico](#escolher-o-especialista) detalha as regras. `$orgfin-testing` associa cada requisito a CTs de sucesso e falha com dados sintéticos.
4. Confira o resultado esperado, as exclusões e as pendências. Siga para [revisão e aprovação](#revisar-e-aprovar).

> $orgfin-specification Confira primeiro a SPEC-008 da FEATURE-03. Crie outro rascunho somente para uma operação distinta e autorizada. Reutilize PB-06, PB-01 e UX-01. Com $orgfin-financial e $orgfin-testing, cubra perda de resposta, reenvio da mesma intenção e acesso revogado. Mostre a TASK, os CTs e o que ainda precisa de decisão.

**Confira** — Com abertura de R$ 1.200,00 e despesa de R$ 50,00, recuperar a intenção deve deixar uma única despesa e saldo de R$ 1.150,00. É o [aceite previsto](../roadmap/V01.md), ainda sem resultado de execução.

## Alterar uma SPEC

![Descreva o que muda e quem usa a operação. Mantenha o ID e registre a versão e o histórico. Revise os CTs e reabra as tarefas afetadas. Antes de codificar Confira a aprovação da nova versão e quais evidências ainda valem.](fluxos/alterar-spec.svg)

1. `$orgfin-integration` localiza a versão vigente, os contratos, os consumidores e os testes. Peça uma comparação entre o comportamento atual e o desejado antes de editar.
2. `$orgfin-specification` atualiza o mesmo ID, a versão e o histórico. Preserve decisões anteriores. Se a mudança exigir nova decisão material, aguarde a validação do proprietário.
3. `$orgfin-testing` aumenta a revisão dos CTs cuja execução ou verificação mudou. Reabra as tarefas afetadas e preserve as evidências anteriores como histórico. Retire do estado vigente as evidências que ficaram desatualizadas.
4. Revise a nova versão. Confira a aprovação aplicável antes de voltar ao código.

> $orgfin-integration Analise a SPEC-001. Se a inicialização falhar depois de reservar a porta, qual requisito e quais testes precisam mudar? Liste os impactos sem editar.

Depois de escolher a abordagem, envie outra mensagem.

> $orgfin-specification Confira se o CT-004 da SPEC-001 já cobre essa falha. Se faltar alguma condição, proponha o ajuste. Preserve os IDs, registre a nova versão e mostre quais CTs mudaram e por quê. Não implemente ainda.

**Confira** — O agente deve mostrar a diferença entre versões e indicar quais testes continuam válidos. Criar outro ID para a mesma operação fragmentaria o histórico.

## Revisar e aprovar

![Revisar a SPEC e a cobertura dos CTs. A versão foi aprovada? Sim → Registre a decisão e a versão. Ainda não → Resolva bloqueios ou aguarde. Antes de implementar Confirme que a TASK está autorizada para a versão aprovada.](fluxos/aprovar.svg)

1. `$orgfin-review` confere a proposta contra as fontes aprovadas. `$orgfin-testing` procura requisitos sem teste, resultados vagos e falhas sem cobertura.
2. Resolva os bloqueios. Peça a versão exata e o resumo do que será aprovado. Se houver decisão nova, cabe ao proprietário tomá-la.
3. `$orgfin-specification` registra a decisão aplicável, o caminho do registro em `aprovacao` e o histórico. Confira o estado `aprovada` antes de iniciar a tarefa.

> $orgfin-review Revise a SPEC-001. Mostre a versão, os bloqueios e as decisões já cobertas pela ARQ-02. Separe o que impede o código das sugestões opcionais.

**Somente para o proprietário, depois de revisar.** Substitua os dois campos pelos dados reais.

> $orgfin-specification Aprovo [ID da SPEC] na versão [versão exata] para o recorte revisado. Registre a decisão e valide os vínculos. Aguarde meu pedido para implementar.

## Implementar e testar

![Confira a aprovação, a TASK e as dependências. Aplique a regra aprovada e revise as alterações. Registre o comando, a revisão e o resultado. Quando verificar a TASK? Só marque como verificada quando todos os CTs da SPEC passarem.](fluxos/implementar.svg)

1. `$orgfin-workflow` confirma versão aprovada, tarefa, dependências e critérios. Se houver bloqueio, volte à SPEC.
2. Escolha o especialista pela tabela abaixo. Peça a implementação do recorte e os testes correspondentes.
3. `$orgfin-testing` executa os CTs e registra comando, revisão e resultado. `$orgfin-review` verifica o diff e possíveis regressões. Se houver falha, corrija e repita os testes afetados.
4. Confira a evidência e [grave o ponto de retomada](#pausar-e-retomar). Nesta versão, a tarefa só pode ser marcada como `verificada` quando todos os CTs da SPEC passarem.

> $orgfin-workflow Confira se a TASK-0001 está liberada. Se estiver, use $orgfin-backend para implementar o bootstrap local aprovado e $orgfin-testing para executar os CTs. Se faltar aprovação, mostre o impedimento e pare antes de editar código.

### Escolher o especialista

![Identifique a camada e o recurso afetado. Use a tabela para ligar a mudança à especialidade. Informe a operação e o resultado esperado. Exemplo no desktop Para ajustar o espaçamento de um botão, comece por orgfin-react.](fluxos/especialista.svg)

| O que muda | Skill | Exemplo de pedido |
|---|---|---|
| Servidor Python | `$orgfin-backend` | “Teste a parada do servidor sem provedor de IA.” |
| Protobuf ou gRPC | `$orgfin-contracts` | “Confira compatibilidade de Money com os clientes.” |
| Banco e migrações | `$orgfin-database` | “Teste o isolamento ao reutilizar a conexão entre dois espaços.” |
| Saldo e lançamentos | `$orgfin-financial` | “Confira se o reenvio mantém uma única despesa.” |
| IA, memória do produto ou documentos | `$orgfin-ai` | “Verifique a consulta documental após revogação.” |
| Experiência e acessibilidade | `$orgfin-ux-design` | “Descreva o foco e a mensagem após erro de envio.” |
| Componentes React | `$orgfin-react` | “Verifique o formulário nos dois clientes.” |
| Electron, janela ou IPC | `$orgfin-electron` | “Revise quais operações o preload expõe à tela.” |
| CI e recuperação | `$orgfin-operations` | “Valide a esteira local sem publicar.” |

Em uma tela Electron, comece por UX para definir a interação, use React para os componentes e chame Electron se houver integração nativa, IPC ou ciclo de vida da janela. Um ajuste de espaçamento geralmente precisa apenas de React.

## Corrigir um erro

![Reproduzir a falha com dados sintéticos. O que precisa mudar? Código → Corrija e teste a regressão. Regra → Revise a SPEC antes do código. Depois da correção Repita os CTs afetados e registre a causa, o resultado e as pendências.](fluxos/erro.svg)

1. `$orgfin-testing` tenta reproduzir com dados sintéticos e identifica o CT. `$orgfin-integration` verifica quem mais pode ser afetado.
2. Se o código viola a SPEC vigente, peça ao especialista uma correção com teste de regressão. Se o resultado desejado muda a regra, [revise a SPEC](#alterar-uma-spec) primeiro.
3. `$orgfin-review` confere o diff e os resultados. Registre causa, correção e pendências.

> $orgfin-testing Investigue uma possível despesa duplicada após reconexão. Compare o resultado com PB-01 e PB-06. Se faltar implementação para reproduzir, identifique o cenário pendente. Não mude a regra para fazer o teste passar.

## Pausar e retomar

![Registre o avanço, o bloqueio e o próximo passo. Leia a memória global e a do escopo ativo. Compare o resumo com o diff e os testes recentes. Os registros divergem? Consulte o diário do escopo antes de repetir o trabalho.](fluxos/retomar.svg)

**Ao parar**, use `$orgfin-memory` para registrar um checkpoint, o ponto de retomada. Se uma integração mudou, `$orgfin-integration` atualiza também o mapa e a memória transversal. Se mudou a prioridade da entrega, atualize a memória global.

> $orgfin-memory Confira o diff e a última evidência. Registre no escopo ativo o que terminou, o que não foi testado, o bloqueio e uma próxima ação. Mostre o ID do evento salvo.

**Em outra conversa**, use o pedido da [primeira sessão](#primeira-sessão). Se o resumo sugerir trabalho já concluído, peça a reconciliação.

> $orgfin-memory Compare o resumo com o diário, a SPEC e as evidências. Explique a divergência antes de repetir qualquer etapa. Preserve o histórico.

## Acompanhar e fechar a entrega

![Compare os CTs atuais com o aceite da entrega. Confira os consumidores e o risco de regressão. Valide os resultados e salve o ponto de retomada. Só o harness passou? Registre os testes da aplicação como pendentes se não foram executados.](fluxos/fechar.svg)

- **Ver progresso** — “$orgfin-workflow Compare o que está verificado com os cenários da V0.1 e liste o que falta.”
- **Revisar mudanças** — “$orgfin-review Revise meu diff local. Priorize isolamento, saldo e consumidores afetados. Indique arquivo, linha e impacto.”
- **Avaliar o aceite** — “$orgfin-operations Rode a validação local. Com $orgfin-testing, separe os testes do harness dos testes reais da aplicação. Liste impedimentos ao aceite sem publicar.”

Use o [checklist SDD](SDD.md#checklist-de-fechamento) antes de concluir. Uma validação estrutural aprovada não comprova o funcionamento da aplicação.

## Terminal em um minuto

![Liste as tarefas e as pendências do projeto. Confira a SPEC vinculada e os cenários de teste. Verifique a estrutura dos vínculos e das memórias. Na raiz do projeto Use python3 tools/harness.py antes de cada comando acima.](fluxos/terminal.svg)

Na raiz do repositório, use Python 3.11 ou superior. O harness usa a biblioteca padrão. Gravação de memória e testes usam bloqueio local em macOS ou Linux.

| Consulta | Comando |
|---|---|
| Ver tarefas e pendências | `python3 tools/harness.py status` |
| Retomar o projeto | `python3 tools/harness.py resume` |
| Retomar o módulo | `python3 tools/harness.py resume foundation` |
| Consultar a memória transversal | `python3 tools/harness.py resume integration` |
| Ver tarefa e cenários | `python3 tools/harness.py trace TASK-0001` |
| Encontrar consumidores mapeados | `python3 tools/harness.py impact PB-06` |
| Consultar um componente | `python3 tools/harness.py impact Financial` |
| Ver a sequência da despesa | `python3 tools/harness.py flow FLOW-001` |
| Conferir vínculos e memória | `python3 tools/harness.py validate` |
| Executar testes do harness | `python3 -B tools/test_harness.py` |
| Conferir documentação, harness e esteira local | `bash ci/validate.sh` |
| Ver argumentos | `python3 tools/harness.py checkpoint --help` |

Em `impact PB-06`, espere Desktop → Financial, RecordExpense e FLOW-001. A relação está planejada. O mapa inicial cobre parte da V0.1. Uma consulta sem resultado pede investigação nas fontes.

## Exemplos de escrita

![Confira se os IDs de SPEC e TASK estão livres. Crie o rascunho e confira o vínculo com a tarefa. Grave o avanço e releia o resumo do escopo. Primeiro evento? Use inicio apenas no primeiro registro. Depois, use o último ID do escopo.](fluxos/escrita.svg)

**Use uma cópia descartável para treinar.** Os IDs abaixo são exemplos. Confira se estão livres e substitua o conteúdo pelos fatos da sessão.

```bash
python3 tools/harness.py new exemplo SPEC-990 TASK-0990 "Exemplo isolado de treinamento"
python3 tools/harness.py trace SPEC-990
```

Isso cria um rascunho em docs/specs/exemplo em uma cópia descartável. Para a despesa real, consulte [SPEC-008](../specs/financial/SPEC-008.md). Complete o [roteiro SDD](SDD.md) e inclua a SPEC no [índice](../specs/INDEX.md). Para abrir a memória desse novo escopo, use `inicio` uma única vez como predecessor.

```bash
python3 tools/harness.py checkpoint exemplo --after inicio --id EVT-001 \
  --referencia "SPEC-990 v0.1.0 · TASK-0990" \
  --feito "Criado rascunho de treinamento." \
  --validacao "Testes ainda não executados." \
  --pendente "Detalhar a perda da resposta." \
  --proxima "Confrontar PB-01 com UX-01 antes de codificar."
python3 tools/harness.py resume exemplo
```

Para o evento seguinte, use o último ID lido em `--after` e outro ID em `--id`. Se outra sessão avançou, releia e concilie os fatos. Repetir o mesmo evento com os mesmos campos é seguro.

**Se o resumo divergir do log**, compare os arquivos com o Git e confira o último evento. Se o log estiver correto e o último ID for EVT-001, `python3 tools/harness.py rebuild exemplo --after EVT-001` substitui somente MEMORY.md. Se a informação do log ficou obsoleta, registre a correção em novo checkpoint. Preserve edições externas antes de reconstruir.

## Histórico do guia

- 0.6 · 31/12/2026 · Exemplos ajustados à migração e aos IDs já reservados.
- 0.5 · 31/12/2026 · Implementação e testes em etapas distintas. Cada roteiro destaca uma verificação ou um exemplo prático.
- 0.4 · 31/12/2026 · Visão geral em cinco etapas e fluxos curtos para cada ação.
- 0.3 · 31/12/2026 · Fluxograma da entrega com aprovação, correções e exemplo da SPEC-001.
- 0.2 · 31/12/2026 · Primeira sessão guiada, escolha de skills e roteiros por situação. Comandos do harness preservados.
- 0.1 · 31/12/2026 · Exemplos de pedidos, consultas e gravação de memória.
