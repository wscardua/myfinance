# SPEC-438 — UX-38 · Criação de cadastros durante o preenchimento

```yaml
{
  "id": "SPEC-438",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/38-cadastros.md",
    "docs/features/FEATURE-02.md",
    "docs/features/FEATURE-03.md",
    "docs/features/FEATURE-05.md",
    "docs/features/FEATURE-06.md",
    "docs/contracts/06-operacoes.md",
    "docs/contracts/23-cadastros.md",
    "docs/ux/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "security"
  ],
  "tarefas": {
    "TASK-0438": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-38"
  ],
  "requisitos": {
    "FR-001": "Oferecer “Criar e selecionar” no próprio formulário, com confirmação explícita e gravação independente.",
    "FR-002": "Verificar o limite da decisão UX-38."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Criação de cadastros durante o preenchimento no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Antes da criação, informar “Este cadastro ficará salvo mesmo se você cancelar a operação”. Quem só pesquisar ou cancelar o novo cadastro não grava nada. A criação não confirma uma conta, despesa, receita ou saldo inicial."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Criar fornecedor e cancelar o lançamento.",
      "esperado": "Fornecedor confirmado permanece salvo."
    }
  }
}
```

## Objetivo e limites

Verificar Criação de cadastros durante o preenchimento conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Antes da criação, informar “Este cadastro ficará salvo mesmo se você cancelar a operação”. Quem só pesquisar ou cancelar o novo cadastro não grava nada. A criação não confirma uma conta, despesa, receita ou saldo inicial.

Preservar o preenchimento no painel de trabalho. Mostrar resultados autorizados antes de criar, com origem global ou privada quando aplicável. Oferecer reutilização e nunca mesclar por semelhança de nome.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0438** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [38-cadastros](../../ux/38-cadastros.md) · [FEATURE-02](../../features/FEATURE-02.md) · [FEATURE-03](../../features/FEATURE-03.md) · [FEATURE-05](../../features/FEATURE-05.md) · [FEATURE-06](../../features/FEATURE-06.md) · [06-operacoes](../../contracts/06-operacoes.md) · [23-cadastros](../../contracts/23-cadastros.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
