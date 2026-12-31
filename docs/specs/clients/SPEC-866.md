# SPEC-866 — Preferências e novidades do dashboard

```yaml
{
  "id": "SPEC-866",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-366.md",
    "docs/architecture/ARQ-11-clients.md",
    "docs/adr/ADR-367.md",
    "docs/adr/ADR-368.md",
    "docs/adr/ADR-369.md",
    "docs/adr/ADR-370.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "desktop"
  ],
  "tarefas": {
    "TASK-0866": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-366",
    "ADR-367",
    "ADR-368",
    "ADR-369",
    "ADR-370"
  ],
  "requisitos": {
    "FR-001": "ADR-366 · Na V1.0, oferecer “Personalizar dashboard” no dashboard financeiro. Cada usuário pode escolher quais indicadores opcionais exibir e em que ordem em cada workspace. As escolhas de um membro não alteram as dos demais.",
    "FR-002": "ADR-367 · Na V1.0, guardar no servidor a disposição dos indicadores opcionais do dashboard financeiro por usuário e workspace. Sincronizar apenas os identificadores dos indicadores, sua visibilidade e sua ordem. Excluir valores financeiros e resultados de consultas dessa configuração.",
    "FR-003": "ADR-368 · Na V1.0, quando uma atualização disponibilizar novos indicadores opcionais para um dashboard já personalizado, preservar a ordem e a visibilidade dos indicadores existentes. Sinalizar a novidade no botão “Personalizar dashboard” e identificar cada novo indicador autorizado com o selo “Novo” na lista de personalização. Exibir o indicador no dashboard financeiro somente quando o usuário escolher adicioná-lo.",
    "FR-004": "ADR-369 · Na V1.0, abrir “Personalizar dashboard” preserva os selos dos novos indicadores opcionais. Manter o aviso no botão enquanto houver pelo menos uma novidade pendente autorizada para o usuário no workspace atual.",
    "FR-005": "ADR-370 · Na V1.0, guardar no servidor as referências às novidades já vistas por usuário e workspace, sem valores financeiros. Recuperar as marcações após autenticação e validação do acesso ao espaço, inclusive em outro dispositivo ou após reinstalação. Uma novidade já marcada como vista não volta a exibir o selo “Novo” nesse contexto."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Visibilidade e ordem dos indicadores do dashboard.",
      "esperado": "Reordenar indicadores pelo teclado e conferir o foco, a posição anunciada e a ordem apresentada no dashboard."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Sincronização da disposição dos indicadores entre dispositivos.",
      "esperado": "Ocultar um indicador e reordenar outros no notebook. Abrir o mesmo workspace em uma tela mais larga e conferir a visibilidade, a ordem de leitura e a adaptação das colunas."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Novos indicadores opcionais em dashboards personalizados.",
      "esperado": "Disponibilizar dois indicadores opcionais autorizados. Conferir o aviso no botão, os selos na lista e a preservação da ordem e da visibilidade no dashboard."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Retirada do selo “Novo” por indicador do dashboard.",
      "esperado": "Abrir a lista com três novidades, adicionar uma e marcar outra como vista. Conferir que somente a terceira mantém o selo e que o botão ainda sinaliza novidades."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Sincronização das marcações de novidades entre dispositivos.",
      "esperado": "Marcar um indicador como visto sem adicioná-lo. Em outro computador e após reinstalação, conferir que ele continua disponível na personalização sem selo e fora do painel."
    }
  },
  "arquiteturas": [
    "ARQ-11.131",
    "ARQ-11.132",
    "ARQ-11.133",
    "ARQ-11.134",
    "ARQ-11.135"
  ]
}
```

## Objetivo e limites

Verificar as decisões de preferências e novidades do dashboard. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-366 · Personalizar dois workspaces e verificar que restaurar a disposição de um deles preserva a do outro e as escolhas de outro membro.
- ADR-366 · Com valores ocultos, exibir um indicador e conferir que os montantes permanecem ocultos. Revogar o acesso ao recurso e verificar que restaurar o padrão não reexibe o indicador restrito.
- ADR-367 · Conferir que a preferência contém apenas identificadores, visibilidade e ordem. Verificar que outra conta no mesmo workspace não consegue ler nem alterar a configuração.
- ADR-367 · Revogar a permissão de um recurso antes da recuperação. Verificar que o indicador correspondente não aparece no dashboard nem na personalização e que os demais preservam a ordem relativa.
- ADR-368 · Adicionar apenas um deles e recuperar a disposição em outro dispositivo. Conferir que o outro continua fora do dashboard.
- ADR-368 · Disponibilizar somente um indicador sem autorização e verificar a ausência de aviso. Em outro caso, revogar o acesso entre a abertura da lista e a inclusão e conferir a recusa.
- ADR-369 · Marcar todas como vistas. Conferir a retirada do aviso, a preservação da disposição e a possibilidade de adicionar um indicador depois.
- ADR-369 · Repetir a mesma ação após surgir outra novidade. Conferir que o novo selo permanece e que as marcações de outros usuários e workspaces não mudam.
- ADR-370 · Conferir que a mesma ação não altera as novidades de outro membro ou de outro workspace.
- ADR-370 · Repetir uma marcação em lote após a publicação de uma novidade. Verificar que ela continua pendente e que a sincronização não inclui montantes.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0866** — Revisar apps/desktop, apps/admin e packages/ui. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **desktop** — Renderer sem credencial. Expor a ação tipada pelo preload, conferir origem e argumentos no main e descartar respostas de sessão anterior.

Fontes · [ADR-366](../../adr/ADR-366.md) · [ARQ-11-clients](../../architecture/ARQ-11-clients.md) · [ADR-367](../../adr/ADR-367.md) · [ADR-368](../../adr/ADR-368.md) · [ADR-369](../../adr/ADR-369.md) · [ADR-370](../../adr/ADR-370.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
