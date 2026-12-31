# SPEC-409 — UX-09 · Conferência de fatura revisada

```yaml
{
  "id": "SPEC-409",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/09-fatura.md",
    "docs/features/FEATURE-09.md",
    "docs/data-model/10-faturas.md",
    "docs/contracts/09-liquidacoes.md",
    "docs/ux/34-primeira-fatura.md",
    "docs/ux/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "security"
  ],
  "tarefas": {
    "TASK-0409": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-09"
  ],
  "requisitos": {
    "FR-001": "Mostrar o que entrou, saiu ou mudou e oferecer a fatura completa.",
    "FR-002": "Verificar o limite da decisão UX-09."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Conferência de fatura revisada no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "No exemplo, o estorno de R$ 100 reduz a fatura de R$ 1.000 para R$ 900. Os R$ 400 já pagos permanecem registrados e restam R$ 500 a pagar. O estorno não constitui um segundo pagamento."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Atualizar fatura revisada.",
      "esperado": "Destacar mudanças sem registrar nova compra."
    }
  }
}
```

## Objetivo e limites

Verificar Conferência de fatura revisada conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

No exemplo, o estorno de R$ 100 reduz a fatura de R$ 1.000 para R$ 900. Os R$ 400 já pagos permanecem registrados e restam R$ 500 a pagar. O estorno não constitui um segundo pagamento.

Comparar a versão que o usuário estava conferindo com a vigente. Ao abrir diretamente, usar a versão anterior como referência e identificar as duas revisões. Sem versão anterior, abrir a composição vigente. Se a comparação não for confiável, explicar a limitação e oferecer a conferência integral autorizada.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0409** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [09-fatura](../../ux/09-fatura.md) · [FEATURE-09](../../features/FEATURE-09.md) · [10-faturas](../../data-model/10-faturas.md) · [09-liquidacoes](../../contracts/09-liquidacoes.md) · [34-primeira-fatura](../../ux/34-primeira-fatura.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
