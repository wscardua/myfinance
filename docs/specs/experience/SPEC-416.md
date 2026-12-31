# SPEC-416 — UX-16 · Conferência de comprovantes após leitura automática

```yaml
{
  "id": "SPEC-416",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/16-comprovantes.md",
    "docs/adr/ADR-123.md",
    "docs/adr/ADR-271.md",
    "docs/features/FEATURE-19.md",
    "docs/contracts/15-consulta-documental.md",
    "docs/contracts/34-revisao-documental.md",
    "docs/ux/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "security"
  ],
  "tarefas": {
    "TASK-0416": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-16"
  ],
  "requisitos": {
    "FR-001": "Ao revisar um campo, mostrar o trecho autorizado na mesma tela.",
    "FR-002": "Verificar o limite da decisão UX-16."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Conferência de comprovantes após leitura automática no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "O exemplo fictício mostra a tela após a escolha de corrigir o valor. Preservar a leitura automática e o arquivo original. O usuário pode adiar a conferência sem aceitar o valor sugerido."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Abrir evidência revogada.",
      "esperado": "Ocultar trecho e bloquear revisão indevida."
    }
  }
}
```

## Objetivo e limites

Verificar Conferência de comprovantes após leitura automática conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

O exemplo fictício mostra a tela após a escolha de corrigir o valor. Preservar a leitura automática e o arquivo original. O usuário pode adiar a conferência sem aceitar o valor sugerido.

Consultar apenas a evidência do campo ativo pela PB-34 e pela PB-15. Revalidar espaço, versão, extração, permissões e perfil documental. Mostrar a confiança quando disponível. Descartar respostas tardias ao mudar de campo.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0416** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [16-comprovantes](../../ux/16-comprovantes.md) · [ADR-123](../../adr/ADR-123.md) · [ADR-271](../../adr/ADR-271.md) · [FEATURE-19](../../features/FEATURE-19.md) · [15-consulta-documental](../../contracts/15-consulta-documental.md) · [34-revisao-documental](../../contracts/34-revisao-documental.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
