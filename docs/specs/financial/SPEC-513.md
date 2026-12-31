# SPEC-513 — Partidas, livro e reconstrução de saldos

```yaml
{
  "id": "SPEC-513",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-013.md",
    "docs/architecture/ARQ-05-financial.md",
    "docs/adr/ADR-014.md",
    "docs/adr/ADR-015.md",
    "docs/adr/ADR-016.md",
    "docs/adr/ADR-017.md",
    "docs/adr/ADR-018.md",
    "docs/adr/ADR-019.md",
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
    "TASK-0513": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-013",
    "ADR-014",
    "ADR-015",
    "ADR-016",
    "ADR-017",
    "ADR-018",
    "ADR-019"
  ],
  "requisitos": {
    "FR-001": "ADR-013 · Na ARQ-05.01, o proprietário aprovou partidas dobradas encapsuladas por operações de negócio. O usuário informa o que ocorreu. O domínio Financial traduz cada fato reconhecido em duas ou mais partidas e valida atomicamente a igualdade entre débitos e créditos em uma mesma base monetária.",
    "FR-002": "ADR-014 · Na ARQ-05.02, o proprietário aprovou um livro lógico único por workspace no domínio Financial. Contas, cartões e transferências usam as mesmas regras de partidas dobradas. Cada módulo mantém as regras próprias do produto.",
    "FR-003": "ADR-015 · O proprietário aprovou a estrutura conceitual de três níveis na ARQ-05.03. Ela aplica as partidas dobradas ao ledger unificado.",
    "FR-004": "ADR-016 · Na ARQ-05.04, o proprietário aprovou o ledger unificado como fonte oficial dos saldos registrados. Cada saldo deve ser explicável pelas partidas válidas para o workspace, conta, moeda e corte consultados. A abertura tem representação contábil própria e não constitui receita. Previsões e simulações não alteram o saldo registrado.",
    "FR-005": "ADR-017 · Desde a V1.0, o domínio Financial mantém o saldo atual por workspace, conta e moeda. As partidas e os efeitos sobre todos os saldos atuais afetados são persistidos na mesma transação PostgreSQL. O ledger permanece como fonte oficial. O saldo materializado é derivado e reconstruível.",
    "FR-006": "ADR-018 · Calcular o saldo histórico a partir das partidas válidas do ledger até a data de efeito consultada. Para séries diárias, calcular a abertura do período e acumular as variações em lote, mantendo o saldo nos dias sem movimento. O saldo atual continua materializado sincronamente.",
    "FR-007": "ADR-019 · Permitir a reconstrução do saldo de uma data de efeito tanto com os fatos conhecidos hoje quanto com aqueles conhecidos pelo sistema até um instante passado. O cálculo histórico sob demanda deve considerar, em cada consulta, a versão dos fatos válida para o corte de conhecimento solicitado."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Partidas dobradas internas.",
      "esperado": "Registrar despesa de 50 BRL. Conferir débitos e créditos iguais e redução de 50 no saldo com uma operação."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Ledger lógico unificado por workspace.",
      "esperado": "Criar a mesma referência em dois espaços e reconstruir um livro por vez. Nenhum saldo inclui partidas do outro espaço."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Operação, lançamento e partida.",
      "esperado": "FinancialOperation identifica a operação de negócio e agrupa zero ou mais lançamentos. Pode existir antes de qualquer reconhecimento financeiro."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Ledger como fonte oficial dos saldos.",
      "esperado": "Introduzir divergência no saldo derivado da base descartável. A reconstrução pelo livro recupera o valor correto."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Materialização síncrona dos saldos atuais.",
      "esperado": "Logo após commit consultar o saldo em outra conexão. O efeito já aparece sem aguardar worker."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Verificar Saldos históricos sob demanda.",
      "esperado": "Consultar corte anterior a um débito. O resultado exclui o débito posterior."
    },
    "CT-007": {
      "rev": 1,
      "cobre": [
        "FR-007"
      ],
      "acao": "Verificar Rastreabilidade temporal dos saldos.",
      "esperado": "Se o saldo de 10/12 era R$ 1.000 e em 12/12 foi registrada uma tarifa de R$ 20 com efeito em 09/12, a consulta de 10/12 com conhecimento até o fim de 10/12 deve retornar R$ 1.000. Com conhecimento após o registro, deve retornar R$ 980, mantidos os demais fatos."
    }
  },
  "arquiteturas": [
    "ARQ-05.01",
    "ARQ-05.02",
    "ARQ-05.03",
    "ARQ-05.04",
    "ARQ-05.05",
    "ARQ-05.06.1",
    "ARQ-05.06.2"
  ]
}
```

## Objetivo e limites

Verificar as decisões de partidas, livro e reconstrução de saldos. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-015 · A MD-04 exige validação pelo motor Financial e conferência diferida no PostgreSQL antes da confirmação. Cada lançamento monetário deve ter pelo menos duas partidas e equilibrar débitos e créditos por moeda. Uma falha reverte toda a transação, inclusive as atualizações dos saldos atuais.
- ADR-017 · A MD-05 separa contas financeiras (financial.accounts), contas contábeis (financial.ledger_accounts) e saldos atuais (financial.current_balances). Cada conta independente ou subconta tem uma conta contábil de saldo por moeda habilitada. Agrupadoras não recebem partidas nem têm saldo próprio.
- ADR-019 · A consulta respeita as permissões vigentes do solicitante conforme a REV-04. Reconstruir o saldo permite conferir dados de entrada de análises, sem garantir reprodução exata de respostas da IA. A escolha do mecanismo de versionamento e as políticas de correção, retenção e fechamento continuam abertas. O saldo atual permanece materializado sincronamente.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0513** — Revisar backend/src/finance/modules/financial e seus consumidores públicos. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **financial** — Financial usa decimal exato e moeda explícita. Compare o saldo com as partidas por moeda e data de efeito. Reenvio da intenção não duplica efeitos. Preserve liquidações e separe projeções.
- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [ADR-013](../../adr/ADR-013.md) · [ARQ-05-financial](../../architecture/ARQ-05-financial.md) · [ADR-014](../../adr/ADR-014.md) · [ADR-015](../../adr/ADR-015.md) · [ADR-016](../../adr/ADR-016.md) · [ADR-017](../../adr/ADR-017.md) · [ADR-018](../../adr/ADR-018.md) · [ADR-019](../../adr/ADR-019.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
