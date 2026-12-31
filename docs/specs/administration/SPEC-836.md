# SPEC-836 — Atendimento exclusivo e notas internas

```yaml
{
  "id": "SPEC-836",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-336.md",
    "docs/architecture/ARQ-11-clients.md",
    "docs/adr/ADR-337.md",
    "docs/adr/ADR-338.md",
    "docs/adr/ADR-339.md",
    "docs/adr/ADR-340.md",
    "docs/adr/ADR-341.md",
    "docs/adr/ADR-342.md",
    "docs/adr/ADR-343.md",
    "docs/adr/ADR-344.md",
    "docs/adr/ADR-345.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "security",
    "ux"
  ],
  "tarefas": {
    "TASK-0836": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-336",
    "ADR-337",
    "ADR-338",
    "ADR-339",
    "ADR-340",
    "ADR-341",
    "ADR-342",
    "ADR-343",
    "ADR-344",
    "ADR-345"
  ],
  "requisitos": {
    "FR-001": "ADR-336 · Histórico substituído pelo ADR-345. Excluir atribuição voluntária da V1.0.",
    "FR-002": "ADR-337 · Histórico substituído pelo ADR-345. Excluir redistribuição após revogação da V1.0.",
    "FR-003": "ADR-338 · Histórico substituído pelo ADR-345. Excluir devolução à fila da V1.0.",
    "FR-004": "ADR-339 · Reservar notas internas ao administrador geral.",
    "FR-005": "ADR-340 · Vincular a correção à nota no protocolo pelo administrador geral.",
    "FR-006": "ADR-341 · Remover o conteúdo sensível necessário no próprio protocolo.",
    "FR-007": "ADR-342 · Histórico substituído pelo ADR-345. Excluir delegação de revisão da V1.0.",
    "FR-008": "ADR-343 · Somente o administrador geral sinaliza conteúdo sensível.",
    "FR-009": "ADR-344 · Permitir ao administrador geral justificar a liberação de sinalização indevida.",
    "FR-010": "ADR-345 · O administrador geral é o único responsável por todos os chamados de suporte da V1.0. Não há papel ativo de atendente, revisor, delegação ou fila de revisão."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Conferir o limite vigente de ADR-336.",
      "esperado": "Confirmar ausência de atribuição voluntária na interface e API. Apenas o administrador geral atua no protocolo."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Conferir o limite vigente de ADR-337.",
      "esperado": "Confirmar ausência de redistribuição após revogação na interface e API. Apenas o administrador geral atua no protocolo."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Conferir o limite vigente de ADR-338.",
      "esperado": "Confirmar ausência de devolução à fila na interface e API. Apenas o administrador geral atua no protocolo."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Conferir o limite vigente de ADR-339.",
      "esperado": "O autor do chamado não recebe a nota nem por API."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Conferir o limite vigente de ADR-340.",
      "esperado": "Separar a conversa pública e preservar o vínculo de correção privado."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Conferir o limite vigente de ADR-341.",
      "esperado": "Conferir as correções vinculadas e a ausência do conteúdo na auditoria."
    },
    "CT-007": {
      "rev": 1,
      "cobre": [
        "FR-007"
      ],
      "acao": "Conferir o limite vigente de ADR-342.",
      "esperado": "Confirmar ausência de delegação de revisão na interface e API. Apenas o administrador geral atua no protocolo."
    },
    "CT-008": {
      "rev": 1,
      "cobre": [
        "FR-008"
      ],
      "acao": "Conferir o limite vigente de ADR-343.",
      "esperado": "Ocultar imediatamente a nota sem encaminhar o caso a terceiros."
    },
    "CT-009": {
      "rev": 1,
      "cobre": [
        "FR-009"
      ],
      "acao": "Conferir o limite vigente de ADR-344.",
      "esperado": "A liberação de uma nota não expõe outras pendências."
    },
    "CT-010": {
      "rev": 1,
      "cobre": [
        "FR-010"
      ],
      "acao": "Verificar Atendimento direto pelo administrador geral na V1.0.",
      "esperado": "Abrir, responder e resolver um chamado sem atribuição, nota ou aprovação intermediária. Verificar que o autor não vê notas internas."
    }
  },
  "arquiteturas": [
    "ARQ-11.101",
    "ARQ-11.102",
    "ARQ-11.103",
    "ARQ-11.104",
    "ARQ-11.105",
    "ARQ-11.106",
    "ARQ-11.107",
    "ARQ-11.108",
    "ARQ-11.109",
    "ARQ-11.110"
  ]
}
```

## Objetivo e limites

Verificar as decisões de atendimento exclusivo e notas internas. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-345 · Tentar listar, responder e consultar notas com um administrador comum ou acesso revogado. Conferir a recusa inclusive por API.
- ADR-345 · Tratar uma nota com dado fictício e conferir que não há repasse, fila paralela ou cópia do dado na auditoria.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0836** — Revisar backend/src/finance/modules/administration e seus consumidores públicos. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.
- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.

Fontes · [ADR-336](../../adr/ADR-336.md) · [ARQ-11-clients](../../architecture/ARQ-11-clients.md) · [ADR-337](../../adr/ADR-337.md) · [ADR-338](../../adr/ADR-338.md) · [ADR-339](../../adr/ADR-339.md) · [ADR-340](../../adr/ADR-340.md) · [ADR-341](../../adr/ADR-341.md) · [ADR-342](../../adr/ADR-342.md) · [ADR-343](../../adr/ADR-343.md) · [ADR-344](../../adr/ADR-344.md) · [ADR-345](../../adr/ADR-345.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
