# SPEC-736 — Biblioteca de componentes e temas

```yaml
{
  "id": "SPEC-736",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-236.md",
    "docs/architecture/ARQ-11-clients.md",
    "docs/adr/ADR-237.md",
    "docs/adr/ADR-238.md",
    "docs/adr/ADR-239.md",
    "docs/adr/ADR-240.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "desktop"
  ],
  "tarefas": {
    "TASK-0736": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-236",
    "ADR-237",
    "ADR-238",
    "ADR-239",
    "ADR-240"
  ],
  "requisitos": {
    "FR-001": "ADR-236 · No monorepo, compartilhar padrões visuais e componentes React de apresentação entre o aplicativo desktop e o portal administrativo. Começar por elementos usados nos dois clientes, como botões, campos, diálogos e indicadores de andamento. Também podem ser compartilhados tabelas, paginação, notificações visuais, ícones e recursos de acessibilidade.",
    "FR-002": "ADR-237 · Adotar Tailwind CSS para estilização e incorporar seletivamente componentes do shadcn/ui à biblioteca interna de React. O desktop e o portal administrativo usam a mesma implementação interna de cada componente comum. Centralizar cores, tipografia, espaçamentos, dimensões e estados visuais em variáveis compartilhadas.",
    "FR-003": "ADR-238 · Na V1.0, oferecer a escolha de aparência no aplicativo desktop e no portal administrativo. Cada aplicativo permite escolher entre três modos.",
    "FR-004": "ADR-239 · Salvar no servidor o modo de aparência escolhido por usuário e aplicativo. Recuperar a preferência automaticamente após a autenticação, inclusive em outro dispositivo ou após reinstalação. Manter escolhas independentes para o desktop e o portal administrativo. Trocar de workspace preserva a escolha do usuário naquele aplicativo.",
    "FR-005": "ADR-240 · Definir as cores por finalidade nas variáveis da biblioteca compartilhada. Preservar os mesmos significados nos temas claro e escuro, ajustando contraste e intensidade em cada um."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Biblioteca interna de componentes React compartilhados.",
      "esperado": "Conferir navegação por teclado, foco e anúncio de mudanças de estado por leitor de tela nos dois clientes."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Tailwind CSS e shadcn/ui na biblioteca compartilhada.",
      "esperado": "Conferir contraste, navegação por teclado, foco visível e leitura assistiva nos dois clientes."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Modos Claro, Escuro e Sistema no desktop e no portal administrativo.",
      "esperado": "Abrir os dois clientes sem preferência anterior e alternar a aparência do sistema operacional. Verificar que ambos acompanham a mudança."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Sincronização da aparência por usuário e aplicativo.",
      "esperado": "Escolher Escuro no desktop e Claro no portal. Autenticar em outro computador e conferir as preferências de cada cliente, inclusive após trocar de workspace."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Cores por finalidade no desktop e no portal administrativo.",
      "esperado": "Comparar a ação de registrar uma despesa, a confirmação de sucesso e a ação destrutiva de excluir um registro nos dois temas."
    }
  },
  "arquiteturas": [
    "ARQ-11.01",
    "ARQ-11.02",
    "ARQ-11.03",
    "ARQ-11.04",
    "ARQ-11.05"
  ]
}
```

## Objetivo e limites

Verificar as decisões de biblioteca de componentes e temas. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-236 · Verificar que o portal funciona sem APIs do Electron e que o desktop não importa operações administrativas.
- ADR-236 · Confirmar que o servidor recusa a consulta ao chamado de outro usuário mesmo quando o componente visual é compartilhado.
- ADR-237 · Abrir e fechar um diálogo de confirmação. Verificar o foco inicial, a navegação interna e o retorno do foco ao controle de origem.
- ADR-237 · Alterar uma variável visual compartilhada e conferir o resultado no desktop e no portal sem duplicar componentes.
- ADR-238 · Fixar Claro no portal e Escuro no desktop. Alternar o sistema, conferir a manutenção das escolhas e depois voltar a Sistema em apenas um cliente.
- ADR-238 · Comparar a mesma tabela financeira nos dois temas. Verificar sinais, rótulos, contraste, foco pelo teclado e manutenção dos valores e moedas.
- ADR-239 · Escolher Sistema no desktop e comparar dois dispositivos com aparências opostas. Verificar que cada um acompanha o sistema local.
- ADR-239 · Trocar para uma conta sem preferência e simular a chegada tardia da resposta anterior. Verificar que a nova conta permanece em Sistema.
- ADR-240 · Conferir em escala de cinza se sinais e rótulos distinguem saldos positivos e negativos, avisos e erros.
- ADR-240 · Verificar contraste de textos e foco visível na navegação do desktop e do portal.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0736** — Revisar apps/desktop, apps/admin e packages/ui. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **desktop** — Renderer sem credencial. Expor a ação tipada pelo preload, conferir origem e argumentos no main e descartar respostas de sessão anterior.

Fontes · [ADR-236](../../adr/ADR-236.md) · [ARQ-11-clients](../../architecture/ARQ-11-clients.md) · [ADR-237](../../adr/ADR-237.md) · [ADR-238](../../adr/ADR-238.md) · [ADR-239](../../adr/ADR-239.md) · [ADR-240](../../adr/ADR-240.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
