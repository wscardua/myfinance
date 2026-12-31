# SPEC-116 — FEATURE-16 · SIMULADOR DE DECISÕES

```yaml
{
  "id": "SPEC-116",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "V0.6",
  "fontes": [
    "docs/features/FEATURE-16.md",
    "docs/contracts/COVERAGE.md",
    "docs/features/REVIEW.md",
    "docs/features/FEATURE-09.md",
    "docs/features/FEATURE-13.md",
    "docs/features/FEATURE-27.md",
    "docs/data-model/11-simulacoes.md",
    "docs/contracts/12-antecipacao.md",
    "docs/contracts/13-projecoes.md",
    "docs/ux/11-simulacao.md",
    "docs/ux/42-simulacoes-salvas.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "security",
    "financial"
  ],
  "tarefas": {
    "TASK-0116": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "FEATURE-16"
  ],
  "requisitos": {
    "FR-001": "Comparar hipóteses sem efetivar.",
    "FR-002": "Respeitar os limites de leitura e execução da funcionalidade."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Salvar cenário parcelado.",
      "esperado": "Nenhuma partida ou baixa, mesmo ao reabrir."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Repetir o fluxo com a sessão encerrada antes da ação.",
      "esperado": "Sem nova leitura privada, alteração confirmada ou efeito derivado autorizado pela sessão anterior."
    }
  }
}
```

## Objetivo e limites

Delimitar simulador de decisões no catálogo. A entrega cobre o recorte do backlog vinculado.

## Fluxo e invariantes

Comparar hipóteses sem efetivar. Salvar cenário parcelado. Nenhuma partida ou baixa, mesmo ao reabrir.

**Especificações complementares** · [SPEC-311](../database/SPEC-311.md) · [SPEC-212](../contracts/SPEC-212.md) · [SPEC-213](../contracts/SPEC-213.md) · [SPEC-411](../experience/SPEC-411.md) · [SPEC-442](../experience/SPEC-442.md)

### Pontos do catálogo para revisão

Conferir na fonte o alcance de cada item antes de detalhar novas operações.

- Novos compromissos.
- Reduções ou aumentos de renda.
- Despesas extraordinárias.
- Alterações cambiais.
- Impacto nos objetivos.
- Explicações personalizadas.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0116** — Conferir backend/src/finance/modules/planning e as superfícies autorizadas. Usar a matriz de cobertura para selecionar as PB, MD e UX do caso. Isolar operações com especificação incompleta antes de programar.

- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.
- **financial** — Financial usa decimal exato e moeda explícita. Compare o saldo com as partidas por moeda e data de efeito. Reenvio da intenção não duplica efeitos. Preserve liquidações e separe projeções.

Fontes · [FEATURE-16](../../features/FEATURE-16.md) · [COVERAGE](../../contracts/COVERAGE.md) · [REVIEW](../../features/REVIEW.md) · [FEATURE-09](../../features/FEATURE-09.md) · [FEATURE-13](../../features/FEATURE-13.md) · [FEATURE-27](../../features/FEATURE-27.md) · [11-simulacoes](../../data-model/11-simulacoes.md) · [12-antecipacao](../../contracts/12-antecipacao.md) · [13-projecoes](../../contracts/13-projecoes.md) · [11-simulacao](../../ux/11-simulacao.md) · [42-simulacoes-salvas](../../ux/42-simulacoes-salvas.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
