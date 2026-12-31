# SPEC-855 — Estado local, dados remotos e gráficos

```yaml
{
  "id": "SPEC-855",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-355.md",
    "docs/architecture/ARQ-11-clients.md",
    "docs/adr/ADR-356.md",
    "docs/adr/ADR-357.md",
    "docs/adr/ADR-358.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "desktop"
  ],
  "tarefas": {
    "TASK-0855": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-355",
    "ADR-356",
    "ADR-357",
    "ADR-358"
  ],
  "requisitos": {
    "FR-001": "ADR-355 · Na V1.0, o desktop e o portal administrativo mantêm, cada um, uma camada de consultas comum às suas telas. Cada aplicativo controla a própria sessão e o próprio cache. A biblioteca de componentes recebe dados e ações de apresentação.",
    "FR-002": "ADR-356 · Na V1.0, adotar TanStack Query na camada de consultas com uma instância independente por aplicativo. Coordenar cache temporário de apresentação, carregamento, erros, atualização, invalidação, novas tentativas e consultas simultâneas equivalentes. Manter filtros em edição, seleções e rascunhos sob controle da interface.",
    "FR-003": "ADR-357 · Na V1.0, usar o estado local do React para controles isolados, campos em edição e rascunhos de formulários. Usar Zustand somente para estados visuais que componentes distantes do mesmo aplicativo precisam compartilhar, como a expansão do menu controlada pelo cabeçalho e pela barra lateral.",
    "FR-004": "ADR-358 · Na V1.0, adotar Recharts como base dos componentes React de apresentação reutilizáveis para gráficos financeiros. Começar pelo fluxo de caixa no dashboard financeiro. Aplicar os mesmos padrões aos gráficos previstos para patrimônio, receitas e despesas, investimentos, criptoativos, metas, orçamentos e simulações."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Separação entre estado da interface e dados do servidor.",
      "esperado": "Alterar um filtro e receber as respostas em ordem inversa. Conferir que apenas o resultado do filtro atual aparece e que um campo em edição permanece intacto."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar TanStack Query no desktop e no portal administrativo.",
      "esperado": "Solicitar a mesma leitura em dois componentes e conferir o compartilhamento da consulta em andamento. Repetir em outro workspace e verificar o isolamento."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar React para estado local e Zustand para estado visual compartilhado.",
      "esperado": "Recolher o menu pelo cabeçalho e conferir se o controle e a barra lateral refletem a mesma escolha, sem alterar o formulário em edição."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Recharts para gráficos financeiros.",
      "esperado": "Comparar data, moeda, natureza e valor de cada ponto com os dados originais e a tabela. Incluir saldos negativos, zero e projeções indisponíveis."
    }
  },
  "arquiteturas": [
    "ARQ-11.120",
    "ARQ-11.121",
    "ARQ-11.122",
    "ARQ-11.123"
  ]
}
```

## Objetivo e limites

Verificar as decisões de estado local, dados remotos e gráficos. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-355 · Trocar de workspace e receber uma resposta da origem. Verificar que ela não aparece no destino.
- ADR-355 · Revogar o acesso durante uma consulta no portal. Confirmar que uma resposta atrasada não restaura o indicador restrito.
- ADR-355 · Reconectar durante o preenchimento de um lançamento e verificar que a atualização não envia o formulário.
- ADR-356 · Revogar uma permissão com a consulta em andamento e conferir que a resposta tardia não repõe dados restritos.
- ADR-356 · Simular reconexão com uma gravação pendente e conferir que nenhuma nova gravação é enviada.
- ADR-356 · Verificar os gatilhos de atualização do painel e o limite total de tentativas de leitura entre cliente e transporte.
- ADR-357 · Alternar workspaces e contas no desktop. Conferir as preferências de menu e zoom e verificar que o portal mantém seu próprio estado.
- ADR-357 · Consultar um saldo e preencher um lançamento fictício. Conferir que o resultado da consulta e o rascunho permanecem fora do Zustand.
- ADR-358 · Conferir a distinção entre séries nos dois temas, com zoom, teclado e leitor de tela. Ativar a ocultação e verificar que nenhuma apresentação revela os montantes.
- ADR-358 · Medir o tempo de exibição e a resposta às interações com volumes representativos durante a implementação. Registrar os resultados antes de estabelecer limites de desempenho.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0855** — Revisar apps/desktop, apps/admin e packages/ui. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **desktop** — Renderer sem credencial. Expor a ação tipada pelo preload, conferir origem e argumentos no main e descartar respostas de sessão anterior.

Fontes · [ADR-355](../../adr/ADR-355.md) · [ARQ-11-clients](../../architecture/ARQ-11-clients.md) · [ADR-356](../../adr/ADR-356.md) · [ADR-357](../../adr/ADR-357.md) · [ADR-358](../../adr/ADR-358.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
