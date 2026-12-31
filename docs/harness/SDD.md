# Operação do harness v0.1

31/12/2026 · [Guia rápido](GUIA.md) · [Template](templates/SPEC.md) · [Exemplo](../specs/foundation/SPEC-001.md) · [Especialistas](../../.agents/skills/README.md)

## Escolha o esforço pelo risco

| Tipo | Procedimento |
|---|---|
| R0 · consulta | Consulte fontes e responda sem edições ou checkpoints. |
| R1 · ajuste isolado sem mudança de comportamento | Edite o mínimo e confira o diff e os links ou testes aplicáveis. |
| R2 · comportamento especificado | Localize ou crie a SPEC, confira aceite, vincule TASK e CTs, execute testes e registre resultado. |
| R3 · dinheiro, autorização, persistência ou contrato | Acrescente análise de impacto, falhas parciais, privacidade, regressão e revisão das fronteiras afetadas. |
| R4 · decisão material de escopo, arquitetura, custo ou disponibilidade | Explique riscos e alternativas. Aguarde decisão do proprietário para o recorte afetado. Preserve a decisão anterior. |

Classifique pelo efeito real. A solicitação de análise ou planejamento limita a execução. Um ajuste reversível coberto por decisão vigente pode ser detalhado no recorte sem pedir nova aprovação da mesma decisão.

## Abrir e revisar uma SPEC

1. Leia o topo do [estado](../PROJECT_STATUS.md), o [índice](../INDEX.md) e a [retomada global](../development/MEMORY.md). Abra o escopo afetado e as fontes relevantes. Consulte a [revisão arquitetural](../architecture/REVIEW.md) junto da ARQ. Em conflito, verifique decisões sucessoras e registre a dúvida material antes de implementar.
2. Consulte `trace`, o [catálogo](../specs/INDEX.md) e o [mapa](../integration/INDEX.md). Use `new` apenas para novo recorte. Os IDs SPEC e TASK são globais e imutáveis. FR, NFR, QL e CT são locais, por exemplo `SPEC-001/CT-002`. Referencie as RN existentes sem renumerá-las.
3. Complete o bloco YAML em sintaxe JSON para dispensar dependências. Use caminhos da raiz em `fontes`, IDs REL em `relacoes` e nomes abaixo em `extensoes`. Descreva cada TASK no corpo com objetivo, arquivos, dependências, critérios e bloqueios. Reserve `pendencias` para decisões bloqueantes. Registre melhorias futuras no backlog pertinente.
4. Para cada requisito defina pelo menos um CT independente com precondições, dados sintéticos, ação, resultado observável, limpeza e dependências simuladas. Defina também as falhas. A revisão do CT começa em 1 e sobe quando mudar execução ou verificação. Conserve IDs retirados no histórico.
5. Use `rascunho`, `revisao`, `aprovada` ou `substituida`. Antes de aprovar remova instruções do template, feche bloqueios e informe `aprovacao` com caminho do registro da decisão aplicável. Confira o alcance da aprovação com o proprietário quando houver decisão nova. O roteiro da versão não aprova detalhes ausentes.
6. Atualize versão e histórico com data, motivo, escopo da alteração, CTs e compatibilidade. Use major para quebra, minor para ampliação compatível e patch para correção. Registre mudanças de estado mesmo com versão mantida. Ao revisar uma versão aprovada, preserve o que está implementado no histórico, reavalie a aprovação, retire evidência antiga do estado vigente e reabra as tarefas afetadas.

## Extensões por impacto

Acrescente à SPEC somente os blocos pertinentes. Use as perguntas como roteiro de preenchimento.

| Nome | O que registrar |
|---|---|
| financial | Quais partidas, moeda, precisão, data, intenção, reversão e reconciliação do saldo? |
| database | Qual MD, proprietário, chave por workspace, RLS, migração e teste de isolamento? |
| contracts | Qual PB, consumidor, numeração, compatibilidade, erro e retomada? |
| security | Quem autoriza qual recurso, quando revalida e como testar revogação? |
| desktop | Qual operação no preload, origem IPC, responsabilidade do main, sessão e recuperação? |
| ux | Qual UX, foco, leitor de tela, estados de erro e confirmação? |
| ai | Quais fontes autorizadas, perfis, cotas, validação no servidor e comportamento sem provedor? |
| async | Quem dispara, revalida, deduplica e retoma o trabalho interrompido? |
| operations | Como iniciar, observar, encerrar e recuperar sem vazar dados ou publicar? |
| performance | Qual carga sintética, ambiente, indicador e critério mensurável aprovado? |

## Executar, testar e registrar

Estados de tarefa disponíveis são `planejada`, `bloqueada`, `execucao`, `validacao`, `verificada` e `cancelada`. Use a versão aprovada para execução. Preserve a versão anterior e a justificativa de cancelamentos ou substituições. Atualize apenas os artefatos impactados.

Ao testar, grave no arquivo do teste o marcador exato, por exemplo `# SPEC-001 CT-001 rev=1`. Registre a execução real em um arquivo JSON local e aponte `evidencia` na SPEC para esse arquivo. Use o [modelo de relatório](templates/evidencia.json). Preencha data, comando, código de saída e resultado por CT. Registre falhas e ignorados. Inclua em `arquivos` o SHA-256 de cada teste e dos artefatos exercitados. No macOS use `shasum -a 256 caminho`. Nunca grave segredos, dados reais ou saída bruta privada.

Nesta versão a verificação é por SPEC inteira. Para marcar tarefa como `verificada`, todos os CTs da versão devem passar. O validador confere referências, revisões, marcadores e hashes declarados. O agente executa a suíte e confere os resultados antes de registrar. A ferramenta não executa comandos vindos do relatório, não autentica o autor da aprovação e não mede a qualidade das asserções.

## Checklist de fechamento

- [ ] Objetivo, exclusões, decisões vigentes e pendências estão coerentes.
- [ ] Relações, consumidores, erros e testes de regressão foram revisados.
- [ ] Cada requisito tem CT e revisão atual. Só há evidência da execução realmente feita.
- [ ] `python3 tools/harness.py validate` e verificações aplicáveis foram executadas e os resultados informados.
- [ ] Versão, histórico, índices e estado do projeto refletem a alteração relevante.
- [ ] O próximo passo foi conferido contra o último resultado antes de gravar o checkpoint.

## Memória de médio e longo prazo

Use `resume` para estado curto, o diário do escopo para reconstruir decisões e tentativas, e as SPECs, ADRs, revisões e Git para conhecimento duradouro. Uma sessão curta de consulta dispensa registro. Após avanço relevante ou bloqueio, publique um evento por escopo afetado usando o [exemplo de checkpoint](GUIA.md). Mantenha a coordenação global resumida e use referências para o detalhe. Guarde uma lição duradoura na fonte adequada, com evidência e condições de validade.

O ID do evento é único dentro de cada escopo. O diário guarda um objeto JSON por entrada em Markdown, com hora local e predecessor. O gravador usa bloqueio do diretório, verifica o último ID e substitui cada arquivo individualmente. Se houver interrupção entre arquivos, confira o diário e use `rebuild`. Não edite o resumo à mão. A ferramenta verifica a coerência do resumo com o evento, mas não detecta todas as contradições semânticas entre texto e código. Ao retomar, confronte a próxima ação com o diff e a evidência mais recente.
