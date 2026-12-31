# SPEC-693 — Sessões, recuperação e troca de e-mail

```yaml
{
  "id": "SPEC-693",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-193.md",
    "docs/architecture/ARQ-10-security.md",
    "docs/adr/ADR-194.md",
    "docs/adr/ADR-195.md",
    "docs/adr/ADR-196.md",
    "docs/adr/ADR-197.md",
    "docs/adr/ADR-198.md",
    "docs/adr/ADR-199.md",
    "docs/adr/ADR-200.md",
    "docs/adr/ADR-201.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "security",
    "database"
  ],
  "tarefas": {
    "TASK-0693": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-193",
    "ADR-194",
    "ADR-195",
    "ADR-196",
    "ADR-197",
    "ADR-198",
    "ADR-199",
    "ADR-200",
    "ADR-201"
  ],
  "requisitos": {
    "FR-001": "ADR-193 · A MD-03 define um papel por vínculo vigente no workspace e, separadamente, no máximo um papel administrativo por usuário. A sessão identifica a pessoa. O servidor revalida as permissões atuais em cada acesso.",
    "FR-002": "ADR-194 · Quando o servidor encerra uma sessão, sinalizar ativamente a interrupção de todos os fluxos associados a ela, inclusive os ociosos. Abranger o acompanhamento de tarefas, notificações, atualizações em tempo real e a transmissão de respostas da IA pelos contratos de comunicação. Preservar os fluxos das sessões do usuário que permanecerem válidas. Após a recuperação de senha ou a troca voluntária concluída com sucesso, interromper os fluxos de todas as sessões anteriores da conta.",
    "FR-003": "ADR-195 · Ao concluir com sucesso a recuperação de senha, o servidor invalida automaticamente todas as sessões anteriores da conta em todos os dispositivos, inclusive naquele usado para redefinir a senha. Impedir novos acessos e renovações pelas sessões invalidadas. Exigir novo login em cada dispositivo, sem criar uma sessão automaticamente no fim da recuperação.",
    "FR-004": "ADR-196 · Na V1.0, o servidor exige uma sessão autenticada válida e a confirmação da senha atual para que o usuário altere voluntariamente a senha. Após a troca bem-sucedida, invalidar todas as sessões anteriores da conta, inclusive a que iniciou a operação e as demais no mesmo dispositivo. Impedir o uso e a renovação das credenciais antigas e interromper os fluxos correspondentes.",
    "FR-005": "ADR-197 · Após concluir a recuperação de senha ou a troca voluntária, enviar um aviso ao e-mail verificado da conta e registrar um aviso privado no aplicativo. O evento é a mudança efetiva da senha. Uma solicitação inicial ou tentativa malsucedida não gera aviso de conclusão.",
    "FR-006": "ADR-198 · Para alterar o e-mail de acesso quando o usuário controla as duas caixas de entrada, o servidor valida a sessão ativa e a senha atual. Registrar a mudança como pendente e enviar uma confirmação individual com prazo de validade a cada endereço.",
    "FR-007": "ADR-199 · Enquanto controla o e-mail cadastrado, o usuário pode obter um código de recuperação de uso único para guardar fora da plataforma. Exigir a verificação do endereço cadastrado para emitir o código inicial.",
    "FR-008": "ADR-200 · Na V1.0, o usuário pode cadastrar antecipadamente um e-mail alternativo de recuperação. Ativar esse canal somente após confirmar o controle do e-mail principal e do alternativo.",
    "FR-009": "ADR-201 · Para substituir ou remover o e-mail alternativo de recuperação, exigir sessão válida, senha atual e confirmação pelo e-mail principal da conta. O usuário pode concluir a operação mesmo que tenha perdido o acesso ao alternativo anterior."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Gestão individual e conjunta das sessões ativas.",
      "esperado": "Abrir três sessões do mesmo usuário, duas no mesmo dispositivo. Encerrar uma delas remotamente e conferir que só ela perde acesso e renovação."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Interrupção dos fluxos de uma sessão encerrada.",
      "esperado": "Abrir fluxos em duas sessões do mesmo usuário e encerrar apenas uma. Conferir a interrupção dos fluxos ativos e ociosos dessa sessão e a continuidade dos demais."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Encerramento das sessões após recuperação de senha.",
      "esperado": "Abrir sessões no celular e no computador. Solicitar a recuperação e simular uma tentativa sem sucesso. Confirmar que a solicitação e a falha, por si sós, preservam ambas as sessões."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Nova sessão após troca voluntária de senha.",
      "esperado": "Abrir sessões no aplicativo e no navegador do celular e uma terceira no computador. Alterar a senha pelo aplicativo. Conferir que apenas ele recebe uma nova sessão e que nenhuma das três anteriores pode acessar dados ou ser renovada."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Avisos privados após alteração ou recuperação de senha.",
      "esperado": "Conferir os dois canais para cada tipo de alteração concluída, inclusive após falha na criação da nova sessão. Conferir a ausência de informações sensíveis."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Verificar Confirmação da troca nos dois endereços de e-mail.",
      "esperado": "Confirmar os endereços nas duas ordens. Conferir que login e recuperação continuam no e-mail anterior até a segunda confirmação válida e passam juntos para o novo endereço."
    },
    "CT-007": {
      "rev": 1,
      "cobre": [
        "FR-007"
      ],
      "acao": "Verificar Código de recuperação para substituir a confirmação do e-mail anterior.",
      "esperado": "Tentar emitir o código inicial sem verificar o endereço cadastrado. Conferir o bloqueio."
    },
    "CT-008": {
      "rev": 1,
      "cobre": [
        "FR-008"
      ],
      "acao": "Verificar E-mail alternativo pré-verificado para recuperação de acesso.",
      "esperado": "Tentar usar um endereço sem confirmação, cadastrado durante a recuperação ou associado a outra conta. Conferir que nenhum deles habilita a troca."
    },
    "CT-009": {
      "rev": 1,
      "cobre": [
        "FR-009"
      ],
      "acao": "Verificar Substituição e remoção do e-mail alternativo.",
      "esperado": "Remover o alternativo sem acesso à caixa antiga e sem indicar substituto. Conferir os avisos nos dois destinos e a recusa de códigos temporários emitidos para o endereço removido."
    }
  },
  "arquiteturas": [
    "ARQ-10.20",
    "ARQ-10.21",
    "ARQ-10.22",
    "ARQ-10.23",
    "ARQ-10.24",
    "ARQ-10.25",
    "ARQ-10.26",
    "ARQ-10.27",
    "ARQ-10.28"
  ]
}
```

## Objetivo e limites

Verificar as decisões de sessões, recuperação e troca de e-mail. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-193 · Encerrar todas as demais e conferir que a sessão atual permanece válida. Depois, sair da atual e verificar que ela também perde acesso.
- ADR-193 · Tentar listar e encerrar sessões de outro usuário. Conferir que o servidor recusa a operação sem expor dados das sessões alheias.
- ADR-194 · Atrasar o sinal de encerramento e tentar transmitir uma atualização de progresso, uma notificação e um trecho de resposta da IA. Conferir o bloqueio de cada envio pela verificação da sessão.
- ADR-194 · Acompanhar uma importação já aceita, encerrar a sessão e verificar que a tarefa continua enquanto autorizada. Recusar a reconexão pela sessão encerrada e conferir o acesso atual antes de retomar o acompanhamento por outra sessão.
- ADR-195 · Concluir a recuperação no celular. Verificar que as duas sessões perdem acesso e renovação, que seus fluxos são interrompidos e que o celular exige novo login.
- ADR-195 · Conferir que sessões de outra conta permanecem válidas e que o novo login não reativa sessões antigas.
- ADR-196 · Informar a senha atual incorreta e conferir que a troca não ocorre nem há emissão de nova sessão.
- ADR-196 · Simular falha na emissão após a troca e verificar que o cliente exige novo login sem restaurar as sessões antigas.
- ADR-196 · Repetir pelo fluxo de recuperação e conferir que nenhum cliente recebe uma sessão automática.
- ADR-197 · Tentar consultar o aviso com uma sessão encerrada e pela conta de outro membro do mesmo workspace. Verificar a recusa e a disponibilidade para o titular após autenticação.
- ADR-197 · Reprocessar o evento e conferir que o aplicativo mantém um único aviso para a mesma alteração. Verificar que um pedido de recuperação sem conclusão não produz aviso de senha alterada.
- ADR-198 · Repetir uma confirmação e combinar confirmações de solicitações diferentes. Verificar que nenhuma dessas situações conclui a troca.
- ADR-198 · Cancelar uma solicitação ou deixar o prazo expirar após a primeira confirmação. Conferir que o cadastro permanece inalterado mesmo com uma tentativa tardia de confirmação.
- ADR-199 · Verificar que senha incorreta, código de outra conta ou ausência de confirmação do novo endereço impedem a troca. Conferir o limite de tentativas.
- ADR-199 · Concluir uma troca válida, conferir a atualização de login e recuperação, a emissão do substituto e o aviso sem códigos ao endereço anterior. Tentar reutilizar o código anterior e conferir a recusa.
- ADR-200 · Verificar que senha incorreta, código expirado ou ausência de confirmação do novo endereço impedem a alteração. Conferir o limite de tentativas.
- ADR-200 · Concluir uma troca válida, verificar a atualização de login e recuperação e conferir a confirmação ao usuário e o aviso ao endereço anterior.
- ADR-201 · Em uma substituição, confirmar apenas o endereço principal e verificar que o novo alternativo ainda não está ativo. Concluir a confirmação pelo novo endereço e verificar que os avisos não contêm códigos nem o novo endereço.
- ADR-201 · Repetir os dois cenários com um código guardado válido e com um já utilizado. Conferir que o estado de cada código permanece inalterado.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0693** — Revisar backend/src/finance/modules/identity e seus consumidores públicos. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.
- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.

Fontes · [ADR-193](../../adr/ADR-193.md) · [ARQ-10-security](../../architecture/ARQ-10-security.md) · [ADR-194](../../adr/ADR-194.md) · [ADR-195](../../adr/ADR-195.md) · [ADR-196](../../adr/ADR-196.md) · [ADR-197](../../adr/ADR-197.md) · [ADR-198](../../adr/ADR-198.md) · [ADR-199](../../adr/ADR-199.md) · [ADR-200](../../adr/ADR-200.md) · [ADR-201](../../adr/ADR-201.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
