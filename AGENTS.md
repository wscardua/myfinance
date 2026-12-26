# Instruções para agentes do MyFinance

Trabalhe em português brasileiro. Comece por [estado do projeto](docs/PROJECT_STATUS.md) e use o [índice](docs/INDEX.md) para selecionar os documentos da tarefa.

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
