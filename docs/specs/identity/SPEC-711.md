# SPEC-711 — Ciclo de vida de espaços e cópias

```yaml
{
  "id": "SPEC-711",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-211.md",
    "docs/architecture/ARQ-10-security.md",
    "docs/adr/ADR-212.md",
    "docs/adr/ADR-213.md",
    "docs/adr/ADR-214.md",
    "docs/adr/ADR-215.md",
    "docs/adr/ADR-216.md",
    "docs/adr/ADR-217.md",
    "docs/adr/ADR-218.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "security",
    "database"
  ],
  "tarefas": {
    "TASK-0711": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-211",
    "ADR-212",
    "ADR-213",
    "ADR-214",
    "ADR-215",
    "ADR-216",
    "ADR-217",
    "ADR-218"
  ],
  "requisitos": {
    "FR-001": "ADR-211 · Na FEATURE 30, exigir confirmação explícita para cada ação. Antes da confirmação, identificar o workspace e explicar o impacto sobre seus membros, dados e automações, respeitando a visibilidade de cada recurso conforme a REV-04.",
    "FR-002": "ADR-212 · Na FEATURE 30, somente o proprietário pode desativar e reativar o workspace compartilhado por padrão. Ele pode conceder e revogar cada permissão separadamente para membros elegíveis daquele espaço. Autorizar uma ação não autoriza a outra.",
    "FR-003": "ADR-213 · Ao reativar o workspace da FEATURE 30, manter suspensas as automações pausadas pela desativação, inclusive os alertas agendados. A permissão de reativação por si só não permite gerenciar essas rotinas.",
    "FR-004": "ADR-214 · Na V1.0 da FEATURE 30, somente o proprietário atual do workspace compartilhado pode solicitar e confirmar sua exclusão definitiva. O servidor verifica a titularidade naquele espaço nas duas etapas, mesmo se estiver inativo. Se o solicitante perder a titularidade antes de confirmar, recusar a confirmação.",
    "FR-005": "ADR-215 · Após a confirmação pelo proprietário, manter bloqueado o acesso ao workspace da FEATURE 30 e encerrar suas automações conforme o ADR-211. Acompanhar separadamente cada etapa aplicável pelos contratos públicos dos domínios, incluindo dados financeiros, arquivos, índices e memórias. Consolidar os resultados sem copiar conteúdo privado.",
    "FR-006": "ADR-216 · Após a exclusão de um workspace da FEATURE 30, aplicar políticas por categoria de dado e finalidade, conforme a ARQ-04. Remover o que não tiver finalidade de retenção aprovada.",
    "FR-007": "ADR-217 · Na recuperação coordenada, restaurar a cópia em ambiente isolado. Manter um registro mínimo de exclusões que não retroceda com a restauração. Comparar automaticamente a cópia com o registro atualizado e reaplicar as exclusões e restrições posteriores ao ponto recuperado, conforme as políticas de retenção.",
    "FR-008": "ADR-218 · Preservar cada entrada mínima do registro de exclusões enquanto algum ponto de recuperação ou restauração em curso puder reintroduzir o conteúdo excluído do workspace da FEATURE 30."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Desativação e exclusão independentes de workspaces.",
      "esperado": "Com dois espaços na mesma conta, desativar um e verificar bloqueio de consultas, suspensão de rotinas já enfileiradas, preservação dos documentos e ausência de exclusão agendada. Conferir que o outro espaço segue operando. Cancelar a confirmação de exclusão e verificar que o espaço permanece inativo. Em cenário separado, confirmar a exclusão e verificar que a reativação fica indisponível."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Delegação para desativar e reativar workspaces compartilhados.",
      "esperado": "Conceder apenas desativação no espaço A. Confirmar que o membro pode pausá-lo, mas não reativá-lo, excluí-lo ou pausar o espaço B."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Retomada de automações após revisão.",
      "esperado": "Reativar o espaço com um delegado sem acesso às rotinas e verificar que ele não vê pendências privadas nem consegue liberar envios."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Exclusão de workspace compartilhado exclusiva do proprietário.",
      "esperado": "Em espaços ativos e inativos, verificar que um delegado e um administrador sem titularidade não conseguem solicitar nem confirmar a exclusão."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Verificação da exclusão por domínio e etapa.",
      "esperado": "Simular falha no índice de busca após remover os arquivos. Verificar o bloqueio contínuo do espaço e a repetição apenas da limpeza pendente, sem afetar outro workspace."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Verificar Retenção por categoria e finalidade após exclusão.",
      "esperado": "Simular uma regra restrita à auditoria e verificar a remoção independente do documento, do índice e das memórias."
    },
    "CT-007": {
      "rev": 1,
      "cobre": [
        "FR-007"
      ],
      "acao": "Verificar Verificação automática de exclusões ao restaurar backups.",
      "esperado": "Restaurar uma cópia anterior à exclusão de um workspace. Verificar que seus documentos, buscas, memórias e automações permanecem indisponíveis e que outro espaço íntegro pode voltar a operar após a validação."
    },
    "CT-008": {
      "rev": 1,
      "cobre": [
        "FR-008"
      ],
      "acao": "Verificar Retenção do registro de exclusões vinculada às cópias recuperáveis.",
      "esperado": "Preservar um snapshot antigo além da janela usual e verificar que sua entrada de exclusão permanece disponível."
    }
  },
  "arquiteturas": [
    "ARQ-10.38",
    "ARQ-10.39",
    "ARQ-10.40",
    "ARQ-10.41",
    "ARQ-10.42",
    "ARQ-10.43",
    "ARQ-10.44",
    "ARQ-10.45"
  ]
}
```

## Objetivo e limites

Verificar as decisões de ciclo de vida de espaços e cópias. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-212 · Revogar a permissão de reativar entre a abertura da tela e a confirmação. Verificar que o servidor mantém o espaço inativo.
- ADR-212 · Reativar com autorização válida e verificar a auditoria e a preservação das restrições sobre documentos privados.
- ADR-213 · Após três meses de pausa, confirmar apenas um lembrete semanal. Verificar que ele volta no próximo horário e que os relatórios mensais permanecem suspensos, sem disparos acumulados.
- ADR-213 · Revogar a permissão de uma rotina antes da confirmação em lote e verificar que ela continua suspensa. Remover o acesso de um destinatário após a confirmação e verificar que ele não recebe o envio.
- ADR-214 · Alterar a titularidade entre o pedido e a confirmação e verificar que o antigo proprietário não consegue concluir o pedido.
- ADR-214 · Verificar a apresentação do impacto e o registro de auditoria no fluxo autorizado, sem expor documentos privados nem afetar outros espaços.
- ADR-215 · Reentregar uma tarefa concluída e verificar que o efeito não se repete.
- ADR-215 · Combinar uma falha técnica com uma retenção prevista. Resolver a falha e verificar que a retenção continua indicada, sem sinalizar remoção integral.
- ADR-216 · Simular o fim de uma retenção e verificar a eliminação, o registro do resultado e o isolamento dos demais workspaces.
- ADR-216 · Enquanto uma cópia permanecer retida, verificar que o sistema informa a retenção e não declara remoção integral.
- ADR-217 · Simular registro incompleto e divergência no índice. Em cada cenário, verificar o bloqueio da liberação e a auditoria. Após corrigir a causa, repetir a verificação sem duplicar efeitos.
- ADR-218 · Expirar a última cópia durante uma restauração e verificar que a entrada permanece até o fim da dependência.
- ADR-218 · Simular inventário incompleto e verificar a sinalização para revisão. Após confirmar a ausência de dependências, remover a entrada sem alterar registros de auditoria ou de outros espaços.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0711** — Revisar backend/src/finance/modules/identity e seus consumidores públicos. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.
- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.

Fontes · [ADR-211](../../adr/ADR-211.md) · [ARQ-10-security](../../architecture/ARQ-10-security.md) · [ADR-212](../../adr/ADR-212.md) · [ADR-213](../../adr/ADR-213.md) · [ADR-214](../../adr/ADR-214.md) · [ADR-215](../../adr/ADR-215.md) · [ADR-216](../../adr/ADR-216.md) · [ADR-217](../../adr/ADR-217.md) · [ADR-218](../../adr/ADR-218.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
