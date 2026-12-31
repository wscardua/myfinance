# SPEC-235 — PB-35 · Gravação de operações financeiras selecionadas no assistente

```yaml
{
  "id": "SPEC-235",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/contracts/35-propostas.md",
    "docs/adr/ADR-046.md",
    "docs/adr/ADR-275.md",
    "docs/contracts/01-gravacoes.md",
    "docs/contracts/06-operacoes.md",
    "docs/contracts/16-respostas.md",
    "docs/ux/17-esclarecimentos.md",
    "docs/contracts/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "contracts",
    "security"
  ],
  "tarefas": {
    "TASK-0235": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "PB-35"
  ],
  "requisitos": {
    "FR-001": "Gravar as operações selecionadas em uma única transação.",
    "FR-002": "Verificar o limite da decisão PB-35."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Gravação de operações financeiras selecionadas no assistente no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Se o usuário confirmar uma receita de R$ 500 e uma despesa de R$ 150, o efeito conjunto esperado é de R$ 350 na mesma conta. Se a gravação da despesa falhar antes da conclusão da transação, a receita também fica sem registro. O usuário ainda pode escolher uma seleção menor em nova prévia."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Invalidar uma operação selecionada.",
      "esperado": "Seleção inteira não produz efeitos parciais."
    }
  }
}
```

## Objetivo e limites

Verificar Gravação de operações financeiras selecionadas no assistente conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Se o usuário confirmar uma receita de R$ 500 e uma despesa de R$ 150, o efeito conjunto esperado é de R$ 350 na mesma conta. Se a gravação da despesa falhar antes da conclusão da transação, a receita também fica sem registro. O usuário ainda pode escolher uma seleção menor em nova prévia.

Chamadas unárias de Financial para o desktop autenticado. Usar os tipos comuns e ProposalRef da PB-16. O modelo não recebe acesso ao método de confirmação. O recorte cobre receitas, despesas e transferências imediatas da PB-06 do mesmo workspace. A configuração inicial mantém seu fluxo próprio.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0235** — Conferir contracts/proto, adaptador gRPC do domínio e clientes gerados com o mapa de cobertura. Testar o pedido válido, presença dos campos, erro e retomada na mesma versão.

- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [35-propostas](../../contracts/35-propostas.md) · [ADR-046](../../adr/ADR-046.md) · [ADR-275](../../adr/ADR-275.md) · [01-gravacoes](../../contracts/01-gravacoes.md) · [06-operacoes](../../contracts/06-operacoes.md) · [16-respostas](../../contracts/16-respostas.md) · [17-esclarecimentos](../../ux/17-esclarecimentos.md) · [REVIEW](../../contracts/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
