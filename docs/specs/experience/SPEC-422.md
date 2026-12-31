# SPEC-422 — UX-22 · Detalhes da saúde financeira

```yaml
{
  "id": "SPEC-422",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/22-saude-financeira.md",
    "docs/features/FEATURE-27.md",
    "docs/contracts/22-dashboard.md",
    "docs/ux/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "security"
  ],
  "tarefas": {
    "TASK-0422": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-22"
  ],
  "requisitos": {
    "FR-001": "Mostrar as seis dimensões com notas, pesos e lacunas e oferecer a evolução.",
    "FR-002": "Verificar o limite da decisão UX-22."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Detalhes da saúde financeira no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Na figura, a nota atual segue o exemplo da RN-03.01. O endividamento sem dados fica fora do cálculo. As cinco dimensões válidas somam 90% do peso e incluem as três obrigatórias. O histórico é fictício. O índice tem finalidade informativa e não se destina à avaliação de crédito."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Pedir nota com histórico insuficiente.",
      "esperado": "Exibir limitação sem nota zero artificial."
    }
  }
}
```

## Objetivo e limites

Verificar Detalhes da saúde financeira conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Na figura, a nota atual segue o exemplo da RN-03.01. O endividamento sem dados fica fora do cálculo. As cinco dimensões válidas somam 90% do peso e incluem as três obrigatórias. O histórico é fictício. O índice tem finalidade informativa e não se destina à avaliação de crédito.

Usar a PB-22 com uma consulta de Analytics por espaço, período e referência autorizada. Retornar as dimensões, notas disponíveis, pesos, contribuições, limitações e histórico com versão, composição e comparabilidade. Manter o cálculo determinístico em Financial, disponível sem IA externa.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0422** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [22-saude-financeira](../../ux/22-saude-financeira.md) · [FEATURE-27](../../features/FEATURE-27.md) · [22-dashboard](../../contracts/22-dashboard.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
