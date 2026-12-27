# ARQ-02 — Arquitetura do backend

**Aprovada conceitualmente** · v1.1 · 27/12/2026 · [Índice](../INDEX.md)

Aplicar com a [revisão aprovada](REVIEW.md) e os [ADRs](../adr/INDEX.md). Exemplos, candidatos e valores preliminares continuam sujeitos a validação.

1. Monorepo.
2. DDD pragmático e arquitetura hexagonal.
3. Oito domínios de negócio.
4. Casos de uso centralizados.
5. Injeção de dependências explícita.
6. Repository e Unit of Work.
7. Processos especializados do mesmo código-base.
8. Padronização de erros gRPC.
9. Configurações hierárquicas.
10. Testes automatizados e avaliações de IA.
11. Padronização do desenvolvimento Python.

## 7.1. Estrutura proposta do monorepo

O [ADR-236](../adr/ADR-236.md) acrescenta a biblioteca de apresentação compartilhada entre desktop e administração. A divisão e os nomes dos pacotes abaixo são exemplos.

```text
finance-platform/
├── apps/
│   ├── desktop/
│   ├── admin/
│   └── mobile/
├── backend/
│   ├── src/
│   │   └── finance/
│   │       ├── bootstrap/
│   │       ├── core/
│   │       ├── modules/
│   │       ├── shared/
│   │       ├── transport/
│   │       ├── infrastructure/
│   │       └── processes/
│   ├── migrations/
│   ├── tests/
│   └── pyproject.toml
├── contracts/
│   └── proto/
├── packages/
│   ├── generated-clients/
│   ├── ui/
│   ├── design-tokens/
│   └── icons/
├── infrastructure/
│   ├── docker/
│   ├── localstack/
│   └── aws/
├── docs/
│   ├── architecture/
│   ├── requirements/
│   ├── business-rules/
│   └── adr/
├── compose.yaml
├── .env.example
└── README.md
```

Estrutura conceitual, ainda não implementada.

## 7.2. Camadas

**Transport / Presentation**
Recebimento de requisições gRPC e conversão de respostas.

**Application**
Casos de uso, autorização, orquestração e controle transacional.

**Domain**
Entidades, comportamentos, regras de negócio, invariantes e
objetos de valor.

**Infrastructure**
Persistência, armazenamento, provedores, filas e integrações.

**O domínio deverá ser independente de**

- SQLAlchemy.
- PostgreSQL.
- gRPC.
- Protobuf.
- AWS.
- Bedrock.
- Frameworks de interface.
- Implementações concretas dos provedores.

## 7.3. Exemplo de estrutura modular

```text
transactions/
├── domain/
│   ├── entities.py
│   ├── value_objects.py
│   ├── rules.py
│   ├── events.py
│   └── exceptions.py
├── application/
│   ├── use_cases/
│   ├── ports.py
│   └── dto.py
├── infrastructure/
│   ├── models.py
│   ├── repositories.py
│   └── mappers.py
└── public_api.py
```

Módulos simples poderão adotar estruturas reduzidas.

A comunicação entre módulos ocorrerá por interfaces públicas
e chamadas Python internas, sem gRPC interno desnecessário.

Um módulo não deverá alterar diretamente os dados pertencentes
a outro domínio.

Consultas analíticas cruzadas serão permitidas sob contratos
e modelos de leitura controlados.

## 7.4. Abstrações

- LLMProvider
- EmbeddingProvider
- StorageProvider
- ExchangeRateProvider
- TaskQueue
- TransactionRepository
- NotificationProvider

Utilizar injeção de dependências por construtores e
Composition Root.

## 7.5. Componentes compartilhados

- Money.
- ExchangeRate.
- DateRange.
- WorkspaceId.
- DomainEvent.
- Identificadores.
- Erros.
- Paginação.
- Tipos comuns.

Evitar transformar o diretório shared em um depósito genérico.

## 7.6. Persistência

- SQLAlchemy.
- Alembic.
- Repository Pattern.
- Unit of Work.
- Transações atômicas.
- Controle de concorrência.
- Idempotência.
- Transactional Outbox.

Nunca manter transações de banco abertas durante chamadas
demoradas de LLMs, OCR ou serviços externos.

Operações envolvendo PostgreSQL e S3 deverão possuir estados
de processamento, recuperação e compensação.

## 7.7. Hierarquia de configurações

1. Ambiente.
2. Plataforma.
3. Plano ou grupo, futuramente.
4. Workspace.
5. Usuário.

As configurações de infraestrutura serão externas à lógica
da aplicação.

Configurações administrativas e de negócio poderão ser
persistidas no banco.

Segredos deverão possuir tratamento apropriado e separado.

## 7.8. Stack técnica proposta e aprovada como padrão inicial

- Python.
- uv.
- Ruff.
- Pyright.
- Pytest.
- Pydantic.
- SQLAlchemy.
- Alembic.
- grpcio.
- grpc.aio.
- Protocol Buffers.
- Buf.
- OpenTelemetry.
- Git.
- Integração contínua.

FastAPI foi considerado originalmente, mas com a evolução
para gRPC-first passou a ser uma alternativa opcional para
integrações HTTP específicas.

Não criar uma API REST paralela sem necessidade concreta.

## 7.9. Testes

- Unitários.
- Integração.
- End-to-end.
- Testes financeiros.
- Testes de isolamento entre workspaces.
- Testes arquiteturais de dependências.
- Testes de contratos.
- Avaliações de IA.
- Testes de migrações.
