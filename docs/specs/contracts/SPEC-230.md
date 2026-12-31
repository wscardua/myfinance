# SPEC-230 — PB-30 · Projeção de parcelamentos importados em andamento

```yaml
{
  "id": "SPEC-230",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/contracts/30-parcelamentos.md",
    "docs/adr/ADR-027.md",
    "docs/adr/ADR-037.md",
    "docs/data-model/10-faturas.md",
    "docs/contracts/01-gravacoes.md",
    "docs/contracts/13-projecoes.md",
    "docs/ux/09-fatura.md",
    "docs/ux/34-primeira-fatura.md",
    "docs/contracts/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "contracts",
    "security"
  ],
  "tarefas": {
    "TASK-0230": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "PB-30"
  ],
  "requisitos": {
    "FR-001": "Mostrar uma prévia das parcelas restantes com base no valor observado. Incluir a estimativa somente após confirmação do usuário.",
    "FR-002": "Verificar o limite da decisão PB-30."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Projeção de parcelamentos importados em andamento no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Ao importar a parcela 07/12 de R$ 100 sem o total da compra, oferecer cinco previsões de R$ 100 para os próximos ciclos. Permitir revisar ou recusar a projeção sem impedir a importação da cobrança. Exibir os R$ 500 como estimativa futura, separada de valores realizados e do total contratado ainda desconhecido."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Importar parcela intermediária.",
      "esperado": "Estimativa não confirma automaticamente as demais."
    }
  }
}
```

## Objetivo e limites

Verificar Projeção de parcelamentos importados em andamento conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Ao importar a parcela 07/12 de R$ 100 sem o total da compra, oferecer cinco previsões de R$ 100 para os próximos ciclos. Permitir revisar ou recusar a projeção sem impedir a importação da cobrança. Exibir os R$ 500 como estimativa futura, separada de valores realizados e do total contratado ainda desconhecido.

Chamadas unárias de Financial para o desktop autenticado. Aplicar os tipos comuns. Campos obrigatórios salvo indicação contrária.

**Amostra de mensagens da referência**

- PreviewInstallmentPurchase · 1 · workspace_id e 2 · card_id strings UUID, 3 · purchase_date CivilDate, 4 · total Money positivo, 5 · count int32 maior que um, 6 · processed_on CivilDate opcional, 7 · first_cycle CivilDate opcional, 8 · issuer_schedule lista opcional de PurchaseInstallment · Validar acesso ao cartão e à conta de crédito. Representar o ciclo pela data de referência do calendário da conta. Não confundir fechamento e vencimento.
- PurchaseInstallment · 1 · position int32 positiva, 2 · cycle_date CivilDate, 3 · amount Money, 4 · due_on CivilDate opcional · Preservar o cronograma comprovado. Validar posições únicas de 1 até a quantidade, moeda e soma. Divergências exigem revisão.
- PreviewInstallmentCycleChange · 1 · workspace_id e 2 · plan_id strings UUID, 3 · expected_version int64 positiva, 4 · first_cycle CivilDate · Recarregar compra e condições originais. Permitir ajustar somente previsões. Encaminhar divergência de cobrança efetiva à UX-09.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0230** — Conferir contracts/proto, adaptador gRPC do domínio e clientes gerados com o mapa de cobertura. Testar o pedido válido, presença dos campos, erro e retomada na mesma versão.

- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [30-parcelamentos](../../contracts/30-parcelamentos.md) · [ADR-027](../../adr/ADR-027.md) · [ADR-037](../../adr/ADR-037.md) · [10-faturas](../../data-model/10-faturas.md) · [01-gravacoes](../../contracts/01-gravacoes.md) · [13-projecoes](../../contracts/13-projecoes.md) · [09-fatura](../../ux/09-fatura.md) · [34-primeira-fatura](../../ux/34-primeira-fatura.md) · [REVIEW](../../contracts/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
