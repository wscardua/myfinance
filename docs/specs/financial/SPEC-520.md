# SPEC-520 — Datas, estados, correção e conciliação

```yaml
{
  "id": "SPEC-520",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-020.md",
    "docs/architecture/ARQ-05-financial.md",
    "docs/adr/ADR-021.md",
    "docs/adr/ADR-022.md",
    "docs/adr/ADR-023.md",
    "docs/adr/ADR-024.md",
    "docs/adr/ADR-025.md",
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
    "TASK-0520": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-020",
    "ADR-021",
    "ADR-022",
    "ADR-023",
    "ADR-024",
    "ADR-025"
  ],
  "requisitos": {
    "FR-001": "ADR-020 · O motor Financial reconhece receitas e despesas por competência e acompanha os efeitos das liquidações no fluxo de caixa realizado. As duas perspectivas usam o ledger do workspace. Cada baixa, total ou parcial, permanece vinculada ao fato de origem segundo a estrutura de três níveis.",
    "FR-002": "ADR-021 · O motor financeiro determina e persiste a data de efeito de cada JournalEntry a partir do fato representado. Todas as partidas desse lançamento compartilham o mesmo dia civil. Uma operação pode ter vários vencimentos e liquidações em dias distintos. O vencimento isolado não movimenta caixa.",
    "FR-003": "ADR-022 · O domínio Financial compõe cinco dimensões na granularidade do fato correspondente. A interface pode exibir um resumo e detalhar os movimentos individuais.",
    "FR-004": "ADR-023 · Aceitar fatos informados tardiamente em períodos autorizados. Validar permissões, origem e duplicidade. Preservar a data de efeito, o instante de conhecimento e os valores e taxas das liquidações históricas.",
    "FR-005": "ADR-024 · Preservar os lançamentos contabilizados. Para corrigir um efeito financeiro, o motor registra a reversão vinculada ao original e, quando aplicável, um lançamento substituto. Uma duplicata confirmada pode exigir apenas reversão. O usuário pode editar operações sem partidas e corrigir dados puramente descritivos com histórico. A interface agrupa a cadeia de correções e mantém o detalhe disponível para auditoria.",
    "FR-006": "ADR-025 · Preservar as linhas externas originais e separar importação, deduplicação e conciliação. Cada vínculo aloca um valor entre uma evidência e um movimento interno. Suportar 1:1, 1:N, N:1 e N:M desde a V1.0, inclusive alocações parciais."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Competência e caixa no mesmo ledger.",
      "esperado": "Reconhecer a despesa em dezembro e pagar em janeiro. Competência em dezembro e saída de caixa em janeiro, sem nova despesa."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Data de efeito explícita por lançamento.",
      "esperado": "Alterar apenas o vencimento de compromisso sem baixa. O caixa fica inalterado e as partidas de cada lançamento mantêm a data comum."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Estados financeiros por responsabilidade.",
      "esperado": "Liquidar parcialmente um compromisso sem conciliação. O residual continua em aberto e a conciliação não é marcada automaticamente."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Operações retroativas e atualização seletiva.",
      "esperado": "Delimitar contas, moedas, categorias, períodos e dependências afetados. Consolidar impactos em importações sem perder a origem de cada movimentação."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Correções, estornos e reversões vinculadas.",
      "esperado": "A PB-06 distingue correção, reversão e devolução real em métodos próprios, com controle de versão e confirmação atômica dos efeitos."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Verificar Conciliação por alocação de valores.",
      "esperado": "No exemplo de R$ 900, alocar R$ 300 e R$ 600 zera o residual externo. Desfazer o primeiro vínculo libera R$ 300 dos dois lados. O saldo bancário permanece inalterado e a segunda alocação continua válida."
    }
  },
  "arquiteturas": [
    "ARQ-05.07",
    "ARQ-05.08",
    "ARQ-05.09",
    "ARQ-05.10",
    "ARQ-05.11",
    "ARQ-05.12"
  ]
}
```

## Objetivo e limites

Verificar as decisões de datas, estados, correção e conciliação. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-023 · A MD-17 prevê resumos diários reconstruíveis de receitas e despesas por recurso, moeda, categoria e regime. Revalidar o acesso antes de exibir cada resultado. Se o resumo incluir dados sem autorização, consultar apenas os fatos autorizados na origem.
- ADR-023 · Sinalizar a defasagem dos derivados desde o commit até a atualização. Consultar a fonte financeira atual quando a decisão exigir dados vigentes.
- ADR-023 · Aplicar a REV-08 ao reprocessamento. Reentregar um evento não pode duplicar o efeito financeiro. Uma tarefa antiga que termine por último não pode substituir um resultado mais recente.
- ADR-023 · Preservar análises anteriores, versões e cortes temporais. Reavaliar recomendações conforme dependência, relevância e custo, inclusive quando uma pequena variação cruzar um limite.
- ADR-023 · Validar o exemplo da tarifa retroativa com o worker indisponível. O saldo atual deve refletir a tarifa e os indicadores impactados devem sinalizar a pendência até o processamento.
- ADR-023 · O ADR-042 define o bloqueio opcional por conta e a reabertura autorizada. O formato dos eventos e os mecanismos de reentrega serão detalhados na ARQ-09.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0520** — Revisar backend/src/finance/modules/financial e seus consumidores públicos. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **financial** — Financial usa decimal exato e moeda explícita. Compare o saldo com as partidas por moeda e data de efeito. Reenvio da intenção não duplica efeitos. Preserve liquidações e separe projeções.
- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [ADR-020](../../adr/ADR-020.md) · [ARQ-05-financial](../../architecture/ARQ-05-financial.md) · [ADR-021](../../adr/ADR-021.md) · [ADR-022](../../adr/ADR-022.md) · [ADR-023](../../adr/ADR-023.md) · [ADR-024](../../adr/ADR-024.md) · [ADR-025](../../adr/ADR-025.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
