# Etapa 11 — Retomada da V0.1

**Desenvolvimento local autorizado · primeira tarefa pendente** · v1.3 · 31/12/2026 · [Estado do projeto](../PROJECT_STATUS.md)

## Retomada com o harness v0.1

Consulte o [guia rápido](../harness/GUIA.md), o [roteiro da V0.1](../specs/INDEX.md) e a [estrutura de diretórios](ESTRUTURA.md). Execute `python3 tools/harness.py resume` e `python3 tools/harness.py resume foundation`. Confira a [SPEC-001](../specs/foundation/SPEC-001.md) antes de implementar. A [memória transversal](../integration/INDEX.md) cobre parte da V0.1.

## Mensagem para iniciar o próximo contexto

> Retome o orgfin4u na etapa 11. Leia AGENTS.md, docs/PROJECT_STATUS.md, docs/INDEX.md e docs/development/INDEX.md. A opção B da revisão da etapa 10 está aprovada. Retome a memória de foundation. Revise as SPECs 001 a 004, em especial a entrada, o sinal READY, a parada e a CI. Confira a aprovação de cada versão antes de iniciar a fundação técnica e os testes locais. Mantenha tudo local, use dados sintéticos e preserve os arquivos fora do escopo. Complete a especificação de cada operação antes de implementá-la. Registre as evidências, pendências e o próximo passo.

## Ponto de partida

A [decisão de passagem](../roadmap/REVIEW.md) encerrou a etapa 10. O [roadmap](../roadmap/INDEX.md) e o [backlog](../roadmap/BACKLOG.md) estão aprovados. O proprietário reservou o início do código e dos testes da aplicação ao próximo contexto. Na preparação existiam documentação, workflows e scripts de CI/CD. A fundação, o banco de testes e os contratos executáveis ainda precisam ser criados.

1. Trabalhar na cópia local existente em ~/Documents/orgfin4u, com origin apontando para https://github.com/wscardua/orgfin4u.git. Conferir o estado com os comandos abaixo. Preservar alterações do usuário. Na preparação havia um diretório não rastreado fora do escopo. Selecionar explicitamente os arquivos de cada commit.
2. Manter o histórico de planejamento local. Não publicar no GitHub, disparar deploy, provisionar recursos AWS, usar dados reais ou contratar serviços. Consultar a [ARQ-12](../architecture/ARQ-12-review.md).
3. Ler a [revisão arquitetural](../architecture/REVIEW.md) junto das arquiteturas relevantes. Manter os IDs existentes e as [15 lacunas abertas](../architecture/GAPS.md). Resolver detalhes reversíveis na especificação. Levar ao proprietário mudanças fundamentais de escopo, autorização, integridade, disponibilidade ou custo.

```sh
git status --short --branch
git log -1 --oneline
bash ci/validate.sh
```

## Primeira tarefa — Fundação técnica local

| Ordem | Trabalho no próximo contexto | Evidência esperada |
|---|---|---|
| 1 | Preparar o monorepo existente conforme [ARQ-01](../architecture/ARQ-01-solution.md) e [ARQ-02](../architecture/ARQ-02-backend.md), seções 7.1 e 7.8. Criar o projeto Python em backend com uv, configuração local sem segredos, dependências reproduzíveis e bootstrap do servidor modular. | Instalação reproduzível, Ruff, Pyright e Pytest. Demonstrar inicialização e encerramento do servidor local sem dependência de LLM. |
| 2 | Especificar primeiro os contratos em contracts/proto conforme [ARQ-03](../architecture/ARQ-03-grpc.md) e [PB-04](../contracts/04-compatibilidade.md). Gerar a partir de Protobuf com Buf. Usar grpc.aio. | Validar contratos e geração. Testar a ida e volta de Money com valor decimal exato e moeda, e de CivilDate com validação de data. Documentar a base disponível para comparação de compatibilidade. |
| 3 | Preparar PostgreSQL exclusivo de testes, SQLAlchemy e Alembic. Aplicar [ARQ-04](../architecture/ARQ-04-data.md), [MD-01](../data-model/01-chaves.md), [MD-02](../data-model/02-acesso.md) e [MD-03](../data-model/03-papeis-sessoes.md). Separar permissões de migração e execução. | Migrar uma base vazia. Com dois espaços sintéticos, comprovar que a aplicação não lê nem altera registros de outro espaço, inclusive ao reutilizar conexão. Verificar isolamento por recurso e RLS com o papel real da aplicação. |
| 4 | Integrar os testes à [CI existente](../../ci/README.md). Criar ci/application.mk junto aos primeiros componentes. | Rodar make -f ci/application.mk test test-migrations e bash ci/validate.sh. Validar os workflows com actionlint. Documentar falhas ou pré-requisitos pendentes. Manter empacotamento e publicação desabilitados enquanto os componentes exigidos não existirem. |

O script de CI passa a exigir ci/application.mk quando encontra backend, apps/admin ou contracts. Não mascarar testes ausentes com alvos vazios. Antes da fundação, o simulador de publicação local só verifica a infraestrutura da esteira.

## Ambiente observado na preparação

Em 31/12/2026, Python 3.14.5, uv 0.11.15, Docker 29.10.2 e Compose v5.8.1 estavam disponíveis. O daemon local respondeu. O PATH não incluía buf, protoc, psql nem actionlint. Revalidar no próximo contexto e preparar as ferramentas necessárias no ambiente do projeto ou em contêineres isolados. As versões observadas não fixam as dependências da aplicação. Nenhuma dependência foi instalada nesta preparação.

## Depois da fundação

Seguir o [primeiro fluxo e os cenários de aceite](../roadmap/V01.md). Conferir as pendências de cada operação no [mapa de contratos](../contracts/COVERAGE.md) antes da implementação. Começar por sessão e autorização, depois conta privada em BRL, abertura, despesa e consulta. Testar o portal administrativo separadamente. Abertura de R$ 1.200,00 e despesa de R$ 50,00 devem resultar em R$ 1.150,00, inclusive após perda de resposta e recuperação da intenção.

Ao terminar a sessão, atualizar o estado do projeto com alterações, comandos, resultados reais, bloqueios e próxima tarefa. A aprovação do roadmap não comprova o aceite da V0.1.

**Histórico · 31/12/2026** — v1.3 organiza o início pelas quatro SPECs da fundação. A v1.2 integra a retomada ao harness. A v1.1 preparou o início local da fundação.
