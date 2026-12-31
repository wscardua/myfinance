# SPEC-433 — UX-33 · Devoluções de transferências em trânsito

```yaml
{
  "id": "SPEC-433",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/33-devolucoes.md",
    "docs/adr/ADR-024.md",
    "docs/adr/ADR-025.md",
    "docs/adr/ADR-039.md",
    "docs/features/FEATURE-04.md",
    "docs/contracts/28-transferencias.md",
    "docs/ux/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "security"
  ],
  "tarefas": {
    "TASK-0433": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-33"
  ],
  "requisitos": {
    "FR-001": "Aceitar o crédito verificado pelo usuário com valor, moeda, conta e data efetiva. Permitir conciliar o extrato depois.",
    "FR-002": "Verificar o limite da decisão UX-33."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Devoluções de transferências em trânsito no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Aplicar a devoluções integrais e parciais na moeda de origem, sem nova conversão. Preservar a possibilidade de confirmar a partir do extrato. A PB-28 já permite confirmar manualmente a saída em um caso específico. Esta decisão trata do retorno à origem após débito confirmado."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Confirmar devolução parcial.",
      "esperado": "Manter saldo residual elegível para nova devolução."
    }
  }
}
```

## Objetivo e limites

Verificar Devoluções de transferências em trânsito conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Aplicar a devoluções integrais e parciais na moeda de origem, sem nova conversão. Preservar a possibilidade de confirmar a partir do extrato. A PB-28 já permite confirmar manualmente a saída em um caso específico. Esta decisão trata do retorno à origem após débito confirmado.

Mostrar o débito original, o valor recebido no destino, devoluções anteriores e o saldo ainda em trânsito. Informar o impacto da devolução antes de confirmar. Um aviso de rejeição, cancelamento ou sugestão da IA não comprova o crédito.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0433** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [33-devolucoes](../../ux/33-devolucoes.md) · [ADR-024](../../adr/ADR-024.md) · [ADR-025](../../adr/ADR-025.md) · [ADR-039](../../adr/ADR-039.md) · [FEATURE-04](../../features/FEATURE-04.md) · [28-transferencias](../../contracts/28-transferencias.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
