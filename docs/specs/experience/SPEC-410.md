# SPEC-410 — UX-10 · Pausa e encerramento de recorrências

```yaml
{
  "id": "SPEC-410",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/10-recorrencias.md",
    "docs/adr/ADR-026.md",
    "docs/features/FEATURE-07.md",
    "docs/contracts/27-recorrencias.md",
    "docs/ux/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "security"
  ],
  "tarefas": {
    "TASK-0410": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-10"
  ],
  "requisitos": {
    "FR-001": "Indicar a primeira ocorrência após a pausa. Encerrar a série não prevê retorno automático.",
    "FR-002": "Verificar o limite da decisão UX-10."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Pausa e encerramento de recorrências no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "No exemplo, mostrar as duas previsões suspensas e a retomada em 10 de março. Se o usuário escolher “Encerrar série”, pedir a primeira ocorrência que deixará de ser prevista e informar que não haverá retomada automática. Pausar ou encerrar no orgfin4u não cancela contratos ou cobranças externas."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Retomar série pausada.",
      "esperado": "Explicitar a primeira ocorrência de volta."
    }
  }
}
```

## Objetivo e limites

Verificar Pausa e encerramento de recorrências conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

No exemplo, mostrar as duas previsões suspensas e a retomada em 10 de março. Se o usuário escolher “Encerrar série”, pedir a primeira ocorrência que deixará de ser prevista e informar que não haverá retomada automática. Pausar ou encerrar no orgfin4u não cancela contratos ou cobranças externas.

Na PB-27, usar PreviewRecurringScheduleChange com espaço, série, versão esperada, ação PAUSE ou END, posição inicial inclusiva e posição de retorno exclusiva da pausa. Exigir retorno posterior ao início e dentro da série para PAUSE. Omitir retorno para END. Se não houver retorno válido, explicar o motivo e oferecer encerramento sem selecioná-lo automaticamente.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0410** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [10-recorrencias](../../ux/10-recorrencias.md) · [ADR-026](../../adr/ADR-026.md) · [FEATURE-07](../../features/FEATURE-07.md) · [27-recorrencias](../../contracts/27-recorrencias.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
