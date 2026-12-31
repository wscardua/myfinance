# SPEC-802 — Compatibilidade e distribuição gradual

```yaml
{
  "id": "SPEC-802",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-302.md",
    "docs/architecture/ARQ-11-clients.md",
    "docs/adr/ADR-303.md",
    "docs/adr/ADR-304.md",
    "docs/adr/ADR-305.md",
    "docs/adr/ADR-306.md",
    "docs/adr/ADR-307.md",
    "docs/adr/ADR-308.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "desktop"
  ],
  "tarefas": {
    "TASK-0802": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-302",
    "ADR-303",
    "ADR-304",
    "ADR-305",
    "ADR-306",
    "ADR-307",
    "ADR-308"
  ],
  "requisitos": {
    "FR-001": "ADR-302 · Manter uma matriz de compatibilidade para cada versão publicada do desktop. Nas cinco combinações da V1.0, registrar os requisitos mínimos e as versões de sistema validadas por arquitetura, incluindo a distribuição no Linux. Definir os valores concretos após validar os componentes e os pacotes.",
    "FR-002": "ADR-303 · Na V1.0, quando a matriz de compatibilidade indicar que o orgfin4u deixará de oferecer suporte a uma versão do sistema operacional, comunicar a mudança no desktop aos usuários da configuração afetada.",
    "FR-003": "ADR-304 · Na V1.0, oferecer atualizações opcionais pelo atualizador do desktop a grupos de instalações compatíveis. Controlar a distribuição por versão, sistema operacional e arquitetura. Acompanhar falhas de instalação e de inicialização em cada grupo antes de ampliar a oferta.",
    "FR-004": "ADR-305 · Na V1.0, o atualizador do desktop deve consultar o servidor antes de cada tentativa de instalação imediata ou agendada. Confirmar a liberação da versão escolhida para o sistema e a arquitetura de destino. Uma consulta anterior ao download ou ao agendamento não substitui essa confirmação.",
    "FR-005": "ADR-306 · Na V1.0, quando a retirada de uma versão atingir uma instalação já concluída, avisar o usuário no desktop e manter os detalhes na área de atualizações das configurações. Direcionar a comunicação pela versão instalada, pelo sistema operacional e pela arquitetura afetada.",
    "FR-006": "ADR-307 · Na V1.0, ao escolher “Solicitar suporte” no aviso de versão retirada, abrir no desktop um rascunho local da Central de Ajuda e Sugestões. Sugerir um assunto relacionado ao aviso e deixar a descrição para o usuário.",
    "FR-007": "ADR-308 · Na V1.0, exibir um indicador discreto de respostas do suporte não lidas na Central de Ajuda e Sugestões do desktop. Destacar os chamados correspondentes em “Minhas solicitações”. Manter o assunto e o conteúdo das mensagens dentro do chamado. A pesquisa por assunto pode localizar o protocolo sem exibir o assunto na lista. Contar cada chamado uma vez, separadamente das sugestões com novidades."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Matriz de compatibilidade do desktop por lançamento.",
      "esperado": "Comparar dois lançamentos com requisitos diferentes. Conferir a preservação do histórico e o aviso prévio aos usuários afetados."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Avisos por etapas de fim de suporte no desktop.",
      "esperado": "Comparar uma configuração afetada e outra ainda suportada. Conferir a data, as orientações e os detalhes nas configurações."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Distribuição gradual de atualizações opcionais do desktop.",
      "esperado": "Comparar grupos elegíveis e ainda não incluídos na mesma etapa, tanto na consulta manual quanto na automática."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Confirmação da liberação antes de instalar atualizações do desktop.",
      "esperado": "Retirar a versão após o download e após o agendamento. Verificar bloqueio, cancelamento do agendamento afetado e aviso ao usuário."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Aviso sobre versão retirada já instalada no desktop.",
      "esperado": "Comparar duas instalações da mesma versão em arquiteturas diferentes, com retirada para apenas uma delas. Conferir o aviso e os detalhes somente na instalação afetada."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Verificar Rascunho de suporte a partir do aviso de versão retirada.",
      "esperado": "Abrir e cancelar o rascunho. Verificar que nenhum conteúdo do formulário foi transmitido e nenhum protocolo foi criado."
    },
    "CT-007": {
      "rev": 1,
      "cobre": [
        "FR-007"
      ],
      "acao": "Verificar Indicador de respostas do suporte não lidas no desktop.",
      "esperado": "Receber duas respostas no mesmo chamado, consultar a lista e visualizar apenas a primeira. Conferir que o destaque permanece até a leitura da segunda."
    }
  },
  "arquiteturas": [
    "ARQ-11.67",
    "ARQ-11.68",
    "ARQ-11.69",
    "ARQ-11.70",
    "ARQ-11.71",
    "ARQ-11.72",
    "ARQ-11.73"
  ]
}
```

## Objetivo e limites

Verificar as decisões de compatibilidade e distribuição gradual. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-302 · Baixar manualmente um pacote para outro computador e testar o bloqueio da instalação no destino incompatível.
- ADR-302 · Simular um sistema cujo último pacote compatível esteja abaixo da versão mínima aceita pelo servidor. Conferir as orientações e a manutenção do bloqueio.
- ADR-303 · Dispensar o aviso, reabrir o aplicativo na mesma etapa e avançar para a seguinte. Verificar que a dispensa vale apenas para a etapa atual.
- ADR-303 · Após o encerramento, conferir separadamente uma versão do aplicativo ainda permitida e outra bloqueada pelo servidor.
- ADR-304 · Simular falhas de inicialização em uma arquitetura, pausar a expansão e verificar que o controle pode ser aplicado apenas à combinação afetada.
- ADR-304 · Retirar uma versão e conferir que o atualizador deixa de oferecê-la. Verificar que a política de atualização crítica continua independente das etapas opcionais.
- ADR-305 · Simular falta de conexão e indisponibilidade do servidor ao sair. Conferir o encerramento normal, a preservação do agendamento e a nova consulta antes da próxima tentativa.
- ADR-305 · Pausar a expansão para novos grupos e confirmar que uma instalação já elegível pode prosseguir quando o servidor autorizar a versão.
- ADR-306 · Simular a passagem de correção indisponível para liberada. Conferir a atualização do aviso sem interromper um formulário em edição.
- ADR-306 · Comparar uma versão retirada ainda permitida e uma bloqueada pelo servidor. Verificar que a retirada isolada não bloqueia novas operações nem inicia uma reversão.
- ADR-307 · Editar a versão, remover a arquitetura e enviar. Conferir o conteúdo recebido pelo suporte e a ausência de anexos automáticos. Repetir com todos os campos técnicos removidos.
- ADR-307 · Repetir o mesmo envio após perda da confirmação e verificar a existência de um único protocolo. Conferir a recusa de acesso por usuário sem permissão.
- ADR-308 · Repetir a confirmação de leitura de uma resposta antiga após a chegada de outra. Conferir que a nova permanece sinalizada.
- ADR-308 · Trocar de conta no mesmo dispositivo. Verificar que o indicador anterior desaparece e que o servidor recusa consultar ou marcar como lidas as respostas de outro autor.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0802** — Revisar apps/desktop, apps/admin e packages/ui. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **desktop** — Renderer sem credencial. Expor a ação tipada pelo preload, conferir origem e argumentos no main e descartar respostas de sessão anterior.

Fontes · [ADR-302](../../adr/ADR-302.md) · [ARQ-11-clients](../../architecture/ARQ-11-clients.md) · [ADR-303](../../adr/ADR-303.md) · [ADR-304](../../adr/ADR-304.md) · [ADR-305](../../adr/ADR-305.md) · [ADR-306](../../adr/ADR-306.md) · [ADR-307](../../adr/ADR-307.md) · [ADR-308](../../adr/ADR-308.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
