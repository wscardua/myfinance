# SPEC-423 — UX-23 · Revisão de acesso a recursos compartilhados

```yaml
{
  "id": "SPEC-423",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/23-acesso.md",
    "docs/adr/ADR-174.md",
    "docs/adr/ADR-176.md",
    "docs/data-model/02-acesso.md",
    "docs/ux/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "security"
  ],
  "tarefas": {
    "TASK-0423": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-23"
  ],
  "requisitos": {
    "FR-001": "Mostrar quem ganha ou perde acesso, identificar quem mantém o acesso e oferecer a lista final.",
    "FR-002": "Verificar o limite da decisão UX-23."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Revisão de acesso a recursos compartilhados no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "No exemplo fictício, o titular inclui Ana e retira Bruno da consulta à conta. Os documentos vinculados preservam suas permissões independentes. Consultar o recurso não concede o direito de editar ou compartilhar."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Revogar acesso durante a prévia.",
      "esperado": "Invalidar a confirmação antiga."
    }
  }
}
```

## Objetivo e limites

Verificar Revisão de acesso a recursos compartilhados conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

No exemplo fictício, o titular inclui Ana e retira Bruno da consulta à conta. Os documentos vinculados preservam suas permissões independentes. Consultar o recurso não concede o direito de editar ou compartilhar.

Cada domínio responsável oferece prévia e confirmação específicas para acesso, separadas da edição cadastral. Informar espaço, recurso, versão esperada, modalidade e vínculos selecionados conforme a MD-02. Verificar a elegibilidade com Identity e apresentar os efeitos calculados pelo servidor.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0423** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [23-acesso](../../ux/23-acesso.md) · [ADR-174](../../adr/ADR-174.md) · [ADR-176](../../adr/ADR-176.md) · [02-acesso](../../data-model/02-acesso.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
