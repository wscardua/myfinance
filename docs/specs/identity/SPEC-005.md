# SPEC-005 — Sessão e troca de workspace

```yaml
{
  "id": "SPEC-005",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "V0.1",
  "fontes": [
    "docs/features/FEATURE-30.md",
    "docs/ux/23-acesso.md",
    "docs/contracts/05-sessoes.md",
    "docs/contracts/04-compatibilidade.md",
    "docs/contracts/19-reconexao.md",
    "docs/data-model/01-chaves.md",
    "docs/data-model/02-acesso.md",
    "docs/data-model/03-papeis-sessoes.md",
    "docs/adr/ADR-193.md",
    "docs/adr/ADR-194.md",
    "docs/development/INDEX.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/V01.md",
    "docs/contracts/COVERAGE.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [
    "REL-007",
    "REL-001"
  ],
  "extensoes": [
    "security",
    "contracts",
    "database",
    "desktop",
    "ux"
  ],
  "tarefas": {
    "TASK-0005": "bloqueada"
  },
  "pendencias": [
    "Completar contrato de emissão, renovação e revogação das credenciais e validar os papéis do portal."
  ],
  "decisoes": [],
  "requisitos": {
    "FR-001": "Selecionar apenas espaço permitido.",
    "FR-002": "Ignorar retorno antigo.",
    "FR-003": "Encerrar sessão.",
    "FR-004": "Separar o portal."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Listar espaços de U e abrir A com vínculo ativo.",
      "esperado": "Só espaços autorizados aparecem e a seção aberta está entre as permitidas."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Atrasar a resposta de A até a seleção de B.",
      "esperado": "B permanece ativo, sem valores ou permissões de A."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Usar EndSession e repetir a abertura e uma leitura com a sessão encerrada.",
      "esperado": "Ambas recusadas. A seleção anterior é removida."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Abrir o portal com a sessão comum.",
      "esperado": "Nenhum dado administrativo é retornado."
    }
  }
}
```

## Objetivo e limites

Entrar no desktop e abrir somente espaços autorizados. Papel administrativo independente.

## Fluxo e invariantes

Identity deriva usuário e sessão dos metadados. ListWorkspaces recebe page 1. GetWorkspaceContext recebe workspace_id 1 e retorna workspace 1, membership_version 2, sections 3 e capabilities 4 opcional. Limpar o contexto visual antigo antes da troca.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

**Contratos, dados e experiência** · [SPEC-204](../contracts/SPEC-204.md) · [SPEC-205](../contracts/SPEC-205.md) · [SPEC-219](../contracts/SPEC-219.md) · [SPEC-301](../database/SPEC-301.md) · [SPEC-302](../database/SPEC-302.md) · [SPEC-303](../database/SPEC-303.md) · [SPEC-423](../experience/SPEC-423.md)

## Impacto e execução

Depende de [SPEC-004](../foundation/SPEC-004.md).

**TASK-0005** — Após a fundação, integrar Identity, transporte e main. Manter intenções pendentes no espaço de origem. Testar A e B com vínculos diferentes.

- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.
- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **desktop** — Renderer sem credencial. Expor a ação tipada pelo preload, conferir origem e argumentos no main e descartar respostas de sessão anterior.
- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.

Fontes · [FEATURE-30](../../features/FEATURE-30.md) · [23-acesso](../../ux/23-acesso.md) · [05-sessoes](../../contracts/05-sessoes.md) · [04-compatibilidade](../../contracts/04-compatibilidade.md) · [19-reconexao](../../contracts/19-reconexao.md) · [01-chaves](../../data-model/01-chaves.md) · [02-acesso](../../data-model/02-acesso.md) · [03-papeis-sessoes](../../data-model/03-papeis-sessoes.md) · [ADR-193](../../adr/ADR-193.md) · [ADR-194](../../adr/ADR-194.md) · [INDEX](../../development/INDEX.md) · [REVIEW](../../architecture/REVIEW.md) · [V01](../../roadmap/V01.md) · [COVERAGE](../../contracts/COVERAGE.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
