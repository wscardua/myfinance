# Instruções para agentes do orgfin4u

Trabalhe em português brasileiro. Comece por [estado do projeto](docs/PROJECT_STATUS.md) e use o [índice](docs/INDEX.md) para selecionar os documentos da tarefa.

## Harness local v0.1

- Use o topo vigente do estado e o índice para carregar só o contexto necessário. Consulte o [guia rápido](docs/harness/GUIA.md) e escolha as [skills locais](.agents/skills/README.md) pelo impacto. Leia o SKILL.md pertinente mesmo quando o cliente não oferecer ativação automática.
- Para retomar, execute `python3 tools/harness.py resume` e consulte o escopo ativo. Confira o diff, a SPEC e a última evidência. Priorize a solicitação atual. Consultas e planos sem edição dispensam checkpoints.
- Siga o [roteiro SDD](docs/harness/SDD.md) por risco. Antes de mudar contratos ou atravessar domínios, consulte `python3 tools/harness.py impact PB-06` substituindo PB-06 pelo alvo e revise os consumidores reais.
- Após avanço relevante, valide com `python3 tools/harness.py validate`, registre o checkpoint do escopo e confira a retomada. Atualize a coordenação global quando mudar a prioridade e a memória de integração quando afetar relações. Não inclua arquivos do modelo externo.

## Fluxo de decisão

- Preserve os IDs FEATURE, ARQ, ADR, REV e L. Consulte a arquitetura relevante junto com a [revisão aprovada](docs/architecture/REVIEW.md).
- Diferencie requisitos confirmados, propostas, exemplos, pendências e escopo futuro. Explicite riscos e alternativas antes de recomendar alterações.
- Aguarde validação do proprietário antes de avançar de arquitetura. Não implemente software antes da conclusão da arquitetura e especificação, salvo pedido explícito.
- Registre novas aprovações e suas consequências nos documentos afetados. Atualize histórico, versão, estado e links. Preserve a decisão anterior ao substituí-la.
- Verifique links relativos, totais do catálogo e consistência de status. Cite as verificações realizadas. Não invente resultados de testes, preços ou disponibilidade de modelos.

## Restrições do produto

- Mantenha cálculos no motor financeiro e valide no servidor as propostas da IA. Mudanças financeiras sugeridas exigem confirmação do usuário.
- Preserve precisão decimal, moedas e valores históricos liquidados. Não misture previsões ou simulações com movimentações efetivas.
- Aplique autorização do workspace e do recurso também a workers, memórias e recuperação documental. Mantenha conteúdo privado e credenciais fora do repositório.
- Respeite os contratos públicos dos oito domínios e os perfis documentais por tipo. Justifique serviços adicionais com necessidade, impacto operacional e custo.
