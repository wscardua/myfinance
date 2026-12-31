# SPEC-684 — Titularidade e permissões de projetos

```yaml
{
  "id": "SPEC-684",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-184.md",
    "docs/architecture/ARQ-10-security.md",
    "docs/adr/ADR-185.md",
    "docs/adr/ADR-186.md",
    "docs/adr/ADR-187.md",
    "docs/adr/ADR-188.md",
    "docs/adr/ADR-189.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "security",
    "financial"
  ],
  "tarefas": {
    "TASK-0684": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-184",
    "ADR-185",
    "ADR-186",
    "ADR-187",
    "ADR-188",
    "ADR-189"
  ],
  "requisitos": {
    "FR-001": "ADR-184 · Antes de sair do workspace, o titular pode propor a transferência de um projeto a outro participante elegível do mesmo espaço. O destinatário pode aceitar ou recusar. A titularidade permanece com o proponente durante a espera e em caso de recusa.",
    "FR-002": "ADR-185 · Se o vínculo do titular com o workspace terminar, por saída voluntária ou involuntária, sem transferência concluída, preservar o projeto com titularidade pendente. Não atribuir a titularidade automaticamente a um administrador ou a outro participante.",
    "FR-003": "ADR-186 · Para assumir um projeto com titularidade pendente, um participante elegível deve solicitar a titularidade e obter a aprovação de outra pessoa autorizada. Ambos precisam ter acesso válido ao projeto. O solicitante não pode aprovar o próprio pedido, mesmo que seu papel permita aprovar pedidos de terceiros.",
    "FR-004": "ADR-187 · Enquanto estiver ativo no workspace, o titular pode indicar voluntariamente um participante autorizado como sucessor de um projeto. Pode substituir ou revogar a indicação antes de sair. A indicação não altera a titularidade nem amplia o acesso ao projeto.",
    "FR-005": "ADR-188 · Na V1.0, o titular de um projeto ativo pode conceder e revogar individualmente a permissão para editar cronograma, marcos e orçamento previsto. A concessão vale apenas para o projeto indicado.",
    "FR-006": "ADR-189 · Na transferência voluntária, na regularização ou na sucessão de um projeto, apresentar ao novo titular a lista dos editores anteriores. Permitir que confirme individualmente os colaboradores elegíveis ao assumir o projeto ou depois."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Transferência voluntária de projeto com aceite do destinatário.",
      "esperado": "Na L03, conferir que a proposta pendente e a recusa preservam o titular. Simular a perda de elegibilidade do destinatário e, separadamente, a saída do proponente antes da confirmação. Verificar que nenhum aceite tardio efetiva a troca. Em uma transferência válida, conferir que o novo titular continua sem acesso a um extrato privado vinculado, inclusive pela busca e pelos indicadores derivados."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Consulta a projetos com titularidade pendente.",
      "esperado": "Na L03, simular a saída do titular de um projeto compartilhado. Conferir que um participante anterior ainda autorizado consulta o orçamento, mas não consegue editar, excluir ou adicionar membros. Verificar o bloqueio para um novo membro, um participante com acesso revogado e outro que retornou por convite. Repetir com projeto privado e conferir que nenhum deles obtém acesso. Verificar que a consulta ao projeto não revela um extrato privado vinculado."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Regularização da titularidade de projeto com aprovação de outro participante.",
      "esperado": "Na L03, tentar aprovar o próprio pedido e repetir com um administrador sem acesso ao projeto. Revogar a permissão de um dos participantes entre o pedido e a confirmação e verificar que a troca continua bloqueada. Com duas pessoas autorizadas, conferir a mudança de titular, o registro de auditoria e a preservação das restrições de um documento vinculado. Tentar confirmar outro pedido após a regularização e verificar que a titularidade já definida permanece intacta."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Indicação prévia de sucessor para projeto sem outro aprovador.",
      "esperado": "Na L03, simular a saída de um titular que indicou o único participante restante. Conferir que a titularidade só muda após o aceite e a revalidação. Repetir com indicação revogada, substituída, vínculo encerrado e transferência sem aceite. Verificar que nenhum desses registros autoriza a sucessão. Com outro aprovador habilitado, conferir a aplicação do ADR-186."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Permissão individual para editar o planejamento de um projeto.",
      "esperado": "Na L03, conceder edição a um de dois leitores em apenas um projeto. Conferir que somente ele consegue atualizar o cronograma desse projeto e que alterar o orçamento previsto preserva os lançamentos efetivos. Revogar a edição com o formulário aberto e verificar que o salvamento é recusado e a consulta ainda autorizada permanece disponível. Repetir com perda da permissão pelo papel e com titularidade pendente."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Verificar Confirmação individual dos editores pelo novo titular.",
      "esperado": "Na L03, repetir os cenários nas três formas de troca de titular. Com dois editores elegíveis, confirmar apenas um ao assumir. Conferir que somente ele consegue salvar e que o outro mantém a consulta, mas não consegue salvar um formulário aberto antes da troca. Confirmar o segundo posteriormente e revalidar suas permissões. Repetir com perda da permissão pelo papel e verificar o bloqueio."
    }
  },
  "arquiteturas": [
    "ARQ-10.11",
    "ARQ-10.12",
    "ARQ-10.13",
    "ARQ-10.14",
    "ARQ-10.15",
    "ARQ-10.16"
  ]
}
```

## Objetivo e limites

Verificar as decisões de titularidade e permissões de projetos. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.



## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0684** — Revisar backend/src/finance/modules/planning e seus consumidores públicos. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.
- **financial** — Financial usa decimal exato e moeda explícita. Compare o saldo com as partidas por moeda e data de efeito. Reenvio da intenção não duplica efeitos. Preserve liquidações e separe projeções.

Fontes · [ADR-184](../../adr/ADR-184.md) · [ARQ-10-security](../../architecture/ARQ-10-security.md) · [ADR-185](../../adr/ADR-185.md) · [ADR-186](../../adr/ADR-186.md) · [ADR-187](../../adr/ADR-187.md) · [ADR-188](../../adr/ADR-188.md) · [ADR-189](../../adr/ADR-189.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
