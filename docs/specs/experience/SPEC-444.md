# SPEC-444 — UX-44 · Alterações em orçamentos recorrentes

```yaml
{
  "id": "SPEC-444",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/44-orcamentos-recorrentes.md",
    "docs/features/FEATURE-12.md",
    "docs/data-model/12-planejamento.md",
    "docs/contracts/32-rateios.md",
    "docs/ux/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "security"
  ],
  "tarefas": {
    "TASK-0444": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-44"
  ],
  "requisitos": {
    "FR-001": "Oferecer “Só este período” ou “A partir deste período” na mesma tela. Mostrar os períodos afetados antes de confirmar.",
    "FR-002": "Verificar o limite da decisão UX-44."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Alterações em orçamentos recorrentes no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Exigir escolha explícita do alcance. Preservar períodos anteriores, exceções individuais já confirmadas e reajustes posteriores. Mostrar onde a alteração termina e solicitar nova revisão se o plano mudar durante o preenchimento."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Editar limite recorrente.",
      "esperado": "Exigir escolha explícita do alcance."
    }
  }
}
```

## Objetivo e limites

Verificar Alterações em orçamentos recorrentes conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Exigir escolha explícita do alcance. Preservar períodos anteriores, exceções individuais já confirmadas e reajustes posteriores. Mostrar onde a alteração termina e solicitar nova revisão se o plano mudar durante o preenchimento.

Separar o limite base, o ajuste excepcional, a margem positiva trazida e os remanejamentos. Mostrar o total disponível antes e depois. Manter remanejamentos restritos ao período original.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0444** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [44-orcamentos-recorrentes](../../ux/44-orcamentos-recorrentes.md) · [FEATURE-12](../../features/FEATURE-12.md) · [12-planejamento](../../data-model/12-planejamento.md) · [32-rateios](../../contracts/32-rateios.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
