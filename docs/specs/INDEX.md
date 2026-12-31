# Especificações de implementação

**v0.2 · 31/12/2026** · [Guia](../harness/GUIA.md) · [Roteiro SDD](../harness/SDD.md) · [Matriz de rastreabilidade](COBERTURA.md) · [Estrutura](../development/ESTRUTURA.md)

## Primeiro incremento local

Comece por [SPEC-001](foundation/SPEC-001.md) e confira a [retomada da fundação](foundation/MEMORY.md). As quatro primeiras propostas estão em revisão. Integre a CI desde o primeiro componente. A aprovação do roadmap não aprova automaticamente estas versões.

```mermaid
flowchart TD
    A["001 · Servidor local"] --> B["002 · Protobuf e Buf"]
    A --> C["003 · Banco isolado"]
    B --> D["004 · Validar a fundação na CI"]
    C --> D
    D --> E["005 · Sessão e acesso"]
    E --> F["006 · Conta privada"]
    F --> G["007 · Confirmar abertura"]
    G --> H["008 · Registrar despesa"]
    H --> I["009 · Conferir saldo"]
    E --> J["010 · Suporte e sugestões"]
    I --> K["011 · Aceite da V0.1"]
    J --> K
```

| SPEC | Operação ou decisão | Entrega | Estado | Tarefa | CTs |
|---|---|---|---|---|---:|
| [SPEC-001](foundation/SPEC-001.md) | Inicialização local do backend | V0.1 | revisao | TASK-0001 · planejada | 5 |
| [SPEC-002](foundation/SPEC-002.md) | Tipos compartilhados e geração de contratos | V0.1 | revisao | TASK-0002 · planejada | 4 |
| [SPEC-003](foundation/SPEC-003.md) | PostgreSQL isolado e controle de acesso | V0.1 | revisao | TASK-0003 · planejada | 4 |
| [SPEC-004](foundation/SPEC-004.md) | Integração da fundação à CI local | V0.1 | revisao | TASK-0004 · planejada | 3 |
| [SPEC-005](identity/SPEC-005.md) | Sessão e troca de workspace | V0.1 | rascunho | TASK-0005 · bloqueada | 4 |
| [SPEC-006](financial/SPEC-006.md) | Conta privada em BRL | V0.1 | rascunho | TASK-0006 · bloqueada | 4 |
| [SPEC-007](financial/SPEC-007.md) | Prévia e confirmação da abertura | V0.1 | rascunho | TASK-0007 · bloqueada | 4 |
| [SPEC-008](financial/SPEC-008.md) | Despesa paga e recuperação da intenção | V0.1 | rascunho | TASK-0008 · bloqueada | 6 |
| [SPEC-009](analytics/SPEC-009.md) | Saldo nativo e resultado do período | V0.1 | rascunho | TASK-0009 · bloqueada | 3 |
| [SPEC-010](administration/SPEC-010.md) | Suporte direto e sugestões | V0.1 | rascunho | TASK-0010 · bloqueada | 4 |
| [SPEC-011](acceptance/SPEC-011.md) | Aceite integrado da V0.1 | V0.1 | rascunho | TASK-0011 · bloqueada | 4 |

### Antes de liberar cada operação

- [SPEC-005](identity/SPEC-005.md) · Completar contrato de emissão, renovação e revogação das credenciais e validar os papéis do portal.
- [SPEC-006](financial/SPEC-006.md) · Fechar enumerações, restrições de nome e erros de origem da instituição na PB-23.
- [SPEC-007](financial/SPEC-007.md) · Confirmar o responsável público pela orquestração PB-17 e o vínculo persistente entre resultado e abertura.
- [SPEC-008](financial/SPEC-008.md) · Conferir limites de texto, numeração e detalhes dos erros por campo na PB-06 antes de gerar o cliente.
- [SPEC-009](analytics/SPEC-009.md) · Conferir mensagens tipadas das seções de resultado e recuperação do corte entre os serviços.
- [SPEC-010](administration/SPEC-010.md) · Fechar contratos de notas e auditoria administrativa, limites de texto e matriz de ações por situação.
- [SPEC-011](acceptance/SPEC-011.md) · Depende dos testes de operação e do aceite das duas interfaces.

## Como usar o catálogo

As fichas transversais detalham obrigações aplicáveis às operações. Consulte-as quando o recurso entrar em desenvolvimento. Elas não representam uma segunda implementação. Cada linha da [matriz](COBERTURA.md) identifica a referência principal e o CT local. A fonte original preserva o contexto completo, incluindo alternativas descartadas. Revise o escopo, as versões e os campos antes de liberar código.

- **Entrega** indica o marco principal do [backlog](../roadmap/BACKLOG.md). A V0.1 antecipa parte das FEATURES 01 a 03. As SPECs 012 a 020 cobrem o aceite das entregas seguintes.
- **Revisão** pede conferência da proposta. **Rascunho** ainda requer refinamento antes da aprovação. **Bloqueada** indica dependência ou exclusão explícita do escopo. CTs são previsões de teste.
- **Manutenção** · Use `python3 tools/harness.py trace SPEC-008` para localizar fontes e testes. Consulte o índice do escopo e a matriz antes de emitir um novo ID. Ao mudar requisitos, atualize histórico, CTs, vínculos, índices e memória.

## Diretórios

| Escopo | Diretório | SPECs | CTs |
|---|---|---:|---:|
| [Fundação](foundation/INDEX.md) | `foundation` | 4 | 16 |
| [Identidade e acesso](identity/INDEX.md) | `identity` | 8 | 47 |
| [Motor financeiro](financial/INDEX.md) | `financial` | 24 | 90 |
| [Análises e indicadores](analytics/INDEX.md) | `analytics` | 4 | 11 |
| [Planejamento](planning/INDEX.md) | `planning` | 6 | 18 |
| [Inteligência e memória](intelligence/INDEX.md) | `intelligence` | 15 | 76 |
| [Documentos e recuperação](document/INDEX.md) | `document` | 6 | 35 |
| [Automações e filas](automation/INDEX.md) | `automation` | 6 | 34 |
| [Administração e suporte](administration/INDEX.md) | `administration` | 6 | 32 |
| [Contratos públicos](contracts/INDEX.md) | `contracts` | 39 | 78 |
| [Modelo de dados](database/INDEX.md) | `database` | 20 | 40 |
| [Experiência do usuário](experience/INDEX.md) | `experience` | 45 | 90 |
| [Arquitetura e revisões](architecture/INDEX.md) | `architecture` | 14 | 28 |
| [Regras de negócio](rules/INDEX.md) | `rules` | 5 | 33 |
| [Clientes e componentes](clients/INDEX.md) | `clients` | 21 | 129 |
| [Infraestrutura e operação](operations/INDEX.md) | `operations` | 2 | 8 |
| [Aceite por entrega e lacunas](acceptance/INDEX.md) | `acceptance` | 25 | 95 |
| [Escopo adiado](deferred/INDEX.md) | `deferred` | 5 | 7 |
| **Total** | **18 escopos** | **255** | **867** |

## Histórico

- 0.2 · 31/12/2026 · Migração documental, roteiro da V0.1, matriz e índices por escopo.
- 0.1 · 31/12/2026 · Piloto da SPEC-001.
