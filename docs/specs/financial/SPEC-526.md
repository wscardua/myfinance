# SPEC-526 — Recorrência, cartão, parcelas e baixas

```yaml
{
  "id": "SPEC-526",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-026.md",
    "docs/architecture/ARQ-05-financial.md",
    "docs/adr/ADR-027.md",
    "docs/adr/ADR-028.md",
    "docs/adr/ADR-029.md",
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
    "TASK-0526": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-026",
    "ADR-027",
    "ADR-028",
    "ADR-029"
  ],
  "requisitos": {
    "FR-001": "ADR-026 · Na FEATURE 07, separar regra versionada, ocorrência e exceção. Suportar frequências configuráveis e valores fixos ou estimados. Financial mantém a série e persiste as ocorrências próximas. Automation agenda a reposição da janela na fila existente. Planning projeta além da janela com as mesmas regras e exceções. A duração da janela permanece configurável.",
    "FR-002": "ADR-027 · Separar operação financeira, plano de parcelamento e parcelas individuais. Na confirmação de um plano com total e quantidade conhecidos, persistir o cronograma completo. Cada parcela mantém identidade própria. Preservar as condições originais e o histórico de alterações.",
    "FR-003": "ADR-028 · Na FEATURE 09, a conta de crédito reúne obrigações e faturas. Cartões físicos, virtuais ou adicionais identificam a origem das compras. Cancelar ou substituir um cartão preserva seu histórico, as faturas e as parcelas futuras. A conta bancária usada no pagamento permanece independente.",
    "FR-004": "ADR-029 · O motor Financial preserva a identidade de cada pagamento ou recebimento. Uma liquidação pode atender a vários compromissos e cada compromisso pode receber múltiplas baixas, parciais ou totais. A alocação determina a destinação do valor. A conciliação associa o movimento às evidências externas."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Recorrências com janela móvel e projeção complementar.",
      "esperado": "No exemplo da mensalidade, repetir a geração após o reajuste deve manter janeiro pago em R$ 100, fevereiro com a exceção de R$ 80 e março em R$ 120. Ao avançar a janela, março deve aparecer uma única vez no fluxo projetado."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Materialização completa dos parcelamentos conhecidos.",
      "esperado": "A PB-12 permite usar a seleção de parcelas e o desconto simulado como rascunho. Preservar o registro manual independente. Exigir nova conferência das condições do emissor e confirmação explícita antes de alterar o cronograma."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Contas de crédito, cartões, limites e faturas.",
      "esperado": "No exemplo dos dois cartões, pagar R$ 500 de uma fatura de R$ 700 deixa R$ 200 no ciclo e R$ 800 futuros. A obrigação restante é R$ 1.000. A liberação do limite depende da política ou confirmação do emissor."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Liquidações independentes e alocações N:M.",
      "esperado": "No exemplo de R$ 750, as alocações de R$ 500 e R$ 250 esgotam o pagamento. Restam R$ 150 da segunda obrigação. Repetir a confirmação deve preservar uma única saída de R$ 750."
    }
  },
  "arquiteturas": [
    "ARQ-05.13",
    "ARQ-05.14",
    "ARQ-05.15",
    "ARQ-05.16"
  ]
}
```

## Objetivo e limites

Verificar as decisões de recorrência, cartão, parcelas e baixas. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-027 · Preservar valores validados do fornecedor ou emissor. Se apenas o total e a quantidade forem conhecidos, distribuir o residual pelas primeiras parcelas em unidades mínimas da moeda e marcar os valores como previstos. A soma deve igualar o total contratado. No exemplo de três parcelas, R$ 333,34 + R$ 333,33 + R$ 333,33 = R$ 1.000,00.
- ADR-027 · Separar principal, juros, tarifas, impostos e descontos quando identificáveis. Divergências exigem revisão. Preservar valores históricos liquidados.
- ADR-027 · Distinguir competência e caixa dos vencimentos. Persistir parcelas não gera novas despesas. Evitar dupla contagem entre compra, parcelas, fatura e pagamento em orçamentos, projetos, metas e projeções.
- ADR-027 · Permitir antecipações totais e parciais. A questão funcional 8 aprovou em 30/12/2026 a simulação prévia dos dois cenários na FEATURE 16, separada do registro confirmado. Antecipar a cobrança não comprova pagamento. Registrar descontos e tratar estornos segundo o crédito ou cancelamento efetivamente informado.
- ADR-027 · Na importação de um plano em andamento, verificar vínculos existentes e preservar o histórico incompleto. Uma linha 07/12 comprova a cobrança observada. As seis anteriores continuam sem liquidação comprovada e os valores das cinco posteriores podem ser estimados. Reimportar a mesma evidência deve preservar a parcela existente conforme o ADR-025.
- ADR-027 · A UX-34 prevê a primeira fatura pelo calendário do cartão, priorizando a data de processamento disponível. Permitir ajustar o ciclo e mostrar o cronograma completo antes de confirmar. Sem calendário suficiente, pedir a primeira fatura. Preservar condições comprovadas pelo emissor e parcelas liquidadas.
- ADR-027 · A PB-30, aprovada em 30/12/2026, exige confirmação separada para projetar as parcelas futuras estimadas. A MD-10 detalha a representação física dos planos e das parcelas. Financiamentos da FEATURE 10 permanecem adiados.
- ADR-028 · A UX-09 destaca inclusões, remoções, alterações de itens e vencimento mesmo com total idêntico. Manter acesso à composição completa e distinguir total vigente, pagamentos e saldo restante. Se outra revisão surgir durante o registro, interromper a confirmação e pedir nova conferência.
- ADR-028 · As questões 05.16, 05.17 e 05.19 detalharão alocação, câmbio e encargos. Os nomes físicos e as políticas específicas por emissor permanecem em aberto.
- ADR-029 · A MD-09 reúne contas a pagar e a receber em financial.commitments. Cada pagamento ou recebimento permanece em financial.settlements. As alocações em financial.settlement_allocations exigem o mesmo workspace e a mesma direção nas duas referências.
- ADR-029 · Aplicar o ADR-032 às conversões e o ADR-038 aos encargos.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0526** — Revisar backend/src/finance/modules/financial e seus consumidores públicos. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **financial** — Financial usa decimal exato e moeda explícita. Compare o saldo com as partidas por moeda e data de efeito. Reenvio da intenção não duplica efeitos. Preserve liquidações e separe projeções.
- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [ADR-026](../../adr/ADR-026.md) · [ARQ-05-financial](../../architecture/ARQ-05-financial.md) · [ADR-027](../../adr/ADR-027.md) · [ADR-028](../../adr/ADR-028.md) · [ADR-029](../../adr/ADR-029.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
