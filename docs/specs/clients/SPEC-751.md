# SPEC-751 — Recuperação de gravações e revogação

```yaml
{
  "id": "SPEC-751",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-251.md",
    "docs/architecture/ARQ-11-clients.md",
    "docs/adr/ADR-252.md",
    "docs/adr/ADR-253.md",
    "docs/adr/ADR-254.md",
    "docs/adr/ADR-255.md",
    "docs/adr/ADR-256.md",
    "docs/adr/ADR-257.md",
    "docs/adr/ADR-258.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "desktop"
  ],
  "tarefas": {
    "TASK-0751": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-251",
    "ADR-252",
    "ADR-253",
    "ADR-254",
    "ADR-255",
    "ADR-256",
    "ADR-257",
    "ADR-258"
  ],
  "requisitos": {
    "FR-001": "ADR-251 · Se a conexão cair após o envio de uma gravação ao salvar na origem e trocar, avisar que o resultado ainda é desconhecido. Ao reconectar, o desktop consulta automaticamente o resultado da operação original. Se a dúvida persistir, oferecer “Verificar novamente”. Limitar as consultas automáticas. Os intervalos e limites ficam para especificação.",
    "FR-002": "ADR-252 · Se o desktop fechar antes de conhecer o resultado de um envio, preservar no mesmo dispositivo uma referência técnica temporária e protegida à operação original. Manter apenas o vínculo mínimo com usuário, workspace de origem, operação e sessão de origem para limpeza após encerramento remoto. Excluir valores, descrições, campos do formulário e credenciais desse registro.",
    "FR-003": "ADR-253 · Quando o usuário escolher “Sair” no desktop, avisar se houver salvamentos sem confirmação. Informar que a despesa pode ter sido registrada e orientar a conferência dos lançamentos no workspace de origem antes de cadastrá-la novamente.",
    "FR-004": "ADR-254 · Quando a sessão do desktop expirar por tempo, interromper as consultas e bloquear a exibição de pendências e resultados, inclusive respostas tardias. Manter as referências locais protegidas somente até o prazo original. A pendência não prolonga a sessão e um novo login não renova a referência.",
    "FR-005": "ADR-255 · Ao encerrar remotamente uma sessão, o servidor bloqueia novos acessos e renovações por aquela sessão e interrompe seus fluxos, mesmo que o dispositivo ainda não tenha recebido o aviso.",
    "FR-006": "ADR-256 · O servidor revalida a permissão de consultar o resultado conforme a ARQ-10 e a REV-04. Ao receber confirmação da revogação, o desktop interrompe as consultas afetadas, oculta os dados e remove imediatamente as referências locais correspondentes.",
    "FR-007": "ADR-257 · Quando o servidor confirmar a perda de acesso ao workspace ativo e a sessão continuar válida, o desktop interrompe as consultas afetadas, aplica a limpeza das referências e remove da tela o conteúdo, a identificação, os filtros e as seleções do espaço anterior. Descartar respostas tardias, inclusive enquanto o seletor estiver aberto.",
    "FR-008": "ADR-258 · Quando o servidor confirmar que o usuário perdeu a permissão de consultar o recurso aberto, o desktop oculta imediatamente o conteúdo, interrompe as consultas afetadas, descarta respostas tardias e aplica a limpeza seletiva. Informar a perda de acesso sem identificar o recurso no aviso."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Verificação automática de salvamento após reconexão.",
      "esperado": "Simular perda da resposta após confirmar uma despesa de R$ 1.500,00. Conferir que as verificações automática e manual não geram outra gravação."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Verificação de salvamentos pendentes ao reabrir o desktop.",
      "esperado": "Fechar o aplicativo após o envio e antes da resposta. Reabrir com a mesma conta autorizada e conferir a consulta sem nova gravação ou mudança de workspace."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Remoção de referências pendentes ao sair da conta.",
      "esperado": "Sair sem conexão com referências de duas contas e vários workspaces. Conferir o aviso, a saída imediata e a limpeza restrita à conta que saiu."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Referências pendentes quando a sessão expira por tempo.",
      "esperado": "Expirar a sessão durante a consulta e entregar uma resposta tardia. Conferir que nenhuma pendência ou resposta aparece na tela bloqueada ou para outra conta."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Remoção de referências após encerramento remoto da sessão.",
      "esperado": "Encerrar uma entre duas sessões da mesma conta no mesmo computador. Verificar o bloqueio no servidor e a limpeza restrita à sessão selecionada, inclusive se o aviso chegar após outro login."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Verificar Remoção seletiva de referências após revogação de acesso.",
      "esperado": "Revogar o acesso a uma de duas contas bancárias no mesmo espaço. Conferir a limpeza seletiva e a continuidade da consulta autorizada na outra conta."
    },
    "CT-007": {
      "rev": 1,
      "cobre": [
        "FR-007"
      ],
      "acao": "Verificar Escolha explícita após perda de acesso ao workspace ativo.",
      "esperado": "Revogar o acesso ao espaço ativo durante uma consulta. Entregar a resposta atrasada e verificar que a tela permanece neutra até a escolha, inclusive quando resta um único destino."
    },
    "CT-008": {
      "rev": 1,
      "cobre": [
        "FR-008"
      ],
      "acao": "Verificar Retorno à lista autorizada após perda de acesso ao recurso aberto.",
      "esperado": "Revogar a consulta de uma conta durante o carregamento. Conferir que uma resposta tardia não restaura o detalhe, o filtro ou o saldo anterior."
    }
  },
  "arquiteturas": [
    "ARQ-11.16",
    "ARQ-11.17",
    "ARQ-11.18",
    "ARQ-11.19",
    "ARQ-11.20",
    "ARQ-11.21",
    "ARQ-11.22",
    "ARQ-11.23"
  ]
}
```

## Objetivo e limites

Verificar as decisões de recuperação de gravações e revogação. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-251 · Simular resultado inconclusivo, seguido de falha confirmada. Conferir a suspensão da troca e a retomada autorizada do formulário na origem.
- ADR-251 · Cancelar a troca ou revogar o acesso ao destino antes de receber um sucesso tardio. Conferir que o aplicativo não muda de workspace.
- ADR-252 · Entrar com outra conta ou revogar a permissão na origem. Conferir que o resultado permanece inacessível.
- ADR-252 · Verificar a remoção após confirmação e após expiração, sem inferir falha pela passagem do tempo.
- ADR-253 · Simular uma confirmação tardia após a saída. Conferir que não há nova gravação, restauração de referência ou exposição do resultado.
- ADR-253 · Comparar o reinício após fechar o aplicativo com o reinício após escolher “Sair”. Somente o primeiro permite recuperar a referência ainda válida.
- ADR-254 · Autenticar novamente a mesma conta dentro do prazo. Conferir a autorização atual e a consulta sem nova gravação, extensão do prazo ou troca de workspace.
- ADR-254 · Deixar a referência vencer durante o bloqueio. Conferir sua remoção e a ausência de consulta após o login.
- ADR-255 · Encerrar remotamente com o computador desconectado. Simular tanto a confirmação antes do vencimento quanto o vencimento antes da reconexão.
- ADR-255 · Simular uma queda de rede sem encerramento e uma resposta tardia após encerramento confirmado. Conferir que a queda isolada preserva a referência válida e a resposta tardia não a restaura.
- ADR-256 · Revogar o acesso ao workspace inteiro. Conferir que as referências do usuário em outros espaços e as de outros usuários permanecem intactas.
- ADR-256 · Simular uma queda de rede e depois uma revogação confirmada seguida de resposta tardia. Verificar que somente a revogação provoca a limpeza e que a resposta não restaura a referência.
- ADR-257 · Comparar uma lista vazia confirmada com uma falha de rede. Verificar o acesso ao suporte sem workspace ativo e a distinção entre os avisos.
- ADR-257 · Revogar o destino entre a listagem e a escolha. Conferir que nenhum dado dele é exibido.
- ADR-258 · Repetir com projeto, documento e carteira de criptoativos. Verificar a lista com um único item restante e com nenhum, sem seleção automática.
- ADR-258 · Comparar a perda de acesso à seção com a perda de acesso ao workspace inteiro e conferir o destino de cada caso.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0751** — Revisar apps/desktop, apps/admin e packages/ui. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **desktop** — Renderer sem credencial. Expor a ação tipada pelo preload, conferir origem e argumentos no main e descartar respostas de sessão anterior.

Fontes · [ADR-251](../../adr/ADR-251.md) · [ARQ-11-clients](../../architecture/ARQ-11-clients.md) · [ADR-252](../../adr/ADR-252.md) · [ADR-253](../../adr/ADR-253.md) · [ADR-254](../../adr/ADR-254.md) · [ADR-255](../../adr/ADR-255.md) · [ADR-256](../../adr/ADR-256.md) · [ADR-257](../../adr/ADR-257.md) · [ADR-258](../../adr/ADR-258.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
