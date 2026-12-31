# SPEC-428 — UX-28 · Janela de recuperação do banco e dos documentos

```yaml
{
  "id": "SPEC-428",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/28-recuperacao.md",
    "docs/adr/ADR-216.md",
    "docs/adr/ADR-217.md",
    "docs/adr/ADR-218.md",
    "docs/adr/ADR-386.md",
    "docs/ux/27-exclusao-espacos.md",
    "docs/ux/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "security"
  ],
  "tarefas": {
    "TASK-0428": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-28"
  ],
  "requisitos": {
    "FR-001": "Adotar 30 dias como janela operacional de recuperação coordenada. Antes de ativar, validar a configuração, as dependências entre banco e arquivos, o custo por volume e o descarte efetivo. A decisão não autoriza contratar capacidade adicional.",
    "FR-002": "Verificar o limite da decisão UX-28."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Janela de recuperação do banco e dos documentos no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Antes da exclusão, explicar que cópias isoladas podem persistir durante a janela de recuperação. Não oferecer restauração ao usuário nem prometer eliminação física em data calculada apenas pela janela. A confirmação da exclusão permanece definitiva."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Restaurar cópia de 14 dias com exclusão posterior.",
      "esperado": "Reaplicar exclusão antes de liberar acesso."
    }
  }
}
```

## Objetivo e limites

Verificar Janela de recuperação do banco e dos documentos conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Adotar 30 dias como janela operacional de recuperação coordenada. Antes de ativar, validar a configuração, as dependências entre banco e arquivos, o custo por volume e o descarte efetivo. A decisão não autoriza contratar capacidade adicional.

Antes da exclusão, explicar que cópias isoladas podem persistir durante a janela de recuperação. Não oferecer restauração ao usuário nem prometer eliminação física em data calculada apenas pela janela. A confirmação da exclusão permanece definitiva.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0428** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [28-recuperacao](../../ux/28-recuperacao.md) · [ADR-216](../../adr/ADR-216.md) · [ADR-217](../../adr/ADR-217.md) · [ADR-218](../../adr/ADR-218.md) · [ADR-386](../../adr/ADR-386.md) · [27-exclusao-espacos](../../ux/27-exclusao-espacos.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
