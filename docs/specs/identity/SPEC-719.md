# SPEC-719 — Exclusão de conta e transferência

```yaml
{
  "id": "SPEC-719",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-219.md",
    "docs/architecture/ARQ-10-security.md",
    "docs/adr/ADR-220.md",
    "docs/adr/ADR-221.md",
    "docs/adr/ADR-222.md",
    "docs/adr/ADR-223.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "security",
    "database"
  ],
  "tarefas": {
    "TASK-0719": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-219",
    "ADR-220",
    "ADR-221",
    "ADR-222",
    "ADR-223"
  ],
  "requisitos": {
    "FR-001": "ADR-219 · Na FEATURE 30, reunir no pedido de exclusão da conta todos os workspaces compartilhados do proprietário, inclusive os inativos. Mostrar o andamento por espaço e permitir ao usuário cancelar o pedido de exclusão da conta enquanto estiver pendente.",
    "FR-002": "ADR-220 · No fluxo guiado da FEATURE 30, mostrar ao proprietário quais propostas de transferência perderão a validade antes de cancelar a exclusão da conta. Ao efetivar o cancelamento, invalidar automaticamente apenas as propostas ainda pendentes criadas naquele pedido. Preservar convites independentes, transferências concluídas e exclusões definitivas confirmadas.",
    "FR-003": "ADR-221 · Após resolver as titularidades do fluxo guiado da FEATURE 30, avisar o solicitante e aguardar sua confirmação explícita. O aceite da última transferência por outro membro não conclui a exclusão da conta.",
    "FR-004": "ADR-222 · Na FEATURE 30, iniciar a contagem quando a confirmação final estiver disponível ao solicitante. O tempo gasto resolvendo as titularidades no fluxo guiado fica fora dessa contagem. Informar a data e a hora de vencimento no aviso e na tela de confirmação.",
    "FR-005": "ADR-223 · Na FEATURE 30, contar 168 horas corridas a partir do instante em que a confirmação final fica disponível. A entrega ou leitura do aviso não altera o vencimento. O servidor aceita a confirmação somente antes desse limite e após revalidar o pedido e as titularidades."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Exclusão guiada da conta do proprietário de workspaces compartilhados.",
      "esperado": "Iniciar a transferência de um espaço familiar e confirmar a exclusão de outro. Verificar que a conta permanece pendente até resolver a transferência e que o aceite não libera documentos privados."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Cancelamento de transferências pendentes vinculadas à exclusão da conta.",
      "esperado": "Simular as duas ordens de efetivação com duas propostas do mesmo pedido e uma independente. Verificar que a segunda proposta pendente do pedido é invalidada em ambos os casos, que a independente permanece válida e que o cancelamento repetido não afeta um novo convite."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Confirmação final da exclusão da conta.",
      "esperado": "Simular o último aceite após vários dias. Verificar que o solicitante recebe o aviso e que a conta permanece disponível para confirmar ou cancelar."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Vencimento do pedido de exclusão da conta na confirmação final.",
      "esperado": "Simular demora no aceite de uma transferência e na entrega do aviso. Verificar que o prazo começa na disponibilização da confirmação e que a tela e o aviso exibem o mesmo vencimento."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Sete dias para confirmar a exclusão da conta.",
      "esperado": "Disponibilizar a confirmação na sexta-feira às 15h em um fuso sem mudança de horário. Verificar que a tela e o aviso indicam a sexta seguinte às 15h, mesmo com entrega tardia do aviso."
    }
  },
  "arquiteturas": [
    "ARQ-10.46",
    "ARQ-10.47",
    "ARQ-10.48",
    "ARQ-10.49",
    "ARQ-10.50"
  ]
}
```

## Objetivo e limites

Verificar as decisões de exclusão de conta e transferência. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-219 · Simular uma recusa e verificar que nenhum sucessor é escolhido automaticamente. Cancelar o pedido da conta e conferir que o espaço excluído não é reativado.
- ADR-219 · Incluir um espaço compartilhado inativo sob titularidade do solicitante após a listagem inicial. Verificar que a validação final detecta a nova pendência.
- ADR-221 · Adicionar uma titularidade em espaço inativo entre o resumo e a confirmação. Verificar o retorno ao fluxo guiado e a exigência de nova confirmação.
- ADR-221 · Verificar que o resumo informa retenções sem revelar conteúdo privado de espaços transferidos. Cancelar o pedido e verificar que as transferências concluídas permanecem válidas.
- ADR-222 · Abrir a tela antes do limite e confirmar no instante do vencimento. Verificar a recusa, a manutenção da conta e a preservação das ações concluídas.
- ADR-222 · Criar outro pedido e tentar confirmar pelo aviso anterior. Verificar que o novo pedido permanece inalterado.
- ADR-223 · Em pedidos distintos sem outras pendências, verificar a aceitação um segundo antes do limite e a recusa no instante exato e depois dele, inclusive em tela aberta anteriormente.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0719** — Revisar backend/src/finance/modules/identity e seus consumidores públicos. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.
- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.

Fontes · [ADR-219](../../adr/ADR-219.md) · [ARQ-10-security](../../architecture/ARQ-10-security.md) · [ADR-220](../../adr/ADR-220.md) · [ADR-221](../../adr/ADR-221.md) · [ADR-222](../../adr/ADR-222.md) · [ADR-223](../../adr/ADR-223.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
