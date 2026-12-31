# SPEC-406 — UX-06 · Revisão de importações com pendências

```yaml
{
  "id": "SPEC-406",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/06-revisao-importacao.md",
    "docs/adr/ADR-289.md",
    "docs/adr/ADR-290.md",
    "docs/contracts/07-importacoes.md",
    "docs/ux/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "security"
  ],
  "tarefas": {
    "TASK-0406": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-06"
  ],
  "requisitos": {
    "FR-001": "Abrir um resumo dos problemas e permitir consultar as linhas de cada grupo ou o arquivo inteiro.",
    "FR-002": "Verificar o limite da decisão UX-06."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Revisão de importações com pendências no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "No exemplo, quatro linhas antecedem a abertura da conta, duas têm valor inválido e duas dependem de outras linhas. Revisar os 92 aptos abre a confirmação explícita do escopo e da quantidade. As oito pendências continuam disponíveis para correção."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Filtrar linhas por motivo.",
      "esperado": "Preservar as demais pendências."
    }
  }
}
```

## Objetivo e limites

Verificar Revisão de importações com pendências conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

No exemplo, quatro linhas antecedem a abertura da conta, duas têm valor inválido e duas dependem de outras linhas. Revisar os 92 aptos abre a confirmação explícita do escopo e da quantidade. As oito pendências continuam disponíveis para correção.

Ao abrir um grupo, mostrar linha de origem, todos os motivos e campos corrigíveis. Manter a ordem original dentro do grupo. Permitir voltar ao resumo pelo teclado, recuperando o foco. Não aplicar correções em massa.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0406** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [06-revisao-importacao](../../ux/06-revisao-importacao.md) · [ADR-289](../../adr/ADR-289.md) · [ADR-290](../../adr/ADR-290.md) · [07-importacoes](../../contracts/07-importacoes.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
