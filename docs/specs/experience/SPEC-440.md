# SPEC-440 — UX-40 · Exclusão de memórias pessoais em lote

```yaml
{
  "id": "SPEC-440",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/40-memorias.md",
    "docs/adr/ADR-098.md",
    "docs/adr/ADR-099.md",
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
    "TASK-0440": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-40"
  ],
  "requisitos": {
    "FR-001": "Manter a exclusão individual e permitir revisar e excluir os padrões selecionados em uma única confirmação.",
    "FR-002": "Verificar o limite da decisão UX-40."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Exclusão de memórias pessoais em lote no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Limitar o lote aos padrões inferidos do próprio usuário no espaço atual. Manter preferências globais, memórias confirmadas e regras compartilhadas fora da seleção em lote."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Excluir padrões selecionados.",
      "esperado": "Preservar compras originais e padrões não escolhidos."
    }
  }
}
```

## Objetivo e limites

Verificar Exclusão de memórias pessoais em lote conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Limitar o lote aos padrões inferidos do próprio usuário no espaço atual. Manter preferências globais, memórias confirmadas e regras compartilhadas fora da seleção em lote.

Mostrar origem autorizada, finalidade, escopo e quantidade selecionada. Sem pré-seleção ou inclusão automática de resultados futuros. Ao trocar de espaço, limpar a seleção e revalidar permissões.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0440** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [40-memorias](../../ux/40-memorias.md) · [ADR-098](../../adr/ADR-098.md) · [ADR-099](../../adr/ADR-099.md) · [15-memorias](../../data-model/15-memorias.md) · [36-aprendizado](../../contracts/36-aprendizado.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
