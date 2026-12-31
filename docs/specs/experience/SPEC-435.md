# SPEC-435 — UX-35 · Cadastro de recorrências já existentes

```yaml
{
  "id": "SPEC-435",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/35-criacao-recorrencias.md",
    "docs/adr/ADR-026.md",
    "docs/features/FEATURE-07.md",
    "docs/contracts/27-recorrencias.md",
    "docs/ux/10-recorrencias.md",
    "docs/ux/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "security"
  ],
  "tarefas": {
    "TASK-0435": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-35"
  ],
  "requisitos": {
    "FR-001": "Permitir selecionar e confirmar lançamentos anteriores da mesma série. Manter disponível a criação sem vínculos.",
    "FR-002": "Verificar o limite da decisão UX-35."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Cadastro de recorrências já existentes no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Mostrar correspondências possíveis sem seleção automática. Antes de salvar, exibir as datas, valores e o impacto dos vínculos na previsão. Não gerar pagamentos, recebimentos ou pendências retroativas a partir de lacunas no histórico."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Identificar ocorrência já lançada.",
      "esperado": "Oferecer associação sem duplicar o fato."
    }
  }
}
```

## Objetivo e limites

Verificar Cadastro de recorrências já existentes conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Mostrar correspondências possíveis sem seleção automática. Antes de salvar, exibir as datas, valores e o impacto dos vínculos na previsão. Não gerar pagamentos, recebimentos ou pendências retroativas a partir de lacunas no histórico.

Informar a primeira ocorrência a prever, a frequência, o término opcional, a moeda e a regra de valor. Mostrar as próximas datas segundo a RN-01.01, incluindo ajustes de fim de semana e meses curtos.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0435** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [35-criacao-recorrencias](../../ux/35-criacao-recorrencias.md) · [ADR-026](../../adr/ADR-026.md) · [FEATURE-07](../../features/FEATURE-07.md) · [27-recorrencias](../../contracts/27-recorrencias.md) · [10-recorrencias](../../ux/10-recorrencias.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
