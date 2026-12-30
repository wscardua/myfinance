# MyFinance · Guia do projeto

**Contratos Protobuf detalhados em andamento** · v1.82 · 30/12/2026 · [Índice](INDEX.md)

Comece pelo [estado do projeto](PROJECT_STATUS.md) para identificar a decisão atual. A [visão do produto](PROJECT_OVERVIEW.md) delimita os objetivos e o escopo.

## Produto

- [Catálogo das 32 funcionalidades](features/INDEX.md)
- [Decisões de refinamento funcional](features/PENDING.md)
- [Revisão aprovada da etapa 5](features/REVIEW.md)
- [Glossário](GLOSSARY.md)

## Regras de negócio

- [Etapa 6 · Cinco blocos](business-rules/INDEX.md)
- [Revisão de encerramento da etapa 6](business-rules/REVIEW.md)
- [Bloco 1 · Núcleo financeiro](business-rules/01-nucleo-financeiro.md)
- [Bloco 2 · Planejamento](business-rules/02-planejamento.md)
- [Bloco 3 · Inteligência artificial](business-rules/03-inteligencia-artificial.md)
- [Bloco 4 · Documentos e automações](business-rules/04-documentos-automacoes.md)
- [Bloco 5 · Administração e governança](business-rules/05-administracao-governanca.md)

## Modelagem física dos dados

- [Etapa 7 · Escopo e sequência de trabalho](data-model/INDEX.md)
- [MD-01 · Chaves e integridade por workspace](data-model/01-chaves.md)
- [MD-02 · Vínculos e acesso a recursos restritos](data-model/02-acesso.md)
- [MD-03 · Papéis por escopo e sessões](data-model/03-papeis-sessoes.md)
- [MD-04 · Integridade dos lançamentos financeiros](data-model/04-lancamentos.md)
- [MD-05 · Contas financeiras, contas contábeis e saldos](data-model/05-contas.md)
- [MD-06 · Precisão decimal na persistência](data-model/06-precisao.md)
- [MD-07 · Posições de criptoativos por carteira](data-model/07-criptoativos.md)
- [MD-08 · Cotações públicas e privadas](data-model/08-cotacoes.md)
- [MD-09 · Contas a pagar e a receber](data-model/09-compromissos.md)
- [MD-10 · Cartões, parcelas e revisões de faturas](data-model/10-faturas.md)
- [MD-11 · Histórico de simulações salvas](data-model/11-simulacoes.md)
- [MD-12 · Orçamentos, projetos e metas](data-model/12-planejamento.md)
- [MD-13 · Metadados por tipo de documento](data-model/13-metadados.md)
- [MD-14 · Trechos e vetores entre gerações de busca](data-model/14-geracoes.md)
- [MD-15 · Memórias da IA e suas fontes](data-model/15-memorias.md)
- [MD-16 · Consumo e saldo das cotas de IA](data-model/16-consumo-ia.md)
- [MD-17 · Indicadores e agregações do dashboard](data-model/17-indicadores.md)
- [MD-18 · Filas e histórico de execução](data-model/18-filas.md)
- [MD-19 · Auditoria e retenção](data-model/19-auditoria.md)
- [MD-20 · Configurações administrativas e cotas](data-model/20-configuracoes.md)
- [Etapa 7 · Revisão transversal](data-model/REVIEW.md)

## Contratos Protobuf e gRPC

- [Etapa 8 · Escopo e sequência de trabalho](contracts/INDEX.md)
- [PB-01 · Consulta de gravações após perda de conexão](contracts/01-gravacoes.md)
- [PB-02 · Conflitos de edição e releitura](contracts/02-conflitos.md)
- [PB-03 · Paginação e estabilidade das listas](contracts/03-paginacao.md)
- [PB-04 · Compatibilidade dos clientes e tipos comuns](contracts/04-compatibilidade.md)
- [PB-05 · Sessões e abertura do workspace](contracts/05-sessoes.md)
- [PB-06 · Operações financeiras de escrita](contracts/06-operacoes.md)
- [PB-07 · Confirmação de importações por lote](contracts/07-importacoes.md)
- [PB-08 · Conciliação de múltiplos movimentos](contracts/08-conciliacao.md)
- [PB-09 · Prévia de pagamentos, recebimentos e faturas](contracts/09-liquidacoes.md)
- [PB-10 · Avaliação da carteira de criptoativos](contracts/10-carteira.md)
- [PB-11 · Movimentações de criptoativos em etapas](contracts/11-movimentacoes.md)
- [PB-12 · Antecipação de parcelas do cartão](contracts/12-antecipacao.md)
- [PB-13 · Fluxo de caixa e comparação de cenários](contracts/13-projecoes.md)
- [PB-14 · Retomada do envio de documentos](contracts/14-envios.md)
- [PB-15 · Busca, trechos e abertura de documentos](contracts/15-consulta-documental.md)
- [PB-16 · Entrega de respostas do assistente](contracts/16-respostas.md)
- [PB-17 · Revisão da configuração inicial](contracts/17-configuracao.md)
- [PB-18 · Ferramentas MCP do usuário e da administração](contracts/18-ferramentas.md)
- [PB-19 · Recuperação de tarefas e notificações](contracts/19-reconexao.md)
- [PB-20 · Protocolos de suporte e sugestões](contracts/20-solicitacoes.md)
- [PB-21 · Indicadores e privacidade do feedback de IA](contracts/21-feedback.md)
- [PB-22 · Disponibilidade dos indicadores do dashboard](contracts/22-dashboard.md)
- [PB-23 · Edição de cadastros por campo](contracts/23-cadastros.md)
- [PB-24 · Prévia de mesclagem de categorias e fornecedores](contracts/24-mesclagem.md)
- [PB-25 · Arquivamento com pendências](contracts/25-arquivamento.md)
- [PB-26 · Classificação em lote com pendências](contracts/26-classificacao.md)
- [PB-27 · Alterações programadas em recorrências](contracts/27-recorrencias.md)
- [PB-28 · Crédito identificado antes da saída](contracts/28-transferencias.md)
- [PB-29 · Fechamento de conta com pendências](contracts/29-fechamento.md)
- [Etapa 8 · Cobertura do catálogo](contracts/COVERAGE.md)

## Arquitetura

- [ARQ-01 — Arquitetura da solução](architecture/ARQ-01-solution.md)
- [ARQ-02 — Arquitetura do backend](architecture/ARQ-02-backend.md)
- [ARQ-03 — Comunicação e contratos gRPC](architecture/ARQ-03-grpc.md)
- [ARQ-04 — Arquitetura de dados](architecture/ARQ-04-data.md)
- [ARQ-05 — Motor financeiro](architecture/ARQ-05-financial.md)
  - [Revisão aprovada das 36 questões](architecture/ARQ-05-review.md)
- [ARQ-06 — Arquitetura de inteligência artificial](architecture/ARQ-06-ai.md)
  - [Revisão aprovada das 35 decisões](architecture/ARQ-06-review.md)
- [ARQ-07 — Memória e personalização](architecture/ARQ-07-memory.md)
  - [Revisão aprovada das 23 decisões](architecture/ARQ-07-review.md)
- [ARQ-08 — Arquitetura documental e RAG](architecture/ARQ-08-documents.md)
  - [Revisão aprovada das 30 decisões](architecture/ARQ-08-review.md)
- [ARQ-09 — Eventos e processamento assíncrono](architecture/ARQ-09-events.md)
  - [Revisão aprovada das 30 decisões](architecture/ARQ-09-review.md)
- [ARQ-10 — Segurança e privacidade](architecture/ARQ-10-security.md)
  - [Revisão aprovada das 62 decisões](architecture/ARQ-10-review.md)
- [ARQ-11 — Arquitetura dos clientes](architecture/ARQ-11-clients.md)
  - [Revisão aprovada das 150 decisões](architecture/ARQ-11-review.md)
- [ARQ-12 — Infraestrutura e operações](architecture/ARQ-12-operations.md)
  - [Revisão aprovada das 3 decisões](architecture/ARQ-12-review.md)
- [Estrutura local de CI/CD](../ci/README.md)

## Decisões e acompanhamento

- [ADRs e alternativas](adr/INDEX.md)
- [REV-01 a REV-12 e sequência de entregas preliminar](architecture/REVIEW.md)
- [L01 a L15 e critérios propostos de verificação](architecture/GAPS.md)
- [Estratégia preliminar de IA](ai/STRATEGY.md)
- [Perfis documentais por tipo](ai/PROFILES.md)
- [Instruções para agentes](../AGENTS.md)
