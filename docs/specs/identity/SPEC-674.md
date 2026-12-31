# SPEC-674 — Visibilidade e delegação por recurso

```yaml
{
  "id": "SPEC-674",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-174.md",
    "docs/architecture/ARQ-10-security.md",
    "docs/adr/ADR-175.md",
    "docs/adr/ADR-176.md",
    "docs/adr/ADR-177.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "security",
    "database"
  ],
  "tarefas": {
    "TASK-0674": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-174",
    "ADR-175",
    "ADR-176",
    "ADR-177"
  ],
  "requisitos": {
    "FR-001": "ADR-174 · Na V1.0, permitir definir quem pode consultar cada conta financeira, projeto, documento e carteira de criptoativos em um workspace compartilhado.",
    "FR-002": "ADR-175 · Em um workspace compartilhado, toda nova conta, carteira de criptoativos, documento ou projeto com titular identificado começa privado quando não houver escolha explícita de público. A regra vale para cadastro e importação, inclusive em lote.",
    "FR-003": "ADR-176 · Na V1.0, o titular de uma conta, carteira de criptoativos, documento ou projeto com visibilidade restrita pode delegar explicitamente a gestão da lista de participantes daquele recurso. O delegado deve ter vínculo ativo com o workspace, acesso de consulta ao recurso e papel que permita gerir compartilhamentos.",
    "FR-004": "ADR-177 · Quando uma mudança de papel retirar a permissão de gerir compartilhamentos, encerrar as delegações afetadas no workspace. Registrar o motivo no histórico de auditoria e informar a cada titular quais delegações de seus recursos foram encerradas, respeitando a REV-04."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Visibilidade de recursos em workspaces compartilhados.",
      "esperado": "Na L03, simular dois membros com o mesmo papel e selecionar apenas um para consultar um extrato. Conferir que o outro não recebe o nome, trechos ou valores derivados do documento. Revogar a seleção e repetir a verificação para o primeiro, inclusive em tarefas já enfileiradas. Conferir separadamente que a seleção não restaura uma permissão retirada do papel."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Privacidade por padrão na criação e importação de recursos.",
      "esperado": "Na L03, importar dois extratos com o mesmo titular em uma conta compartilhada. Selecionar um membro para consultar apenas o primeiro e deixar o segundo sem escolha de público. Conferir a prévia, o resumo e o acesso efetivo, inclusive em buscas e respostas da IA. Verificar que a conta mantém as permissões anteriores."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Delegação do compartilhamento por recurso.",
      "esperado": "Na L03, delegar a gestão de um projeto e tentar alterar outro, modificar o próprio acesso, remover o titular e conceder nova delegação. Verificar a recusa em cada caso. Depois de uma inclusão autorizada, revogar a delegação e tentar salvar uma alteração iniciada antes da revogação. Conferir o bloqueio, a lista disponível para revisão e o histórico."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Encerramento de delegações por perda de permissão.",
      "esperado": "Na L03, usar dois projetos restritos com delegações para o mesmo membro. Retirar a permissão de gestão mantendo a consulta, conferir o histórico e os avisos aos respectivos titulares e restaurar o papel original. Verificar que nenhum projeto recupera a delegação automaticamente. Conceder nova delegação apenas no primeiro e conferir que a gestão do segundo continua bloqueada. Repetir com uma troca de papel que mantenha todas as permissões e verificar a continuidade da delegação."
    }
  },
  "arquiteturas": [
    "ARQ-10.01",
    "ARQ-10.02",
    "ARQ-10.03",
    "ARQ-10.04"
  ]
}
```

## Objetivo e limites

Verificar as decisões de visibilidade e delegação por recurso. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.



## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0674** — Revisar backend/src/finance/modules/identity e seus consumidores públicos. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.
- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.

Fontes · [ADR-174](../../adr/ADR-174.md) · [ARQ-10-security](../../architecture/ARQ-10-security.md) · [ADR-175](../../adr/ADR-175.md) · [ADR-176](../../adr/ADR-176.md) · [ADR-177](../../adr/ADR-177.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
