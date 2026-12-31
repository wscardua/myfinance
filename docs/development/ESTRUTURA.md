# Estrutura do repositório

**v0.2 · 31/12/2026** · [Desenvolvimento](INDEX.md) · [ARQ-02](../architecture/ARQ-02-backend.md) · [CI](../../ci/README.md)

## Onde trabalhar agora

| Diretório | Responsabilidade |
|---|---|
| [docs/specs](../specs/INDEX.md) | Recortes por escopo, com índice, SPECs e memória local. Começar por [foundation](../specs/foundation/INDEX.md). |
| [docs/integration](../integration/INDEX.md) | Dependências, recuperação e fluxos entre consumidores e domínios. |
| [docs/development](INDEX.md) | Prioridade global, estrutura e histórico das sessões. |
| [docs/harness](../harness/GUIA.md) | Guia, fluxogramas, procedimento e modelo SDD. |
| [tools](../../tools/harness.py) e [.agents/skills](../../.agents/skills/README.md) | Ferramentas locais e orientações por especialidade. |
| [ci](../../ci/README.md) e [.github/workflows](../../.github/workflows/ci.yml) | Validação local e definições de esteira. Publicação desabilitada. |

Preservar os caminhos das [fontes de decisão](../INDEX.md). Para alterar uma operação, localizar sua SPEC, conferir as referências da [matriz](../specs/COBERTURA.md) e revisar os consumidores. Os diretórios de SPEC são recortes de trabalho, sem criar serviços adicionais.

## Onde criar o código durante a implementação

| Momento | Caminho proposto | Conteúdo |
|---|---|---|
| [SPEC-001](../specs/foundation/SPEC-001.md) | `backend/src/finance/{bootstrap,processes}`, `backend/tests` | Composição, processo do servidor e testes locais. Criar `backend/pyproject.toml`, `backend/uv.lock` e `ci/application.mk` no mesmo incremento. |
| [SPEC-002](../specs/foundation/SPEC-002.md) | `contracts/proto`, `packages/generated-clients`, `backend/src/finance/transport` | Protobuf, geração e adaptadores de transporte. |
| [SPEC-003](../specs/foundation/SPEC-003.md) | `backend/migrations`, `backend/src/finance/infrastructure` | Alembic, persistência e infraestrutura de testes. |
| Operações | `backend/src/finance/modules` | Financial, Planning, Intelligence, Document, Analytics, Automation, Identity e Administration. Criar na primeira operação de cada domínio. |
| Clientes | `apps/desktop`, `apps/admin`, `packages/ui`, `packages/design-tokens`, `packages/icons` | Aplicativos, componentes e recursos compartilhados. |
| Infraestrutura | `infrastructure/docker`, `infrastructure/localstack`, `infrastructure/aws` | Configuração conforme necessidade. Nenhum provisionamento implícito. |

A [validação](../../ci/validate.sh) exige testes reais ao detectar backend, contratos ou portal. Evitar diretórios vazios que ativem essa exigência antes da implementação. Concluir a [SPEC-004](../specs/foundation/SPEC-004.md) antes de aceitar a fundação. Manter segredos e dados privados fora do controle de versão.

## Backup local

A cópia anterior à migração das SPECs está em `backup/antes-specs-20261231-115201/`, na raiz do projeto. A pasta contém `orgfin4u/` com o histórico Git e o manifesto `SHA256SUMS` ao lado. Para verificar a cópia, execute `shasum -a 256 -c ../SHA256SUMS` dentro do diretório restaurável `orgfin4u/` da cópia.

A pasta `backup/` é local e ignorada pelo Git. Exclua-a de novas cópias do projeto para evitar duplicação recursiva.

**Histórico** · v0.2 registra a mudança do backup para a raiz do projeto. A v0.1 previa armazenamento externo.
