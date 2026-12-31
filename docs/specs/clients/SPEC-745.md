# SPEC-745 — Navegação e troca de espaço

```yaml
{
  "id": "SPEC-745",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-245.md",
    "docs/architecture/ARQ-11-clients.md",
    "docs/adr/ADR-246.md",
    "docs/adr/ADR-247.md",
    "docs/adr/ADR-248.md",
    "docs/adr/ADR-249.md",
    "docs/adr/ADR-250.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "desktop"
  ],
  "tarefas": {
    "TASK-0745": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-245",
    "ADR-246",
    "ADR-247",
    "ADR-248",
    "ADR-249",
    "ADR-250"
  ],
  "requisitos": {
    "FR-001": "ADR-245 · No aplicativo desktop, agrupar os destinos da navegação principal em uma barra lateral esquerda recolhível. Exibir ícones e nomes quando expandida. Quando recolhida, mostrar ícones com identificação ao passar o ponteiro ou receber foco. Preservar nomes acessíveis, navegação por teclado e identificação da tela ativa nos dois modos, inclusive sem depender da cor.",
    "FR-002": "ADR-246 · Organizar a barra lateral esquerda do desktop por tarefa conforme o mapa de navegação da ARQ-11.11. Manter Dashboard e Assistente de IA no acesso direto. Agrupar os destinos em Financeiro, Planejamento, Importação e documentos, Análises e Cadastros. Reservar o rodapé para Configurações e Central de Ajuda e Sugestões.",
    "FR-003": "ADR-247 · Na barra lateral do desktop, permitir expandir e recolher cada grupo de navegação separadamente. Abrir Planejamento mantém Financeiro aberto se o usuário já o tiver expandido. Recolher o grupo da tela em uso preserva a tela e mantém no cabeçalho do grupo uma indicação de localização ativa.",
    "FR-004": "ADR-248 · No desktop, guardar no dispositivo o estado expandido ou recolhido da barra lateral e de cada grupo. Separar a configuração por usuário e workspace. Recolher a barra inteira preserva as escolhas individuais dos grupos.",
    "FR-005": "ADR-249 · Ao trocar de workspace no desktop, abrir a tela inicial da mesma funcionalidade se ela estiver disponível e autorizada no destino. Caso contrário, abrir o dashboard autorizado ou a visão inicial permitida. Acesso à seção no espaço anterior não concede acesso no novo.",
    "FR-006": "ADR-250 · Antes de trocar de workspace no desktop, se houver alterações não salvas, manter o espaço de origem ativo e identificar a origem e o destino no aviso."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Barra lateral esquerda recolhível no desktop.",
      "esperado": "Expandir e recolher a barra pelo teclado. Verificar foco, identificação dos ícones e indicação da tela ativa nos dois modos."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Navegação do desktop organizada por tarefa.",
      "esperado": "Conferir a cobertura das funcionalidades do desktop e a ausência das opções administrativas e adiadas."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Expansão independente dos grupos da barra lateral.",
      "esperado": "Abrir Financeiro e Planejamento, alternar entre Cartões e Fluxo de caixa e verificar que ambos os grupos continuam abertos."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Preferências locais da barra lateral por usuário e workspace.",
      "esperado": "Abrir grupos diferentes nos espaços pessoal e familiar. Recolher a barra em apenas um deles, reiniciar o aplicativo e conferir os dois estados e os grupos ao expandir."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Continuidade da seção autorizada ao trocar de workspace.",
      "esperado": "Trocar de espaço com um cartão selecionado e filtros ativos. Verificar a lista do destino sem a seleção, os filtros ou os dados anteriores."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Verificar Alterações não salvas ao trocar de workspace.",
      "esperado": "Iniciar uma despesa pessoal e solicitar a troca para o espaço familiar. Verificar que o registro ocorre apenas na origem e que o destino só abre após sucesso confirmado."
    }
  },
  "arquiteturas": [
    "ARQ-11.10",
    "ARQ-11.11",
    "ARQ-11.12",
    "ARQ-11.13",
    "ARQ-11.14",
    "ARQ-11.15"
  ]
}
```

## Objetivo e limites

Verificar as decisões de navegação e troca de espaço. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-245 · Abrir o painel de composição no dashboard e conferir que o workspace permanece identificado e a navegação continua acessível ao fechar o painel.
- ADR-245 · Trocar para um espaço com menos permissões e verificar a atualização dos destinos e a recusa no servidor de uma operação sem autorização.
- ADR-246 · Localizar pelo teclado a carteira de criptoativos, a leitura de comprovantes e as preferências de personalização.
- ADR-246 · Trocar de workspace e verificar os destinos e ações disponíveis com as novas permissões.
- ADR-247 · Com Fluxo de caixa ativo, recolher Planejamento pelo teclado. Conferir a indicação de tela ativa e o anúncio do estado recolhido.
- ADR-247 · Expandir todos os grupos em uma janela baixa e verificar que a rolagem da lista mantém os atalhos e o rodapé visíveis.
- ADR-248 · Alternar usuários no mesmo dispositivo e verificar que as configurações não se misturam. Revogar uma permissão e conferir que o destino não reaparece na restauração.
- ADR-248 · Entrar em outro computador e conferir que o tema é recuperado sem copiar a organização da barra do primeiro dispositivo.
- ADR-249 · Alternar para um workspace sem permissão para Documentos. Conferir o retorno à visão inicial autorizada e a atualização do menu.
- ADR-249 · Atrasar uma consulta do primeiro espaço até depois da troca. Verificar que ela não substitui o conteúdo do segundo.
- ADR-250 · Exercitar descarte e continuidade da edição separadamente. Conferir que nenhuma das duas ações grava a despesa.
- ADR-250 · Simular campo inválido, perda de conexão e revogação de acesso. Conferir que a troca fica suspensa e que os dados permanecem visíveis apenas enquanto autorizados.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0745** — Revisar apps/desktop, apps/admin e packages/ui. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **desktop** — Renderer sem credencial. Expor a ação tipada pelo preload, conferir origem e argumentos no main e descartar respostas de sessão anterior.

Fontes · [ADR-245](../../adr/ADR-245.md) · [ARQ-11-clients](../../architecture/ARQ-11-clients.md) · [ADR-246](../../adr/ADR-246.md) · [ADR-247](../../adr/ADR-247.md) · [ADR-248](../../adr/ADR-248.md) · [ADR-249](../../adr/ADR-249.md) · [ADR-250](../../adr/ADR-250.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
