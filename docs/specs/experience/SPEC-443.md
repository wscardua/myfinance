# SPEC-443 — UX-43 · Encerramento de projetos com pendências

```yaml
{
  "id": "SPEC-443",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/43-encerramento-projetos.md",
    "docs/adr/ADR-040.md",
    "docs/adr/ADR-185.md",
    "docs/adr/ADR-188.md",
    "docs/features/FEATURE-15.md",
    "docs/data-model/12-planejamento.md",
    "docs/contracts/33-reservas.md",
    "docs/ux/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "security"
  ],
  "tarefas": {
    "TASK-0443": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-43"
  ],
  "requisitos": {
    "FR-001": "Permitir concluir as atividades após revisar as pendências. Manter os compromissos e as reservas nos controles financeiros.",
    "FR-002": "Verificar o limite da decisão UX-43."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Encerramento de projetos com pendências no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Mostrar “Atividades concluídas” e indicar separadamente a situação financeira autorizada. Exigir confirmação do titular. O encerramento não libera dinheiro, cancela obrigações nem altera metas automaticamente."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Encerrar projeto com compromissos.",
      "esperado": "Manter pendências financeiras visíveis a quem tem acesso."
    }
  }
}
```

## Objetivo e limites

Verificar Encerramento de projetos com pendências conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Mostrar “Atividades concluídas” e indicar separadamente a situação financeira autorizada. Exigir confirmação do titular. O encerramento não libera dinheiro, cancela obrigações nem altera metas automaticamente.

Apresentar orçamento e realizado, próximos vencimentos, reservas e vínculos com metas dentro das permissões atuais. Não revelar recursos privados, contagens ou diferenças que permitam inferi-los. Se a cobertura for insuficiente, não afirmar que o projeto está quitado.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0443** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [43-encerramento-projetos](../../ux/43-encerramento-projetos.md) · [ADR-040](../../adr/ADR-040.md) · [ADR-185](../../adr/ADR-185.md) · [ADR-188](../../adr/ADR-188.md) · [FEATURE-15](../../features/FEATURE-15.md) · [12-planejamento](../../data-model/12-planejamento.md) · [33-reservas](../../contracts/33-reservas.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
