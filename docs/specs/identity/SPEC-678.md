# SPEC-678 — Rotinas delegadas e suspensão

```yaml
{
  "id": "SPEC-678",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-178.md",
    "docs/architecture/ARQ-10-security.md",
    "docs/adr/ADR-179.md",
    "docs/adr/ADR-180.md",
    "docs/adr/ADR-181.md",
    "docs/adr/ADR-182.md",
    "docs/adr/ADR-183.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "security",
    "database"
  ],
  "tarefas": {
    "TASK-0678": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-178",
    "ADR-179",
    "ADR-180",
    "ADR-181",
    "ADR-182",
    "ADR-183"
  ],
  "requisitos": {
    "FR-001": "ADR-178 · Ao configurar uma rotina que cria recursos de usuário em um workspace, sugerir o criador da rotina como titular e exigir confirmação explícita. Se outra pessoa for indicada, exigir que ela aceite a titularidade antes da criação. A configuração da rotina por si só não concede acesso aos recursos criados.",
    "FR-002": "ADR-179 · Nas rotinas de criação de recursos de usuário do ADR-178, registrar o escopo aceito pelo titular e comparar cada configuração proposta com esse escopo. Considerar as origens dos dados, os tipos de recurso criados e o público autorizado.",
    "FR-003": "ADR-180 · Enquanto o titular avalia uma mudança de escopo, manter a configuração aceita separada da proposta. Executar apenas a versão vigente já aceita, desde que o servidor consiga isolá-la e confirme as permissões atuais. Nenhum parâmetro pendente pode ser utilizado, inclusive um novo horário incluído na mesma proposta.",
    "FR-004": "ADR-181 · Ao corrigir uma proposta de mudança de escopo, registrar a nova versão e invalidar a anterior na mesma operação. Se a substituição falhar, não aplicar a mudança parcialmente. Vincular o aceite do titular à versão que ele examinou.",
    "FR-005": "ADR-182 · Ao encerrar o vínculo de um membro com o workspace, encerrar também suas seleções individuais para consulta a contas, documentos, projetos e carteiras de criptoativos de terceiros com visibilidade restrita. Preservar o histórico para auditoria.",
    "FR-006": "ADR-183 · Durante a suspensão temporária do vínculo, bloquear o acesso do membro ao workspace. Preservar as seleções individuais de consulta a recursos restritos de terceiros e permitir que o titular de cada recurso revise e retire seleções durante a suspensão."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Titularidade explícita de recursos criados por rotinas automáticas.",
      "esperado": "Na L03, simular uma importação configurada por um membro para outro. Verificar o bloqueio antes da aceitação e a criação privada para o titular após a aceitação. Retirar o acesso à origem antes da execução seguinte e conferir que a importação fica bloqueada, sem revelar o extrato ao criador nem alterar documentos anteriores."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Renovação da aceitação por mudança de escopo da rotina.",
      "esperado": "Na L03, alterar somente o horário e conferir a preservação da aceitação. Em cenários separados, incluir outra conta, mudar o tipo de documento e alterar o público. Conferir que a versão alterada aguarda nova aceitação em cada caso. Combinar uma mudança de horário com a inclusão de uma conta e verificar que o ajuste de agenda não dispensa a aceitação. Após o aceite, revogar o acesso à origem e conferir o bloqueio da importação."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Continuidade da rotina durante a espera por nova aceitação.",
      "esperado": "Na L03, propor a inclusão da conta B e uma mudança de horário em uma rotina que importa apenas a conta A. Durante a espera, conferir que a execução usa o horário vigente e acessa somente A. Em cenários separados, revogar o acesso a A, impedir o isolamento das versões e pausar explicitamente a rotina. Verificar a suspensão e o pedido de revisão nos dois primeiros casos e o respeito à pausa no terceiro."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Substituição de proposta pendente em uma única operação.",
      "esperado": "Na L03, abrir no celular uma proposta para incluir a conta B em uma importação da conta A. Em outro dispositivo, substituir B por C. Conferir que o aceite na tela antiga não autoriza C e que a rotina continua usando apenas A enquanto válida. Inverter a ordem e conferir que o aceite de B é preservado. Simular falha durante a substituição e verificar que a proposta anterior permanece pendente se nenhuma outra ação a tiver alterado."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Nova seleção de membros após retorno ao workspace.",
      "esperado": "Na L03, encerrar o vínculo de alguém com acesso a dois documentos restritos de terceiros e convidá-lo novamente com o mesmo papel. Conferir que ambos permanecem inacessíveis, inclusive em buscas e respostas da IA, e que um documento compartilhado com o espaço continua disponível se o papel permitir. Selecionar o novo vínculo apenas para o primeiro documento e verificar que o segundo permanece restrito. Conferir a distinção dos dois vínculos na auditoria."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Verificar Revalidação da consulta após suspensão temporária.",
      "esperado": "Na L03, suspender um membro selecionado para dois documentos restritos de terceiros. Conferir o bloqueio de ambos durante a suspensão. Retirar a seleção do primeiro e reativar o mesmo vínculo. Com papel elegível, conferir que apenas o segundo volta a aparecer nas consultas autorizadas. Repetir com um papel que impeça a consulta aos dois e verificar que nenhum fica disponível. Conferir que uma delegação já encerrada permanece inativa."
    }
  },
  "arquiteturas": [
    "ARQ-10.05",
    "ARQ-10.06",
    "ARQ-10.07",
    "ARQ-10.08",
    "ARQ-10.09",
    "ARQ-10.10"
  ]
}
```

## Objetivo e limites

Verificar as decisões de rotinas delegadas e suspensão. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.



## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0678** — Revisar backend/src/finance/modules/identity e seus consumidores públicos. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.
- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.

Fontes · [ADR-178](../../adr/ADR-178.md) · [ARQ-10-security](../../architecture/ARQ-10-security.md) · [ADR-179](../../adr/ADR-179.md) · [ADR-180](../../adr/ADR-180.md) · [ADR-181](../../adr/ADR-181.md) · [ADR-182](../../adr/ADR-182.md) · [ADR-183](../../adr/ADR-183.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
