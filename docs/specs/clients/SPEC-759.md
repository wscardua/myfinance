# SPEC-759 — Reconexão e conflitos de edição

```yaml
{
  "id": "SPEC-759",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-259.md",
    "docs/architecture/ARQ-11-clients.md",
    "docs/adr/ADR-260.md",
    "docs/adr/ADR-261.md",
    "docs/adr/ADR-262.md",
    "docs/adr/ADR-263.md",
    "docs/adr/ADR-264.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "desktop"
  ],
  "tarefas": {
    "TASK-0759": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-259",
    "ADR-260",
    "ADR-261",
    "ADR-262",
    "ADR-263",
    "ADR-264"
  ],
  "requisitos": {
    "FR-001": "ADR-259 · Quando o desktop recuperar a conexão com o servidor, atualizar automaticamente a tela de consulta ativa pela camada de consultas do desktop. A ARQ-01 mantém a dependência do servidor. Esta decisão exclui formulários ainda não enviados e salvamentos pendentes. A atualização nunca envia ou repete gravações.",
    "FR-002": "ADR-260 · Se a conexão com o servidor cair antes do envio, o desktop oculta o formulário e bloqueia a edição e o envio. Manter os campos exclusivamente na memória da sessão ativa, vinculados ao usuário e ao workspace de origem. Não gravar o preenchimento em disco nem enfileirar envios. A ARQ-01 mantém a dependência do servidor.",
    "FR-003": "ADR-261 · Ao retomar um formulário no desktop, se a versão no servidor tiver mudado, impedir a gravação desatualizada. Revalidar a permissão de consulta e edição no workspace e nos recursos conforme a REV-04. Exibir somente as divergências autorizadas entre a versão atual e o preenchimento local.",
    "FR-004": "ADR-262 · Durante a revisão de edições concorrentes no desktop, quando as duas partes alterarem o mesmo campo para valores diferentes, mostrar os três valores autorizados.",
    "FR-005": "ADR-263 · Na comparação de três valores do desktop, iniciar cada conflito sem opção selecionada. Exigir que o usuário escolha “Manter valor atual” ou “Aplicar minha alteração” para cada campo em conflito. O valor original continua apenas como referência.",
    "FR-006": "ADR-264 · Se a versão mudar durante a revisão de edições concorrentes, interromper a gravação, avisar o usuário e renovar a comparação no desktop. Revalidar o acesso antes de exibir dados, conforme a REV-04. Se a autorização necessária tiver sido revogada, aplicar o descarte do formulário."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Atualização automática da tela de consulta após reconexão.",
      "esperado": "Reconectar com um filtro permitido e outro revogado. Conferir que a atualização respeita a autorização atual e não envia gravações."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Preservação em memória de formulário ainda não enviado.",
      "esperado": "Interromper a conexão antes do envio. Conferir o bloqueio, a ausência de persistência em disco e de envio em fila e a retomada após revalidação sem gravação automática."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Comparação de edições concorrentes após reconexão.",
      "esperado": "Reproduzir o exemplo e verificar que a categoria de Maria é preservada. Aceitar a versão atual em outra execução e conferir que não há gravação."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Comparação de três valores em conflitos no mesmo campo.",
      "esperado": "Reproduzir o exemplo e conferir as três colunas e as duas escolhas. Verificar que a seleção sozinha não grava."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Escolha explícita por campo conflitante.",
      "esperado": "Abrir dois conflitos, resolver apenas um e trocar a escolha desse mesmo campo. Conferir que o progresso permanece em um de dois e que o salvamento continua bloqueado."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Verificar Preservação de escolhas válidas ao renovar a comparação.",
      "esperado": "Reproduzir o exemplo e verificar o aviso, o destaque da escolha preservada e a categoria sem seleção."
    }
  },
  "arquiteturas": [
    "ARQ-11.24",
    "ARQ-11.25",
    "ARQ-11.26",
    "ARQ-11.27",
    "ARQ-11.28",
    "ARQ-11.29"
  ]
}
```

## Objetivo e limites

Verificar as decisões de reconexão e conflitos de edição. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-259 · Mudar de tela durante a atualização e entregar a resposta antiga depois da mais recente. Conferir que o conteúdo atual permanece intacto.
- ADR-259 · Simular falhas consecutivas até o limite. Conferir a interrupção das tentativas automáticas e a revalidação ao usar “Tentar novamente”.
- ADR-259 · Reconectar com um formulário aberto ou uma gravação pendente. Conferir que a atualização de leitura não substitui o preenchimento nem repete o envio.
- ADR-260 · Expirar a sessão, revogar a permissão ou fechar o aplicativo durante a queda. Conferir o descarte em cada caso, inclusive ao entrar novamente com a mesma conta.
- ADR-260 · Comparar a queda antes do envio com a perda da resposta após o envio. Conferir que apenas o segundo caso consulta o resultado de uma operação já iniciada.
- ADR-261 · Alterar a versão durante a revisão. Conferir que o servidor rejeita a gravação desatualizada e o desktop renova a comparação.
- ADR-261 · Revogar o acesso durante a revisão. Conferir o descarte do preenchimento e a remoção dos dados restritos quando a consulta deixar de ser permitida.
- ADR-262 · Alterar somente a categoria no servidor e somente o valor localmente. Conferir que nenhum dos campos aparece como alterado pelas duas partes.
- ADR-262 · Expirar a sessão ou revogar a autorização necessária durante a comparação. Conferir que o preenchimento e o valor de partida são descartados.
- ADR-263 · Resolver o segundo conflito e verificar que nenhuma gravação ocorre antes da ação explícita do usuário.
- ADR-263 · Escolher “Manter toda a versão atual” durante uma revisão parcial e conferir o encerramento sem gravação.
- ADR-264 · Alterar a moeda associada a um valor numérico inalterado em um formulário que permita essa edição. Conferir que a escolha do valor é reaberta se o conflito persistir.
- ADR-264 · Fazer os valores de um campo convergirem e criar outro conflito. Conferir a nova contagem e a ausência de gravação automática.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0759** — Revisar apps/desktop, apps/admin e packages/ui. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **desktop** — Renderer sem credencial. Expor a ação tipada pelo preload, conferir origem e argumentos no main e descartar respostas de sessão anterior.

Fontes · [ADR-259](../../adr/ADR-259.md) · [ARQ-11-clients](../../architecture/ARQ-11-clients.md) · [ADR-260](../../adr/ADR-260.md) · [ADR-261](../../adr/ADR-261.md) · [ADR-262](../../adr/ADR-262.md) · [ADR-263](../../adr/ADR-263.md) · [ADR-264](../../adr/ADR-264.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
