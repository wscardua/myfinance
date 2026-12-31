# SPEC-545 — Vínculos de planejamento e propostas

```yaml
{
  "id": "SPEC-545",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-045.md",
    "docs/architecture/ARQ-05-financial.md",
    "docs/adr/ADR-046.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "financial",
    "database",
    "security"
  ],
  "tarefas": {
    "TASK-0545": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-045",
    "ADR-046"
  ],
  "requisitos": {
    "FR-001": "ADR-045 · Conforme as REV-03 e REV-04, Financial fornece fatos, compromissos, saldos, reservas e baixas por contratos públicos. Planning usa esses dados autorizados para relacionar itens planejados e fatos por valor. Um item pode receber vários fatos e um fato pode atender a vários itens, inclusive parcialmente.",
    "FR-002": "ADR-046 · O assistente financeiro interpreta pedidos, solicita esclarecimentos e explica resultados de serviços autorizados. O LLM não calcula valores financeiros, nem acessa diretamente o banco ou executa alterações. A confirmação é uma ação explícita do usuário vinculada à versão apresentada."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Vínculos por valor entre planos e fatos financeiros.",
      "esperado": "Na hospedagem de R$ 1.000, o pagamento de R$ 400 deixa R$ 600 pendentes. A despesa aparece na categoria e no projeto, com R$ 1.000 no consolidado."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Propostas de IA com prévia versionada e confirmação.",
      "esperado": "Com R$ 10.000 disponíveis, R$ 3.000 reservados e R$ 1.000 de compromissos sem cobertura, uma nova reserva de R$ 2.000 reduz o saldo livre de R$ 6.000 para R$ 4.000 após confirmação. O saldo bancário permanece em R$ 10.000. Cancelar na prévia preserva os R$ 6.000 livres."
    }
  },
  "arquiteturas": [
    "ARQ-05.26",
    "ARQ-05.27"
  ]
}
```

## Objetivo e limites

Verificar as decisões de vínculos de planejamento e propostas. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-045 · Na UX-11, comparar sem compra, à vista e parcelado na mesma base. Mostrar o custo integral, as parcelas fora do período e os saldos mensais. Apurar déficits pela série diária. Manter as hipóteses independentes e salvar somente a pedido.
- ADR-045 · Em outro exemplo, uma viagem tem orçamento de R$ 11.000 e despesas reconhecidas de R$ 8.500. A margem de R$ 2.500 inclui itens ainda em andamento. Se passagens e hospedagem estão concluídas, a economia de R$ 500 nas passagens e o excesso de R$ 200 na hospedagem resultam em economia líquida de R$ 300 nesses dois itens. Isso não altera os limites automaticamente.
- ADR-046 · No replanejamento da viagem, uma mudança nos limites durante a revisão exige nova prévia. Repetir a confirmação já executada não redistribui o orçamento novamente.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0545** — Revisar backend/src/finance/modules/financial e seus consumidores públicos. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **financial** — Financial usa decimal exato e moeda explícita. Compare o saldo com as partidas por moeda e data de efeito. Reenvio da intenção não duplica efeitos. Preserve liquidações e separe projeções.
- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [ADR-045](../../adr/ADR-045.md) · [ARQ-05-financial](../../architecture/ARQ-05-financial.md) · [ADR-046](../../adr/ADR-046.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
