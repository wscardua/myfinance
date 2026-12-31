# SPEC-434 — UX-34 · Primeira fatura de uma compra parcelada

```yaml
{
  "id": "SPEC-434",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/34-primeira-fatura.md",
    "docs/adr/ADR-027.md",
    "docs/adr/ADR-028.md",
    "docs/features/FEATURE-09.md",
    "docs/contracts/13-projecoes.md",
    "docs/contracts/30-parcelamentos.md",
    "docs/ux/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "security"
  ],
  "tarefas": {
    "TASK-0434": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-34"
  ],
  "requisitos": {
    "FR-001": "Sugerir o ciclo a partir das datas disponíveis e do calendário do cartão. Mostrar a previsão e permitir trocar o ciclo antes de confirmar.",
    "FR-002": "Verificar o limite da decisão UX-34."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Primeira fatura de uma compra parcelada no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Mostrar a primeira e a última fatura previstas, os valores por ciclo e o efeito no fluxo de caixa antes de confirmar a compra. Permitir corrigir a previsão depois. Se não houver calendário suficiente, solicitar o primeiro ciclo. Preservar os dados comprovados pelo emissor."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Rever a primeira fatura sugerida.",
      "esperado": "Permitir ajuste antes da confirmação."
    }
  }
}
```

## Objetivo e limites

Verificar Primeira fatura de uma compra parcelada conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Mostrar a primeira e a última fatura previstas, os valores por ciclo e o efeito no fluxo de caixa antes de confirmar a compra. Permitir corrigir a previsão depois. Se não houver calendário suficiente, solicitar o primeiro ciclo. Preservar os dados comprovados pelo emissor.

Financial diferencia data da compra, processamento, fechamento e vencimento conforme o ADR-028. Usar a data de processamento quando disponível. Se houver incerteza no dia do fechamento, identificar a previsão e mostrar o ciclo alternativo. Não presumir que o fechamento comprova pagamento.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0434** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [34-primeira-fatura](../../ux/34-primeira-fatura.md) · [ADR-027](../../adr/ADR-027.md) · [ADR-028](../../adr/ADR-028.md) · [FEATURE-09](../../features/FEATURE-09.md) · [13-projecoes](../../contracts/13-projecoes.md) · [30-parcelamentos](../../contracts/30-parcelamentos.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
