# SPEC-415 — UX-15 · Registro de transferências entre carteiras

```yaml
{
  "id": "SPEC-415",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/15-transferencia-cripto.md",
    "docs/adr/ADR-053.md",
    "docs/features/FEATURE-32.md",
    "docs/contracts/11-movimentacoes.md",
    "docs/ux/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "security"
  ],
  "tarefas": {
    "TASK-0415": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-15"
  ],
  "requisitos": {
    "FR-001": "Perguntar o que já foi confirmado e mostrar os campos correspondentes.",
    "FR-002": "Verificar o limite da decisão UX-15."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Registro de transferências entre carteiras no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Na ilustração, o usuário já escolheu “Só a saída” e indicou que a taxa de 0,0001 BTC integra o débito de 0,0200 BTC. Restam 0,0199 BTC em trânsito. A consulta consolidada inclui esse principal uma vez, separado do disponível."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Registrar só a saída confirmada.",
      "esperado": "Mostrar trânsito sem antecipar o recebimento."
    }
  }
}
```

## Objetivo e limites

Verificar Registro de transferências entre carteiras conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Na ilustração, o usuário já escolheu “Só a saída” e indicou que a taxa de 0,0001 BTC integra o débito de 0,0200 BTC. Restam 0,0199 BTC em trânsito. A consulta consolidada inclui esse principal uma vez, separado do disponível.

Começar sem confirmação presumida. Se houver recebimento, pedir a quantidade e a data efetivas, inclusive em crédito parcial. Permitir rever a escolha pelo teclado antes da confirmação.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0415** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [15-transferencia-cripto](../../ux/15-transferencia-cripto.md) · [ADR-053](../../adr/ADR-053.md) · [FEATURE-32](../../features/FEATURE-32.md) · [11-movimentacoes](../../contracts/11-movimentacoes.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
