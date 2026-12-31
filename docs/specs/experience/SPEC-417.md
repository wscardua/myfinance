# SPEC-417 — UX-17 · Esclarecimento de lançamentos no assistente

```yaml
{
  "id": "SPEC-417",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/17-esclarecimentos.md",
    "docs/adr/ADR-066.md",
    "docs/adr/ADR-275.md",
    "docs/features/FEATURE-20.md",
    "docs/contracts/16-respostas.md",
    "docs/contracts/35-propostas.md",
    "docs/ux/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "security"
  ],
  "tarefas": {
    "TASK-0417": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-17"
  ],
  "requisitos": {
    "FR-001": "Mostrar as contas elegíveis no item pendente, mantendo a resposta por texto.",
    "FR-002": "Verificar o limite da decisão UX-17."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Esclarecimento de lançamentos no assistente no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "No exemplo fictício, a conta pessoal está explícita para o mercado. A farmácia continua pendente até o usuário indicar a conta. Não copiar automaticamente a escolha do primeiro item."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Responder a pedido ambíguo.",
      "esperado": "Mostrar só contas elegíveis e aguardar confirmação."
    }
  }
}
```

## Objetivo e limites

Verificar Esclarecimento de lançamentos no assistente conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

No exemplo fictício, a conta pessoal está explícita para o mercado. A farmácia continua pendente até o usuário indicar a conta. Não copiar automaticamente a escolha do primeiro item.

Vincular o esclarecimento ao espaço, conversa, versão da proposta, item e campo. Na PB-16, usar opções estruturadas fornecidas pelo servidor. Validar a conta escolhida por identificador e permissão atual. Não enviar a lista de contas a um modelo externo para exibir o seletor.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0417** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [17-esclarecimentos](../../ux/17-esclarecimentos.md) · [ADR-066](../../adr/ADR-066.md) · [ADR-275](../../adr/ADR-275.md) · [FEATURE-20](../../features/FEATURE-20.md) · [16-respostas](../../contracts/16-respostas.md) · [35-propostas](../../contracts/35-propostas.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
