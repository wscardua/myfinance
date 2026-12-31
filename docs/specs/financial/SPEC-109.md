# SPEC-109 — FEATURE-09 · CARTÕES DE CRÉDITO

```yaml
{
  "id": "SPEC-109",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "V0.3",
  "fontes": [
    "docs/features/FEATURE-09.md",
    "docs/contracts/COVERAGE.md",
    "docs/features/REVIEW.md",
    "docs/features/FEATURE-16.md",
    "docs/data-model/10-faturas.md",
    "docs/contracts/09-liquidacoes.md",
    "docs/contracts/12-antecipacao.md",
    "docs/contracts/25-arquivamento.md",
    "docs/contracts/30-parcelamentos.md",
    "docs/ux/09-fatura.md",
    "docs/ux/34-primeira-fatura.md",
    "docs/features/PENDING.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "financial",
    "database",
    "security"
  ],
  "tarefas": {
    "TASK-0109": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "FEATURE-09",
    "Q08"
  ],
  "requisitos": {
    "FR-001": "Conciliar fatura sem repetir consumo.",
    "FR-002": "Q08 · Permitir selecionar parcelas e informar o desconto oferecido pelo emissor para cada cenário. Comparar o cronograma vigente com a antecipação total ou parcial. Mostrar o total original das parcelas selecionadas, o desconto, o valor após desconto, a economia nominal em valor e percentual e os impactos na fatura atual, nas futuras e no fluxo de caixa. Manter a simulação separada do registro efetivo. Somente registrar a antecipação após confirmação do usuário com base nas condições do emissor. Antecipar a cobrança não comprova pagamento, conforme ADR-027 e ADR-028.",
    "FR-003": "Respeitar os limites de leitura e execução da funcionalidade."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Pagar fatura com compra já registrada.",
      "esperado": "A baixa não gera outra despesa de compra."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Conferir o caso da questão 8 do refinamento funcional.",
      "esperado": "Oito parcelas futuras de R$ 500 totalizam R$ 4.000. Com desconto informado de R$ 180 e sem outros encargos, a antecipação total para a fatura atual acrescentaria R$ 3.820 a essa fatura. A economia nominal seria de 4,5%. As oito cobranças futuras sairiam apenas do cenário simulado."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Repetir o fluxo com a sessão encerrada antes da ação.",
      "esperado": "Sem nova leitura privada, alteração confirmada ou efeito derivado autorizado pela sessão anterior."
    }
  }
}
```

## Objetivo e limites

Delimitar cartões de crédito no catálogo. A entrega cobre o recorte do backlog vinculado.

## Fluxo e invariantes

Conciliar fatura sem repetir consumo. Pagar fatura com compra já registrada. A baixa não gera outra despesa de compra.

**Especificações complementares** · [SPEC-310](../database/SPEC-310.md) · [SPEC-209](../contracts/SPEC-209.md) · [SPEC-212](../contracts/SPEC-212.md) · [SPEC-225](../contracts/SPEC-225.md) · [SPEC-230](../contracts/SPEC-230.md) · [SPEC-409](../experience/SPEC-409.md) · [SPEC-434](../experience/SPEC-434.md)

### Pontos do catálogo para revisão

Conferir na fonte o alcance de cada item antes de detalhar novas operações.

- Cartões físicos e virtuais.
- Limites individuais e compartilhados.
- Fechamento e vencimento.
- Compras à vista e parceladas.
- Compras internacionais.
- Gestão de faturas.
- Pagamento integral ou parcial.
- Antecipação de parcelas.
- Estornos e créditos.
- Importação e conciliação.
- Acompanhamento do limite comprometido.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0109** — Conferir backend/src/finance/modules/financial e as superfícies autorizadas. Usar a matriz de cobertura para selecionar as PB, MD e UX do caso. Isolar operações com especificação incompleta antes de programar.

- **financial** — Financial usa decimal exato e moeda explícita. Compare o saldo com as partidas por moeda e data de efeito. Reenvio da intenção não duplica efeitos. Preserve liquidações e separe projeções.
- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [FEATURE-09](../../features/FEATURE-09.md) · [COVERAGE](../../contracts/COVERAGE.md) · [REVIEW](../../features/REVIEW.md) · [FEATURE-16](../../features/FEATURE-16.md) · [10-faturas](../../data-model/10-faturas.md) · [09-liquidacoes](../../contracts/09-liquidacoes.md) · [12-antecipacao](../../contracts/12-antecipacao.md) · [25-arquivamento](../../contracts/25-arquivamento.md) · [30-parcelamentos](../../contracts/30-parcelamentos.md) · [09-fatura](../../ux/09-fatura.md) · [34-primeira-fatura](../../ux/34-primeira-fatura.md) · [PENDING](../../features/PENDING.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
