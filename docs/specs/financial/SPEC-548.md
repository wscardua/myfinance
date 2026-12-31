# SPEC-548 — Calendário financeiro

```yaml
{
  "id": "SPEC-548",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-048.md",
    "docs/architecture/ARQ-05-financial.md",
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
    "TASK-0548": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-048"
  ],
  "requisitos": {
    "FR-001": "ADR-048 · Preservar a data civil explícita e validada do fato correspondente. Vencimento, competência e efeito financeiro permanecem distintos. O ADR-021 mantém um único dia de efeito para todas as partidas de cada lançamento. Guardar datas civis em DATE e instantes técnicos em TIMESTAMPTZ. Não inventar um horário para uma data sem hora."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Datas civis e fusos financeiros por contexto.",
      "esperado": "Para 01/02 às 01h30 UTC, com workspace em UTC e conta em UTC−03, derivar 31/01 às 22h30 na conta quando não houver data civil nem fuso financeiro da origem. Uma data de efeito válida de 01/02 prevalece sobre essa derivação."
    }
  },
  "arquiteturas": [
    "ARQ-05.29"
  ]
}
```

## Objetivo e limites

Verificar as decisões de calendário financeiro. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-048 · Mudar o fuso do aparelho e depois o do workspace. Um vencimento em 10/02 continua em 10/02, a ocorrência não se duplica e janeiro fechado permanece inalterado.
- ADR-048 · Na transição de horário de verão, conferir que uma hora local repetida sem indicação de qual ocorrência usar e uma hora inexistente seguem para revisão. Com instante inequívoco, aplicar o fuso regional correspondente.
- ADR-048 · A diretriz está aprovada. A L07 continua aberta até a verificação desses comportamentos no produto.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0548** — Revisar backend/src/finance/modules/financial e seus consumidores públicos. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **financial** — Financial usa decimal exato e moeda explícita. Compare o saldo com as partidas por moeda e data de efeito. Reenvio da intenção não duplica efeitos. Preserve liquidações e separe projeções.
- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [ADR-048](../../adr/ADR-048.md) · [ARQ-05-financial](../../architecture/ARQ-05-financial.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
