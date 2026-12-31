# SPEC-407 — UX-07 · Conciliação de pagamentos agrupados

```yaml
{
  "id": "SPEC-407",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/07-conciliacao.md",
    "docs/adr/ADR-025.md",
    "docs/features/FEATURE-18.md",
    "docs/contracts/08-conciliacao.md",
    "docs/ux/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "security"
  ],
  "tarefas": {
    "TASK-0407": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-07"
  ],
  "requisitos": {
    "FR-001": "Apresentar uma combinação plausível com os motivos, valores e acesso à seleção manual.",
    "FR-002": "Verificar o limite da decisão UX-07."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Conciliação de pagamentos agrupados no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "No exemplo, serviço e peças somam R$ 900,00. A data e a oficina coincidem. Esses indícios ajudam a encontrar os itens, mas o usuário precisa conferir e confirmar os dois vínculos. O valor que sobra para conciliar é distinto do saldo bancário."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Rejeitar combinação sugerida.",
      "esperado": "Não conciliar automaticamente."
    }
  }
}
```

## Objetivo e limites

Verificar Conciliação de pagamentos agrupados conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

No exemplo, serviço e peças somam R$ 900,00. A data e a oficina coincidem. Esses indícios ajudam a encontrar os itens, mas o usuário precisa conferir e confirmar os dois vínculos. O valor que sobra para conciliar é distinto do saldo bancário.

Havendo várias combinações plausíveis, permitir compará-las sem marcar uma opção. Sem sugestão, oferecer busca manual. Manter a navegação por teclado e respeitar a ocultação de valores.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0407** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [07-conciliacao](../../ux/07-conciliacao.md) · [ADR-025](../../adr/ADR-025.md) · [FEATURE-18](../../features/FEATURE-18.md) · [08-conciliacao](../../contracts/08-conciliacao.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
