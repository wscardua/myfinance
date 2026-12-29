# ARQ-01 — Arquitetura da solução

**Aprovada conceitualmente** · v1.1 · 29/12/2026 · [Índice](../INDEX.md)

Aplicar com a [revisão aprovada](REVIEW.md) e os [ADRs](../adr/INDEX.md). Exemplos, candidatos e valores preliminares continuam sujeitos a validação.

**Decisões consolidadas**

1. Arquitetura client-server.
2. Funcionamento exclusivamente conectado ao servidor inicialmente.
3. Clientes leves.
4. Todas as regras de negócio no servidor.
5. Toda a inteligência no servidor.
6. Monólito modular Python.
7. Workers independentes do processo principal.
8. Arquitetura orientada a eventos.
9. PostgreSQL compartilhado.
10. Isolamento lógico por workspace.
11. Amazon S3 em produção.
12. Emulação de S3 local em desenvolvimento.
13. IA desacoplada, extensível e independente de provedor.
14. Fila persistente no PostgreSQL.
15. Código-base único do backend.
16. AWS como ambiente de produção.
17. Amazon Bedrock como provedor suportado prioritário.
18. BAAI/bge-m3 como modelo self-hosted para embeddings.

O sistema não funcionará offline em relação ao servidor.

Em desenvolvimento local, a indisponibilidade da internet não
deverá impedir operações que não necessitem de serviços externos.

Não haverá banco financeiro embarcado no cliente.

O cliente poderá utilizar cache temporário para apresentação.

## 6.1. Componentes

- Electron Desktop.
- Portal administrativo web.
- Mobile futuro.
- Application Server.
- Task Workers.
- Scheduler.
- PostgreSQL.
- pgvector.
- Amazon S3.
- Embedding Runtime.
- Provedores externos de IA.
- Fontes de cotações.
- Comunicações e notificações.

## 6.2. Oito grandes domínios aprovados

1. Financial Engine
   Contas, transações, transferências, cartões,
   categorias, fornecedores, recorrências, importação,
   conciliação e multimoedas.

2. Planning Engine
   Orçamentos, fluxo de caixa, metas, projetos e simulações.

3. Intelligence Engine
   Orquestração, LLMs, ferramentas, classificação,
   personalização, memória e contexto.

4. Document Engine
   Documentos, OCR, extração, metadados, RAG,
   indexação e recuperação.

5. Analytics Engine
   Dashboard, indicadores, padrões comportamentais,
   saúde financeira e agregações.

6. Automation Engine
   Eventos, tarefas periódicas, alertas,
   notificações e automações.

7. Identity Engine
   Usuários, autenticação, workspaces e permissões.

8. Administration Engine
   Configurações, provedores, modelos, quotas,
   feature flags e governança.

Esses domínios são separações lógicas dentro do mesmo backend.

Não utilizar microsserviços inicialmente.

## 6.3. Infraestrutura DEV

- Computador local do proprietário.
- Docker Compose.
- PostgreSQL local já existente ou container dedicado.
- Banco e usuário exclusivos da aplicação.
- pgvector.
- Emulador S3.
- LocalStack como candidato inicial.
- Backend Python.
- Workers Python.
- Scheduler.
- BGE-M3 self-hosted.
- Bedrock real para testes quando necessário.
- Mocks de IA para testes automatizados.
- Ollama ou LM Studio como possibilidades adicionais.

A cobertura e as condições de licenciamento do emulador S3
precisam ser validadas antes da escolha definitiva.

## 6.4. Infraestrutura PRD

O usuário determinou que a AWS será utilizada de maneira
simples e econômica inicialmente.

**Estrutura**

- Uma instância RDS PostgreSQL.
- pgvector no PostgreSQL.
- Amazon S3 privado.
- AWS Bedrock.
- Uma EC2 com Docker Compose para hospedagem inicial.
- IAM e VPC para segurança e conectividade.
- BGE-M3 executado na infraestrutura da aplicação.

A proposta original de uma EC2 foi aprovada na [ARQ-12.01](../adr/ADR-386.md). O dimensionamento depende dos testes de carga e do benchmark da REV-09.

**Não utilizar inicialmente**

- Amazon SQS.
- Amazon SNS como infraestrutura central de eventos.
- Amazon EventBridge.
- Redis.
- RabbitMQ.
- Kubernetes.
- ECS/Fargate.
- DynamoDB.
- OpenSearch.
- Banco vetorial independente.
- Data warehouse adicional.

Não utilizar inicialmente Bedrock Agents ou Knowledge Bases
como dependências centrais do produto.

Manter a orquestração e o RAG sob controle da aplicação.

A infraestrutura deverá evoluir conforme métricas reais.

Alta disponibilidade não está prevista inicialmente.

## 6.5. Eventos conceituais

- AccountCreated
- TransactionCreated
- TransactionUpdated
- TransactionReversed
- TransactionReconciled
- TransferCompleted
- ClassificationCorrected
- DocumentUploaded
- DocumentIndexed
- GoalCreated
- MilestoneReached
- BudgetExceeded
- RecommendationRejected
- ExchangeRateUpdated

Utilizar Transactional Outbox para eventos críticos.
