# SPEC-881 — Revisão das propostas de configuração

```yaml
{
  "id": "SPEC-881",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-381.md",
    "docs/architecture/ARQ-11-clients.md",
    "docs/adr/ADR-382.md",
    "docs/adr/ADR-383.md",
    "docs/adr/ADR-384.md",
    "docs/adr/ADR-385.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "desktop"
  ],
  "tarefas": {
    "TASK-0881": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-381",
    "ADR-382",
    "ADR-383",
    "ADR-384",
    "ADR-385"
  ],
  "requisitos": {
    "FR-001": "ADR-381 · Na revisão final da configuração inicial, identificar a etapa de origem de cada item e organizar o resumo editável na ordem abaixo. Usar a mesma organização no assistente e no formulário manual, inclusive sem IA externa.",
    "FR-002": "ADR-382 · Na revisão final por situação da configuração inicial, oferecer “Editar” em cada proposta do grupo “A confirmar”. Abrir diretamente a etapa de origem com os dados preenchidos, após revalidar no servidor a sessão, o espaço pessoal, o recurso e a versão da proposta. Manter o formulário disponível também sem o assistente.",
    "FR-003": "ADR-383 · Ao voltar da edição na etapa de origem para a revisão final da configuração inicial, identificar o item editado e comparar apenas os campos que mudaram. Usar os rótulos “Proposta anterior” e “Proposta atual” no assistente e no formulário manual. Disponibilizar os rótulos aos leitores de tela. Cancelar uma edição não gera uma nova comparação.",
    "FR-004": "ADR-384 · Na revisão final da configuração inicial, comparar as duas versões consecutivas da mesma proposta após cada edição concluída com alterações. “Proposta anterior” corresponde à versão imediatamente anterior à correção e “Proposta atual” à versão resultante. Mostrar apenas os campos alterados, tanto no assistente quanto no formulário manual.",
    "FR-005": "ADR-385 · Após o servidor confirmar a conclusão da configuração inicial, exibir uma única vez um resumo breve dos resultados efetivamente aplicados no espaço pessoal. Usar o mesmo fluxo pelo assistente e pelo formulário manual. Revalidar o acesso ao workspace e aos recursos antes de mostrar os resultados, inclusive contagens. Respeitar a privacidade ativa."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Revisão final da configuração inicial por situação.",
      "esperado": "Revisar uma conta criada, um saldo proposto e uma meta pulada com rascunho. Conferir os três grupos e verificar que apenas o saldo integra a proposta financeira."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Edição de propostas na etapa de origem.",
      "esperado": "Corrigir uma proposta de saldo inicial, retornar ao item e conferir a nova prévia. Verificar que as outras escolhas válidas permanecem e que o saldo efetivo não mudou."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Comparação das propostas após uma correção.",
      "esperado": "Corrigir apenas o saldo inicial e conferir que a comparação omite os campos inalterados. Verificar que nenhuma movimentação foi criada e que a versão anterior não pode ser confirmada."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Comparação com a versão imediatamente anterior.",
      "esperado": "Reproduzir o exemplo e conferir os valores a cada retorno. Reabrir e sair sem alterações. Verificar que a comparação permanece igual."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Resumo de conclusão da configuração inicial.",
      "esperado": "Concluir com uma conta criada e uma meta pulada. Conferir que a conta consta no resultado e a meta aparece apenas como opcional."
    }
  },
  "arquiteturas": [
    "ARQ-11.146",
    "ARQ-11.147",
    "ARQ-11.148",
    "ARQ-11.149",
    "ARQ-11.150"
  ]
}
```

## Objetivo e limites

Verificar as decisões de revisão das propostas de configuração. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-381 · Editar o saldo, verificar a nova prévia e rejeitar a confirmação da versão anterior. Conferir que a conta não é recriada e que nenhum convite é enviado.
- ADR-381 · Reabrir o resumo sem IA externa após revogação de acesso a um recurso. Verificar que o formulário manual preserva os grupos sem expor o recurso revogado.
- ADR-382 · Cancelar a edição com a proposta ainda válida. Conferir que o valor proposto original continua disponível.
- ADR-382 · Revogar o acesso durante a edição. Verificar que o servidor recusa a alteração e que o resumo não revela o recurso.
- ADR-383 · Ativar a privacidade, revisar uma proposta e sair. Verificar a proteção dos dois valores na tela e no leitor de tela antes e depois da revisão.
- ADR-384 · Editar outra proposta e verificar que a comparação do saldo inicial permanece associada à conta correta.
- ADR-384 · Tentar confirmar a versão substituída. Verificar a recusa e a preservação do saldo efetivo.
- ADR-385 · Concluir sem etapas puladas e conferir que apenas a ação principal aparece. Reabrir o aplicativo e verificar que o resumo não reaparece.
- ADR-385 · Simular perda da resposta e revogação de acesso a um recurso. Conferir que a consulta posterior não duplica operações nem revela dados revogados.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0881** — Revisar apps/desktop, apps/admin e packages/ui. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **desktop** — Renderer sem credencial. Expor a ação tipada pelo preload, conferir origem e argumentos no main e descartar respostas de sessão anterior.

Fontes · [ADR-381](../../adr/ADR-381.md) · [ARQ-11-clients](../../architecture/ARQ-11-clients.md) · [ADR-382](../../adr/ADR-382.md) · [ADR-383](../../adr/ADR-383.md) · [ADR-384](../../adr/ADR-384.md) · [ADR-385](../../adr/ADR-385.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
