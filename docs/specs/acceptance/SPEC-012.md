# SPEC-012 — Revisão da entrega V0.2

```yaml
{
  "id": "SPEC-012",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "V0.2",
  "fontes": [
    "docs/roadmap/REVIEW.md",
    "docs/architecture/GAPS.md",
    "docs/features/FEATURE-01.md",
    "docs/features/FEATURE-02.md",
    "docs/features/FEATURE-03.md",
    "docs/features/FEATURE-04.md",
    "docs/features/FEATURE-05.md",
    "docs/features/FEATURE-06.md",
    "docs/features/FEATURE-29.md",
    "docs/features/FEATURE-32.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "operations"
  ],
  "tarefas": {
    "TASK-0012": "planejada"
  },
  "pendencias": [],
  "decisoes": [],
  "requisitos": {
    "FR-001": "V0.2 · Corrigir lançamentos sem perder histórico. Conferir cadastros, transferências próprias, subtotais sem cotação e trânsito de criptoativos contado uma vez. Isolar a coleta administrativa das ferramentas do usuário.",
    "FR-002": "FEATURE-01 · Consultar saldo livre no corte.",
    "FR-003": "FEATURE-02 · Consolidar apenas subcontas autorizadas.",
    "FR-004": "FEATURE-03 · Permitir registro manual sem categoria ou fornecedor.",
    "FR-005": "FEATURE-04 · Transferir entre contas próprias.",
    "FR-006": "FEATURE-05 · Manter a classificação separada do efeito financeiro.",
    "FR-007": "FEATURE-06 · Permitir fornecedor por texto ou vínculo.",
    "FR-008": "FEATURE-29 · Manter saldos nativos sem preço de referência.",
    "FR-009": "FEATURE-32 · Consolidar posição em trânsito uma vez.",
    "FR-010": "Não declarar aceite sem evidência."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Comparar os resultados reproduzíveis com o backlog da entrega.",
      "esperado": "Corrigir lançamentos sem perder histórico. Conferir cadastros, transferências próprias, subtotais sem cotação e trânsito de criptoativos contado uma vez. Isolar a coleta administrativa das ferramentas do usuário."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Comparar caixa disponível, reservas e compromissos cobertos.",
      "esperado": "A parte coberta não é deduzida duas vezes."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Somar 5.000 e 3.000 BRL e revogar acesso à segunda.",
      "esperado": "O total passa de 8.000 a 5.000. A principal não recebe lançamento direto."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Reclassificar despesa paga de 50 BRL.",
      "esperado": "Sai de A classificar sem uma segunda saída."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Mover 500 com tarifa de 5 BRL.",
      "esperado": "Origem −505, destino +500, despesa 5, sem receita interna."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Classificar lote com categoria incompatível.",
      "esperado": "Itens não aptos permanecem iguais e a seleção válida exige confirmação."
    },
    "CT-007": {
      "rev": 1,
      "cobre": [
        "FR-007"
      ],
      "acao": "Informar apenas nome livre.",
      "esperado": "Nenhum cadastro é criado implicitamente."
    },
    "CT-008": {
      "rev": 1,
      "cobre": [
        "FR-008"
      ],
      "acao": "Retirar uma cotação válida.",
      "esperado": "Consolidação parcial identificada sem zerar a posição."
    },
    "CT-009": {
      "rev": 1,
      "cobre": [
        "FR-009"
      ],
      "acao": "Registrar saída entre carteiras próprias antes da chegada.",
      "esperado": "Quantidade transferida aparece uma vez e a taxa fica discriminada."
    },
    "CT-010": {
      "rev": 1,
      "cobre": [
        "FR-010"
      ],
      "acao": "Omitir um resultado obrigatório e repetir a revisão.",
      "esperado": "O relatório mantém a pendência identificada. Não liberar publicação."
    }
  }
}
```

## Objetivo e limites

Revisar o incremento V0.2 após a entrega anterior. O aceite documental não comprova o resultado funcional.

## Fluxo e invariantes

Conferir individualmente as funcionalidades e verificações transversais relacionadas.

[SPEC-101](../analytics/SPEC-101.md) · [SPEC-102](../financial/SPEC-102.md) · [SPEC-103](../financial/SPEC-103.md) · [SPEC-104](../financial/SPEC-104.md) · [SPEC-105](../financial/SPEC-105.md) · [SPEC-106](../financial/SPEC-106.md) · [SPEC-129](../financial/SPEC-129.md) · [SPEC-132](../financial/SPEC-132.md) · [SPEC-063](SPEC-063.md) · [SPEC-067](SPEC-067.md) · [SPEC-072](SPEC-072.md)

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0012** — Consolidar os resultados por revisão de CT em relatório local. Separar bloqueios, observações de carga e decisões pendentes do proprietário.

- **operations** — Usar apenas ambiente local, sem publicar. Registrar saída, falhas e recuperação sem segredos ou conteúdo privado. Encerrar os processos criados pelo ensaio.

Fontes · [REVIEW](../../roadmap/REVIEW.md) · [GAPS](../../architecture/GAPS.md) · [FEATURE-01](../../features/FEATURE-01.md) · [FEATURE-02](../../features/FEATURE-02.md) · [FEATURE-03](../../features/FEATURE-03.md) · [FEATURE-04](../../features/FEATURE-04.md) · [FEATURE-05](../../features/FEATURE-05.md) · [FEATURE-06](../../features/FEATURE-06.md) · [FEATURE-29](../../features/FEATURE-29.md) · [FEATURE-32](../../features/FEATURE-32.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
