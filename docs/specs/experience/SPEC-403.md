# SPEC-403 — UX-03 · Prioridade dos indicadores no dashboard

```yaml
{
  "id": "SPEC-403",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/03-dashboard.md",
    "docs/adr/ADR-041.md",
    "docs/adr/ADR-266.md",
    "docs/adr/ADR-365.md",
    "docs/adr/ADR-366.md",
    "docs/features/FEATURE-01.md",
    "docs/contracts/22-dashboard.md",
    "docs/ux/02-densidade.md",
    "docs/ux/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "security"
  ],
  "tarefas": {
    "TASK-0403": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-03"
  ],
  "requisitos": {
    "FR-001": "Valor livre até o corte, composição e próximos vencimentos. Em seguida, resultado realizado.",
    "FR-002": "Verificar o limite da decisão UX-03."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Prioridade dos indicadores no dashboard no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Dar prioridade ao saldo livre e aos próximos vencimentos. Preservar o resultado do período, o gráfico integrado e os demais indicadores autorizados. A comparação mostra apenas o início do painel após o usuário revelar os valores. O desenho vetorial usa dados fictícios."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Ocultar composição do saldo.",
      "esperado": "Não expor valores nos anúncios."
    }
  }
}
```

## Objetivo e limites

Verificar Prioridade dos indicadores no dashboard conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Dar prioridade ao saldo livre e aos próximos vencimentos. Preservar o resultado do período, o gráfico integrado e os demais indicadores autorizados. A comparação mostra apenas o início do painel após o usuário revelar os valores. O desenho vetorial usa dados fictícios.

Abertura. Aplicar a privacidade antes da primeira exibição. Em modo oculto, mascarar montantes sem sinal ou cor indicativa e ocultar escalas. Anunciar “Valor oculto”. A recuperação de preferências não revela dados.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0403** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [03-dashboard](../../ux/03-dashboard.md) · [ADR-041](../../adr/ADR-041.md) · [ADR-266](../../adr/ADR-266.md) · [ADR-365](../../adr/ADR-365.md) · [ADR-366](../../adr/ADR-366.md) · [FEATURE-01](../../features/FEATURE-01.md) · [22-dashboard](../../contracts/22-dashboard.md) · [02-densidade](../../ux/02-densidade.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
