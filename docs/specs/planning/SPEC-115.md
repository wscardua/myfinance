# SPEC-115 — FEATURE-15 · PLANEJAMENTO POR PROJETOS

```yaml
{
  "id": "SPEC-115",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "V0.6",
  "fontes": [
    "docs/features/FEATURE-15.md",
    "docs/contracts/COVERAGE.md",
    "docs/features/REVIEW.md",
    "docs/adr/ADR-045.md",
    "docs/adr/ADR-174.md",
    "docs/adr/ADR-175.md",
    "docs/adr/ADR-184.md",
    "docs/adr/ADR-185.md",
    "docs/adr/ADR-186.md",
    "docs/adr/ADR-187.md",
    "docs/adr/ADR-188.md",
    "docs/adr/ADR-189.md",
    "docs/adr/ADR-192.md",
    "docs/adr/ADR-258.md",
    "docs/features/FEATURE-14.md",
    "docs/data-model/12-planejamento.md",
    "docs/contracts/23-cadastros.md",
    "docs/contracts/32-rateios.md",
    "docs/contracts/33-reservas.md",
    "docs/ux/13-meta-projeto.md",
    "docs/ux/32-alertas-planejamento.md",
    "docs/ux/43-encerramento-projetos.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "security",
    "financial"
  ],
  "tarefas": {
    "TASK-0115": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "FEATURE-15"
  ],
  "requisitos": {
    "FR-001": "Permitir concluir atividades com pendências visíveis.",
    "FR-002": "Respeitar os limites de leitura e execução da funcionalidade."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Concluir projeto com conta em aberto.",
      "esperado": "Compromisso continua exigível."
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

Delimitar planejamento por projetos no catálogo. A entrega cobre o recorte do backlog vinculado.

## Fluxo e invariantes

Permitir concluir atividades com pendências visíveis. Concluir projeto com conta em aberto. Compromisso continua exigível.

**Especificações complementares** · [SPEC-312](../database/SPEC-312.md) · [SPEC-223](../contracts/SPEC-223.md) · [SPEC-232](../contracts/SPEC-232.md) · [SPEC-233](../contracts/SPEC-233.md) · [SPEC-413](../experience/SPEC-413.md) · [SPEC-432](../experience/SPEC-432.md) · [SPEC-443](../experience/SPEC-443.md)

### Pontos do catálogo para revisão

Conferir na fonte o alcance de cada item antes de detalhar novas operações.

- Definição do objetivo.
- Construção assistida do projeto.
- Orçamento detalhado.
- Cronograma.
- Marcos definidos em conjunto com o usuário.
- Receitas e despesas associadas.
- Documentos vinculados.
- Planejado versus realizado.
- Identificação de riscos.
- Revisão de etapas.
- Acompanhamento proativo pela IA.
- Propostas de replanejamento.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0115** — Conferir backend/src/finance/modules/planning e as superfícies autorizadas. Usar a matriz de cobertura para selecionar as PB, MD e UX do caso. Isolar operações com especificação incompleta antes de programar.

- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.
- **financial** — Financial usa decimal exato e moeda explícita. Compare o saldo com as partidas por moeda e data de efeito. Reenvio da intenção não duplica efeitos. Preserve liquidações e separe projeções.

Fontes · [FEATURE-15](../../features/FEATURE-15.md) · [COVERAGE](../../contracts/COVERAGE.md) · [REVIEW](../../features/REVIEW.md) · [ADR-045](../../adr/ADR-045.md) · [ADR-174](../../adr/ADR-174.md) · [ADR-175](../../adr/ADR-175.md) · [ADR-184](../../adr/ADR-184.md) · [ADR-185](../../adr/ADR-185.md) · [ADR-186](../../adr/ADR-186.md) · [ADR-187](../../adr/ADR-187.md) · [ADR-188](../../adr/ADR-188.md) · [ADR-189](../../adr/ADR-189.md) · [ADR-192](../../adr/ADR-192.md) · [ADR-258](../../adr/ADR-258.md) · [FEATURE-14](../../features/FEATURE-14.md) · [12-planejamento](../../data-model/12-planejamento.md) · [23-cadastros](../../contracts/23-cadastros.md) · [32-rateios](../../contracts/32-rateios.md) · [33-reservas](../../contracts/33-reservas.md) · [13-meta-projeto](../../ux/13-meta-projeto.md) · [32-alertas-planejamento](../../ux/32-alertas-planejamento.md) · [43-encerramento-projetos](../../ux/43-encerramento-projetos.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
