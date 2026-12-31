# Revisão intermediária

**REV-01 a REV-12 aprovadas** · v1.2 · 31/12/2026 · [Índice](../INDEX.md)

O proprietário aprovou os 12 ajustes com as ressalvas abaixo em 26/12/2026. O registro complementa as ARQ-01 a ARQ-04. A aprovação define diretrizes e conserva as [lacunas](GAPS.md) para detalhamento.

## REV-01 — Consolidar os workers inicialmente

Manter processos separados para servidor, agendador e embeddings. Limitar a concorrência por fila e reservar capacidade para tarefas prioritárias. A [ARQ-12.01](../adr/ADR-386.md) confirmou a proposta de uma EC2 com Docker Compose em 29/12/2026.

Distribuição inicial aprovada

```text
EC2
└── Docker Compose
    ├── application-server
    ├── background-worker
    ├── scheduler
    └── embedding-service
```

**Worker com filas lógicas distintas**

- Documentos.
- Importações.
- IA.
- Automações.
- Eventos.
- Notificações.

Separar os processos posteriormente conforme as métricas.

## REV-02 — Complexidade proporcional ao módulo

Preservar contratos, autorização e isolamento mesmo nos módulos reduzidos. Evitar camadas sem regra de negócio correspondente.

Ajustar o desenho à complexidade das regras.

**Módulos simples**

- Tags.
- Fornecedores.
- Configurações.

**Módulos intermediários**

- Contas.
- Categorias.
- Documentos.

**Módulos complexos**

- Transações.
- Cartões.
- Câmbio.
- Planejamento.

Aplicar DDD e padrões arquiteturais na profundidade adequada.

## REV-03 — Propriedade das responsabilidades

Cada domínio expõe contratos públicos. Por exemplo, Planning calcula a projeção, Intelligence a explica e Automation entrega o alerta.

**Financial**

- Saldos e operações financeiras.

**Planning**

- Projeções e simulações.

**Documents**

- Extração, documentos e indexação documental.

**Analytics**

- Indicadores e padrões.

**Intelligence**

- Memória, contexto, interpretação e orquestração.

**Automation**

- Agendamentos e entrega de notificações.

**Administration**

- Configurações e governança.

**Identity**

- Identidade e autorização.

Evitar regras duplicadas entre módulos.

## REV-04 — Permissões por recurso

Aprovação estrutural. A ARQ-10 define a granularidade da V1.0. Aplicar também aos dados derivados, indicadores, memórias, trechos recuperados e notificações.

Além do workspace, preparar a arquitetura para permissões
**granulares por recurso**

- Conta.
- Documento.
- Projeto.
- Outros recursos.

Um workspace compartilhado poderá conter documentos privados.

A IA e o RAG deverão respeitar as mesmas permissões,
inclusive ao consultar memórias e produzir respostas.

## REV-05 — Funcionamento degradado sem LLM externo

Preservar a busca textual. A busca vetorial depende do serviço de embeddings. Tratar falhas externas separadamente. O cliente continua conectado ao servidor.

O sistema deverá continuar realizando as funções determinísticas
mesmo com provedores de IA indisponíveis.

**Preservar**

- Transações.
- Saldos.
- Cartões.
- Orçamentos.
- Projeções determinísticas.
- Regras aprendidas.
- Busca vetorial local.
- Alertas determinísticos.

Funcionalidades generativas poderão ficar temporariamente
indisponíveis.

## REV-06 — Governança dos recursos computacionais

Coordenar o orçamento de conexões e os limites de CPU e memória. Medir o impacto de OCR e reindexação sobre operações interativas antes de fixar limites.

- Pools de conexão coordenados.
- Limites de concorrência por tarefa.
- Limites de processamento por workspace.
- Timeouts.
- Retenção e limpeza.
- Monitoramento de tabelas.
- Prioridade das operações financeiras sobre background.
- Monitoramento da busca vetorial.

## REV-07 — Versionamento de configurações críticas

Associar cada execução às versões efetivas. Isso permite auditoria, sem garantia de reprodução exata de saídas generativas.

- Prompts.
- Modelos.
- Embeddings.
- Perfis documentais.
- Estratégias de recuperação.
- Classificações.
- Fórmulas de saúde financeira.
- Políticas de projeção.
- Roteamento de LLM.
- Critérios de análise comportamental.

Preservar as versões associadas às análises realizadas.

Não permitir que invariantes financeiras sejam alteradas
livremente por configurações administrativas.

## REV-08 — Ampliação da idempotência

Distinguir nova tentativa de nova intenção por operação. Para efeitos externos, considerar as garantias do provedor e a possibilidade de reentrega.

**Aplicar também a**

- Importações.
- Uploads.
- Indexações.
- Recorrências.
- Eventos.
- Notificações.
- Tarefas com efeitos persistentes.
- Confirmações de ações de IA.

## REV-09 — Benchmark do BGE-M3

Medir também P50, P95, P99, Recall@K, Precision@K, MRR e impacto nas operações simultâneas com documentos representativos em português. Sem resultados até o momento.

**Medir**

- Memória real.
- Latência.
- CPU.
- Throughput.
- Concorrência.
- Custo total de infraestrutura.

Comparar com alternativas externas antes de dimensionar a EC2.

## REV-10 — Cadastros globais e personalizados

Aprovação do princípio. Favorecer fornecedores por workspace e impedir publicação automática de dados privados. Refinar instituições e demais entidades individualmente.

**Definir regras para separar**

- Categorias globais e personalizadas.
- Instituições financeiras globais e personalizadas.
- Fornecedores.
- Regras de classificação.
- Configurações específicas.

Evitar que uma alteração administrativa sobrescreva as
personalizações dos usuários.

## REV-11 — Versões intermediárias utilizáveis

Aprovação da entrega incremental. Incluir segurança, auditoria, isolamento e testes desde a V0.1. A V0.9 reforça esses controles. A sequência original está preservada abaixo.

Não retirar funcionalidades adicionais neste momento.

**Organizar a implementação progressivamente**

- V0.1 — Fundação técnica, autenticação e administração.
- V0.2 — Núcleo financeiro e multimoedas.
- V0.3 — Cartões, recorrências e compromissos.
- V0.4 — Importação e classificação inteligente.
- V0.5 — Gestão documental e RAG.
- V0.6 — Planejamento e simulações.
- V0.7 — Assistente e memória.
- V0.8 — Análise comportamental, saúde e alertas.
- V0.9 — Integração, segurança e desempenho.
- V1.0 — Primeira versão consolidada.

**Atualização de 31/12/2026.** O [roadmap aprovado](../roadmap/INDEX.md) substitui a sequência preliminar. A V0.1 inclui o primeiro fluxo financeiro em BRL. A V0.2 amplia o núcleo e inclui multimoedas e criptoativos. Preservar os controles desde a V0.1.

A infraestrutura compartilhada de IA deverá começar antes
da V0.4.

## REV-12 — Documentação modular e versionada

Registrar decisões, alternativas, dependências e mudanças no Git. Manter o índice e as instruções para agentes atualizados.

Formalizar toda a documentação do projeto.

Evitar um único documento gigante.

Preparar documentação para consumo por agentes de programação.

Criar um índice e arquivos separados por responsabilidade.
