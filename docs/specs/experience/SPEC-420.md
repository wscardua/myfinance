# SPEC-420 — UX-20 · Painel administrativo de feedback da IA

```yaml
{
  "id": "SPEC-420",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/20-feedback-ia.md",
    "docs/adr/ADR-058.md",
    "docs/adr/ADR-234.md",
    "docs/features/FEATURE-31.md",
    "docs/contracts/21-feedback.md",
    "docs/ux/24-privacidade-feedback.md",
    "docs/ux/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "security"
  ],
  "tarefas": {
    "TASK-0420": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-20"
  ],
  "requisitos": {
    "FR-001": "Exibir votos, participação e satisfação por função, com acesso à visão geral.",
    "FR-002": "Verificar o limite da decisão UX-20."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Painel administrativo de feedback da IA no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "No exemplo fictício, a satisfação geral é de 88%. Em comprovantes, 150 dos 200 votos são positivos, e 20% das respostas receberam voto. A diferença orienta a investigação. Esses indicadores não medem diretamente a precisão da leitura automática."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Consultar feedback sem permissão geral.",
      "esperado": "Não revelar votos ou trechos."
    }
  }
}
```

## Objetivo e limites

Verificar Painel administrativo de feedback da IA conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

No exemplo fictício, a satisfação geral é de 88%. Em comprovantes, 150 dos 200 votos são positivos, e 20% das respostas receberam voto. A diferença orienta a investigação. Esses indicadores não medem diretamente a precisão da leitura automática.

Usar GetFeedbackReport da PB-21 com relatórios predefinidos e períodos fechados. Revalidar o administrador geral em cada consulta. Exibir os indicadores calculados pelo servidor e diferenciar taxa indisponível de zero.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0420** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [20-feedback-ia](../../ux/20-feedback-ia.md) · [ADR-058](../../adr/ADR-058.md) · [ADR-234](../../adr/ADR-234.md) · [FEATURE-31](../../features/FEATURE-31.md) · [21-feedback](../../contracts/21-feedback.md) · [24-privacidade-feedback](../../ux/24-privacidade-feedback.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
