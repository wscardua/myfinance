# SPEC-795 — Instalação e recuperação do desktop

```yaml
{
  "id": "SPEC-795",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-295.md",
    "docs/architecture/ARQ-11-clients.md",
    "docs/adr/ADR-296.md",
    "docs/adr/ADR-297.md",
    "docs/adr/ADR-298.md",
    "docs/adr/ADR-299.md",
    "docs/adr/ADR-300.md",
    "docs/adr/ADR-301.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "desktop"
  ],
  "tarefas": {
    "TASK-0795": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-295",
    "ADR-296",
    "ADR-297",
    "ADR-298",
    "ADR-299",
    "ADR-300",
    "ADR-301"
  ],
  "requisitos": {
    "FR-001": "ADR-295 · Na V1.0, manter “Baixar atualização” disponível no desktop. Oferecer a preferência “Baixar atualizações automaticamente” por dispositivo, desativada por padrão. A verificação de disponibilidade permanece independente. Quando houver uma nova versão, iniciar a transferência somente por solicitação manual ou pela preferência automática previamente ativada naquele dispositivo.",
    "FR-002": "ADR-296 · Na V1.0, depois do download e da validação do pacote, mostrar a versão no desktop e aguardar uma escolha explícita.",
    "FR-003": "ADR-297 · Na V1.0, antes de encerrar o desktop para instalar agora ou ao sair, identificar o trabalho que depende do aplicativo. Se houver pendências, mostrar a situação de cada item e oferecer acesso direto à ação correspondente. Respeitar as permissões do workspace e do recurso em cada consulta e acesso, conforme a REV-04.",
    "FR-004": "ADR-298 · Na V1.0, o servidor define e aplica a versão mínima permitida para novas operações do desktop. O aplicativo informa a versão disponível, o motivo da atualização e, quando houver prazo, a data limite e o tempo restante.",
    "FR-005": "ADR-299 · Na V1.0, detectar uma instalação incompleta ou malsucedida e oferecer recuperação mesmo quando a janela principal do desktop não puder abrir. Preservar os dados e as configurações locais em todas as etapas.",
    "FR-006": "ADR-300 · Na V1.0, usar a página oficial de downloads do desktop para a primeira instalação e a reinstalação manual. Quando for possível identificar o sistema operacional e a arquitetura do processador com confiança, destacar o instalador correspondente entre os pacotes disponíveis e permitidos.",
    "FR-007": "ADR-301 · Incluir cinco combinações de sistema e processador no lançamento do desktop. Disponibilizar na página de downloads o instalador correspondente a cada combinação após a validação do pacote."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Download manual ou automático de atualizações do desktop.",
      "esperado": "Detectar uma nova versão com as configurações iniciais. Conferir que o pacote só começa a ser baixado após a ação manual."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Instalação de atualizações opcionais do desktop.",
      "esperado": "Agendar, minimizar, fechar em segundo plano e sair pela bandeja. Verificar que só a saída efetiva inicia a instalação."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Revisão guiada de pendências antes da instalação no desktop.",
      "esperado": "Combinar um formulário alterado com uma importação. Confirmar que o fim do envio não libera a instalação enquanto o formulário estiver pendente."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Atualizações obrigatórias do desktop conforme o risco.",
      "esperado": "Conferir os avisos antes do vencimento e a recusa de novas operações no limite do prazo, sem exigir nova sessão."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Recuperação assistida de falhas de atualização do desktop.",
      "esperado": "Interromper uma instalação e simular falha na abertura da janela principal. Verificar acesso à recuperação e nova tentativa sem perda de configurações ou dados locais."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Verificar Sugestão de instalador do desktop com escolha manual.",
      "esperado": "Conferir a sugestão e os dados do pacote em um dispositivo identificado. Verificar que abrir a página não inicia a transferência."
    },
    "CT-007": {
      "rev": 1,
      "cobre": [
        "FR-007"
      ],
      "acao": "Verificar Sistemas e arquiteturas do desktop na V1.0.",
      "esperado": "Para cada uma das cinco combinações, registrar a versão do sistema, a arquitetura, o pacote e o resultado de cada verificação antes da publicação."
    }
  },
  "arquiteturas": [
    "ARQ-11.60",
    "ARQ-11.61",
    "ARQ-11.62",
    "ARQ-11.63",
    "ARQ-11.64",
    "ARQ-11.65",
    "ARQ-11.66"
  ]
}
```

## Objetivo e limites

Verificar as decisões de instalação e recuperação do desktop. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-295 · Ativar a automação em um dispositivo e verificar que a preferência permanece desativada em outro.
- ADR-295 · Acompanhar e cancelar transferências com e sem tamanho conhecido durante o preenchimento de uma despesa. Conferir a preservação dos campos.
- ADR-295 · Concluir um download em cada modo e verificar que o aplicativo continua em execução sem instalar ou reiniciar por esse motivo.
- ADR-296 · Cancelar o agendamento e encerrar. Repetir com “Lembrar depois” e confirmar que nenhuma instalação começa.
- ADR-296 · Testar as duas formas de instalação com uma importação em andamento e alterações não salvas. Conferir que o trabalho permanece protegido e que a operação não é reenviada, conforme a REV-08.
- ADR-297 · Simular perda da confirmação do envio. Consultar a mesma tarefa e verificar que a importação ocorre uma única vez.
- ADR-297 · Criar uma pendência durante a revisão e conferir que a verificação final a detecta nos dois modos de instalação.
- ADR-298 · Simular bloqueio crítico com alterações locais e uma importação em processamento. Verificar preservação do trabalho, acesso à atualização e ausência de reinício forçado.
- ADR-298 · Confirmar que o bloqueio permanece após o download e termina quando a versão em execução atende ao mínimo exigido.
- ADR-299 · Testar a restauração com pacote válido, dados compatíveis e versão permitida. Repetir com cada condição ausente ou incerta e confirmar que a restauração fica indisponível.
- ADR-299 · Simular falhas consecutivas e verificar que o fluxo apresenta a reinstalação manual sem entrar em ciclo ou duplicar operações.
- ADR-300 · Simular arquitetura desconhecida e sistema sem pacote disponível. Conferir as instruções e a ausência de recomendação incompatível.
- ADR-300 · Escolher o pacote de outro computador e verificar se o arquivo baixado corresponde à seleção manual, inclusive na reinstalação.
- ADR-301 · Testar instalação, inicialização, compatibilidade dos componentes e desinstalação.
- ADR-301 · Conferir as notificações nativas com permissão concedida e recusada.
- ADR-301 · Testar verificação automática, download manual e automático opcional e instalação por escolha explícita.
- ADR-301 · Simular falha de atualização e testar a recuperação assistida, respeitando a versão mínima do aplicativo.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0795** — Revisar apps/desktop, apps/admin e packages/ui. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **desktop** — Renderer sem credencial. Expor a ação tipada pelo preload, conferir origem e argumentos no main e descartar respostas de sessão anterior.

Fontes · [ADR-295](../../adr/ADR-295.md) · [ARQ-11-clients](../../architecture/ARQ-11-clients.md) · [ADR-296](../../adr/ADR-296.md) · [ADR-297](../../adr/ADR-297.md) · [ADR-298](../../adr/ADR-298.md) · [ADR-299](../../adr/ADR-299.md) · [ADR-300](../../adr/ADR-300.md) · [ADR-301](../../adr/ADR-301.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
