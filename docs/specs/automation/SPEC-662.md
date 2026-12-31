# SPEC-662 — Agendamento e retomada

```yaml
{
  "id": "SPEC-662",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-162.md",
    "docs/architecture/ARQ-09-events.md",
    "docs/adr/ADR-163.md",
    "docs/adr/ADR-164.md",
    "docs/adr/ADR-165.md",
    "docs/adr/ADR-166.md",
    "docs/adr/ADR-167.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "async",
    "operations",
    "security"
  ],
  "tarefas": {
    "TASK-0662": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-162",
    "ADR-163",
    "ADR-164",
    "ADR-165",
    "ADR-166",
    "ADR-167"
  ],
  "requisitos": {
    "FR-001": "ADR-162 · O domínio responsável registra a decisão humana e o evento de resolução na mesma transação pelo Transactional Outbox. O evento aciona a verificação das etapas dependentes. Para detectar divergências persistentes, o agendador e o worker existentes conferem periodicamente, em lotes limitados, as tarefas que continuam aguardando revisão.",
    "FR-002": "ADR-163 · Após uma interrupção, Automation identifica cada ocorrência pelo agendamento e pelo instante previsto. Considerar a versão da regra aplicável à ocorrência, o calendário e o fuso do contexto. Distinguir o instante previsto do instante real de processamento. Conferir as ocorrências já enfileiradas, em execução, concluídas ou tratadas anteriormente para evitar duplicidade, inclusive se a recuperação for interrompida.",
    "FR-003": "ADR-164 · Automation define a política de concorrência por rotina e escopo dos recursos compartilhados. Preservar a identidade de cada ocorrência e sua associação à execução responsável. A chegada de um novo horário, por si só, não cancela a execução anterior.",
    "FR-004": "ADR-165 · Quando Automation e a fila persistente compartilham o PostgreSQL, registrar a ocorrência e criar a tarefa ou vinculá-la a uma tarefa compatível na mesma transação curta. Usar o contrato da fila e respeitar as REV-03, REV-04 e REV-08.",
    "FR-005": "ADR-166 · Ao alterar o horário de uma rotina, registrar uma nova versão da configuração com o instante de início da vigência e o fuso aplicável. Permitir vigência futura. Automation usa a regra anterior para instantes previstos antes da mudança e a nova a partir do instante de vigência, inclusive. Preservar as versões aplicadas, o histórico e as tarefas em execução, conforme as REV-04, REV-07 e REV-08.",
    "FR-006": "ADR-167 · Ao reativar uma rotina, apresentar ao administrador autorizado o período da pausa, as ocorrências afetadas e o próximo horário previsto. Por padrão, retomar apenas os próximos agendamentos. Exigir escolha explícita para recuperar também as ocorrências históricas elegíveis do intervalo suspenso."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Liberação após revisão humana por evento e reconciliação periódica.",
      "esperado": "Interromper o processamento após persistir a decisão e o evento. Verificar que a conferência libera a etapa elegível e a entrega tardia não a duplica."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Recuperação de agendamentos perdidos por finalidade.",
      "esperado": "Simular três dias de indisponibilidade com uma data já enfileirada, uma cotação histórica disponível e outra ausente. Repetir a recuperação e conferir a ausência de duplicatas e a indicação da lacuna."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Sobreposição de execuções agendadas por rotina e escopo.",
      "esperado": "Iniciar uma conferência às 10h e simular novos horários às 10h15 e 10h30 após a leitura dos dados relevantes. Verificar que uma única conferência posterior cobre os dois horários pendentes sem cancelar a primeira."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Registro atômico da ocorrência agendada e do vínculo com a tarefa.",
      "esperado": "Interromper a transação entre o registro da ocorrência e a inclusão na fila. Conferir a reversão integral e uma única tarefa após o reinício."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Vigência explícita das alterações de horário de rotinas agendadas.",
      "esperado": "Mudar às 9h uma coleta diária das 8h para as 10h. Se a tarefa das 8h ainda estiver na fila e cobrir a mesma observação diária, conferir dois horários vinculados a uma tarefa. Repetir exigindo observações distintas e verificar a preservação de ambas."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Verificar Retomada configurável após pausa administrativa de uma rotina.",
      "esperado": "Pausar uma coleta diária por dois dias e reativá-la sem solicitar recuperação. Conferir que os horários da pausa permanecem registrados e somente as próximas coletas são programadas."
    }
  },
  "arquiteturas": [
    "ARQ-09.19",
    "ARQ-09.20",
    "ARQ-09.21",
    "ARQ-09.22",
    "ARQ-09.23",
    "ARQ-09.24"
  ]
}
```

## Objetivo e limites

Verificar as decisões de agendamento e retomada. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-162 · Fazer evento e conferência coincidirem. Conferir uma única liberação e a preservação das tentativas da tarefa.
- ADR-162 · Repetir com revisão adiada, outra dependência pendente, fonte alterada, acesso revogado, cancelamento e expiração. Verificar que nenhuma etapa inelegível avança.
- ADR-163 · Repor a janela de recorrências com uma exceção individual e conferir que nenhuma previsão gera uma liquidação automática.
- ADR-163 · Consolidar verificações de revisão e descartar um alerta cuja finalidade expirou. Verificar a rastreabilidade dos horários e a preservação das tarefas ainda necessárias.
- ADR-164 · Simular duas operações dependentes no mesmo escopo e uma independente em outro. Conferir a ordem das dependentes e a aplicação dos limites à independente.
- ADR-164 · Processar cotações de datas distintas em ordem inversa e conferir que cada resultado continua associado à data correta.
- ADR-165 · Simular perda da resposta após a confirmação e duas instâncias disputando o mesmo horário. Verificar uma ocorrência e um único vínculo com a tarefa.
- ADR-165 · Consolidar dois horários distintos e conferir que ambos apontam para a execução que os cobre. Simular também um horário expirado com descarte autorizado e verificar a justificativa.
- ADR-166 · Programar uma mudança futura e testar instantes imediatamente antes e exatamente no início de vigência. Conferir que somente a versão aplicável rege cada instante.
- ADR-166 · Recuperar horários perdidos durante uma interrupção que atravesse a mudança. Verificar a versão atribuída, a ausência de duplicidades e a preservação das execuções anteriores.
- ADR-167 · Solicitar a recuperação duas vezes com uma das datas já coberta. Verificar a ausência de duplicidade e a sinalização de uma data sem preço histórico.
- ADR-167 · Simular uma indisponibilidade que atravesse a pausa. Aplicar a política de falha técnica apenas aos horários fora dela. Verificar que uma tarefa previamente admitida não é cancelada pela pausa.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0662** — Revisar backend/src/finance/modules/automation e seus consumidores públicos. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **async** — Revalidar o acesso também no worker. Interromper após o efeito e antes da confirmação. Retomar pela identidade da tarefa sem repetir efeitos confirmados.
- **operations** — Usar apenas ambiente local, sem publicar. Registrar saída, falhas e recuperação sem segredos ou conteúdo privado. Encerrar os processos criados pelo ensaio.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [ADR-162](../../adr/ADR-162.md) · [ARQ-09-events](../../architecture/ARQ-09-events.md) · [ADR-163](../../adr/ADR-163.md) · [ADR-164](../../adr/ADR-164.md) · [ADR-165](../../adr/ADR-165.md) · [ADR-166](../../adr/ADR-166.md) · [ADR-167](../../adr/ADR-167.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
