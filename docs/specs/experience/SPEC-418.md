# SPEC-418 — UX-18 · Controles de personalização do assistente

```yaml
{
  "id": "SPEC-418",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/18-personalizacao.md",
    "docs/adr/ADR-098.md",
    "docs/adr/ADR-104.md",
    "docs/adr/ADR-105.md",
    "docs/features/FEATURE-26.md",
    "docs/data-model/15-memorias.md",
    "docs/contracts/36-aprendizado.md",
    "docs/ux/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "security"
  ],
  "tarefas": {
    "TASK-0418": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-18"
  ],
  "requisitos": {
    "FR-001": "Exibir o estado, o efeito e a ação de cada controle na mesma tela.",
    "FR-002": "Verificar o limite da decisão UX-18."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Controles de personalização do assistente no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "No exemplo, o usuário pausou as sugestões e manteve o aprendizado. A imagem ilustra uma combinação possível. Não define os valores iniciais."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Desativar uma preferência.",
      "esperado": "Exibir o efeito sem mudar controles independentes."
    }
  }
}
```

## Objetivo e limites

Verificar Controles de personalização do assistente conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

No exemplo, o usuário pausou as sugestões e manteve o aprendizado. A imagem ilustra uma combinação possível. Não define os valores iniciais.

Mostrar o usuário e o espaço de aplicação. Conforme o ADR-104, pausar sugestões opcionais mantém pedidos diretos, esclarecimentos necessários e alertas financeiros. Retomar sem acumular sugestões do intervalo.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0418** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [18-personalizacao](../../ux/18-personalizacao.md) · [ADR-098](../../adr/ADR-098.md) · [ADR-104](../../adr/ADR-104.md) · [ADR-105](../../adr/ADR-105.md) · [FEATURE-26](../../features/FEATURE-26.md) · [15-memorias](../../data-model/15-memorias.md) · [36-aprendizado](../../contracts/36-aprendizado.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
