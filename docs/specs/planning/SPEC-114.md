# SPEC-114 — FEATURE-14 · METAS FINANCEIRAS

```yaml
{
  "id": "SPEC-114",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "V0.6",
  "fontes": [
    "docs/features/FEATURE-14.md",
    "docs/contracts/COVERAGE.md",
    "docs/features/REVIEW.md",
    "docs/adr/ADR-045.md",
    "docs/features/FEATURE-15.md",
    "docs/data-model/12-planejamento.md",
    "docs/contracts/23-cadastros.md",
    "docs/contracts/33-reservas.md",
    "docs/ux/13-meta-projeto.md",
    "docs/ux/32-alertas-planejamento.md",
    "docs/ux/43-encerramento-projetos.md",
    "docs/features/PENDING.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "security",
    "financial"
  ],
  "tarefas": {
    "TASK-0114": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "FEATURE-14",
    "Q10"
  ],
  "requisitos": {
    "FR-001": "Manter reserva de meta distinta de despesa.",
    "FR-002": "Q10 · Manter metas e projetos independentes quando não houver vínculo. Mostrar a comparação somente a quem tiver acesso aos dados necessários. O vínculo não concede acesso à meta, não movimenta recursos e não permite usar a mesma parcela de uma reserva duas vezes.",
    "FR-003": "Respeitar os limites de leitura e execução da funcionalidade."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Vincular uma meta a projeto já orçado.",
      "esperado": "Valor reservado e valor executado aparecem separados."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Conferir o caso da questão 10 do refinamento funcional.",
      "esperado": "Viagem orçada em R$ 30.000, meta de R$ 20.000 e reserva integralmente coberta de R$ 18.000 destinada à viagem. A meta está em 90%, a cobertura do projeto em 60% e faltam R$ 12.000."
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

Delimitar metas financeiras no catálogo. A entrega cobre o recorte do backlog vinculado.

## Fluxo e invariantes

Manter reserva de meta distinta de despesa. Vincular uma meta a projeto já orçado. Valor reservado e valor executado aparecem separados.

**Especificações complementares** · [SPEC-312](../database/SPEC-312.md) · [SPEC-223](../contracts/SPEC-223.md) · [SPEC-233](../contracts/SPEC-233.md) · [SPEC-413](../experience/SPEC-413.md) · [SPEC-432](../experience/SPEC-432.md) · [SPEC-443](../experience/SPEC-443.md)

### Pontos do catálogo para revisão

Conferir na fonte o alcance de cada item antes de detalhar novas operações.

- Curto, médio e longo prazo.
- Valor-alvo e prazo.
- Priorização de objetivos.
- Plano de contribuições.
- Associação a contas.
- Identificação de desvios.
- Replanejamento assistido.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0114** — Conferir backend/src/finance/modules/planning e as superfícies autorizadas. Usar a matriz de cobertura para selecionar as PB, MD e UX do caso. Isolar operações com especificação incompleta antes de programar.

- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.
- **financial** — Financial usa decimal exato e moeda explícita. Compare o saldo com as partidas por moeda e data de efeito. Reenvio da intenção não duplica efeitos. Preserve liquidações e separe projeções.

Fontes · [FEATURE-14](../../features/FEATURE-14.md) · [COVERAGE](../../contracts/COVERAGE.md) · [REVIEW](../../features/REVIEW.md) · [ADR-045](../../adr/ADR-045.md) · [FEATURE-15](../../features/FEATURE-15.md) · [12-planejamento](../../data-model/12-planejamento.md) · [23-cadastros](../../contracts/23-cadastros.md) · [33-reservas](../../contracts/33-reservas.md) · [13-meta-projeto](../../ux/13-meta-projeto.md) · [32-alertas-planejamento](../../ux/32-alertas-planejamento.md) · [43-encerramento-projetos](../../ux/43-encerramento-projetos.md) · [PENDING](../../features/PENDING.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
