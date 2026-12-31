# SPEC-424 — UX-24 · Limites de divulgação do feedback da IA

```yaml
{
  "id": "SPEC-424",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/24-privacidade-feedback.md",
    "docs/adr/ADR-234.md",
    "docs/contracts/21-feedback.md",
    "docs/ux/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "security"
  ],
  "tarefas": {
    "TASK-0424": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-24"
  ],
  "requisitos": {
    "FR-001": "Exigir ao menos 20 participantes distintos por grupo no período, além das demais verificações de privacidade.",
    "FR-002": "Verificar o limite da decisão UX-24."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Limites de divulgação do feedback da IA no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Contar no servidor cada usuário autenticado uma vez por grupo no período, mesmo que tenha avaliado várias respostas ou participado em vários espaços. Preservar o cálculo de satisfação e participação por votos da PB-21. O limite restringe a divulgação e não impede o usuário de votar, corrigir ou retirar uma avaliação."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Apurar 60 votos de 15 pessoas e repetir com 19 participantes.",
      "esperado": "Ambos os grupos ficam ocultos. O número de votos não substitui o de participantes."
    }
  }
}
```

## Objetivo e limites

Verificar Limites de divulgação do feedback da IA conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

No exemplo fictício, 15 pessoas avaliaram 60 das 300 respostas e 45 votos foram positivos. Supondo as demais verificações satisfeitas, a opção A exibe o grupo e a B o omite. Como o exemplo contém um único grupo, a B deixa o relatório indisponível. O limite de 20 é uma decisão de produto ainda sem validação empírica. O número mínimo isolado não garante anonimato.

Contar no servidor cada usuário autenticado uma vez por grupo no período, mesmo que tenha avaliado várias respostas ou participado em vários espaços. Preservar o cálculo de satisfação e participação por votos da PB-21. O limite restringe a divulgação e não impede o usuário de votar, corrigir ou retirar uma avaliação.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0424** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [24-privacidade-feedback](../../ux/24-privacidade-feedback.md) · [ADR-234](../../adr/ADR-234.md) · [21-feedback](../../contracts/21-feedback.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
