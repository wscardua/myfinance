# SPEC-431 — UX-31 · Ativação de alertas de preço de criptoativos

```yaml
{
  "id": "SPEC-431",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/31-alertas-cripto.md",
    "docs/adr/ADR-213.md",
    "docs/features/FEATURE-24.md",
    "docs/features/FEATURE-32.md",
    "docs/contracts/37-alertas.md",
    "docs/ux/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "security"
  ],
  "tarefas": {
    "TASK-0431": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-31"
  ],
  "requisitos": {
    "FR-001": "Avaliar a última referência elegível ao salvar e informar se o limite já foi atingido.",
    "FR-002": "Verificar o limite da decisão UX-31."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Ativação de alertas de preço de criptoativos no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Mostrar “Limite já atingido na última cotação” no aplicativo, com fonte, preço, moeda e horário. Somente ao visualizar os detalhes autorizados, aplicar a leitura sincronizada. Respeitar a privacidade e as preferências de entrega. Não consultar o provedor novamente nem prometer acompanhamento em tempo real."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Ativar limite já atingido.",
      "esperado": "Indicar a condição inicial ao usuário."
    }
  }
}
```

## Objetivo e limites

Verificar Ativação de alertas de preço de criptoativos conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Mostrar “Limite já atingido na última cotação” no aplicativo, com fonte, preço, moeda e horário. Somente ao visualizar os detalhes autorizados, aplicar a leitura sincronizada. Respeitar a privacidade e as preferências de entrega. Não consultar o provedor novamente nem prometer acompanhamento em tempo real.

Na criação, reativação ou alteração do ativo, moeda, direção ou limite, avaliar a referência elegível. Um simples reenvio da mesma gravação não cria nova ocorrência. Revalidar usuário, espaço e acesso à carteira.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0431** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [31-alertas-cripto](../../ux/31-alertas-cripto.md) · [ADR-213](../../adr/ADR-213.md) · [FEATURE-24](../../features/FEATURE-24.md) · [FEATURE-32](../../features/FEATURE-32.md) · [37-alertas](../../contracts/37-alertas.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
