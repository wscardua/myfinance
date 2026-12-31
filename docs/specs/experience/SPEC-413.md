# SPEC-413 — UX-13 · Meta vinculada a um projeto

```yaml
{
  "id": "SPEC-413",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/13-meta-projeto.md",
    "docs/features/FEATURE-14.md",
    "docs/features/FEATURE-15.md",
    "docs/data-model/12-planejamento.md",
    "docs/contracts/33-reservas.md",
    "docs/ux/43-encerramento-projetos.md",
    "docs/ux/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "security"
  ],
  "tarefas": {
    "TASK-0413": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-13"
  ],
  "requisitos": {
    "FR-001": "Mostrar os dois percentuais e respectivos valores restantes na mesma tela.",
    "FR-002": "Verificar o limite da decisão UX-13."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Meta vinculada a um projeto no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "No exemplo, R$ 8.000 representam 80% da meta de R$ 10.000 e cobrem 64% do orçamento de R$ 12.500. Faltam R$ 2.000 para a meta e R$ 4.500 para o projeto. As duas diferenças usam a mesma reserva e não devem ser somadas."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Vincular meta a projeto.",
      "esperado": "Distinguir os percentuais e as bases."
    }
  }
}
```

## Objetivo e limites

Verificar Meta vinculada a um projeto conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

No exemplo, R$ 8.000 representam 80% da meta de R$ 10.000 e cobrem 64% do orçamento de R$ 12.500. Faltam R$ 2.000 para a meta e R$ 4.500 para o projeto. As duas diferenças usam a mesma reserva e não devem ser somadas.

Em Planning, usar GetGoalProjectProgress por espaço, meta, projeto e data de referência. Verificar o vínculo e revalidar acesso às fontes conforme a MD-12. Consultar Financial para as reservas. Não revelar nomes, vínculos ou totais sem autorização.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0413** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [13-meta-projeto](../../ux/13-meta-projeto.md) · [FEATURE-14](../../features/FEATURE-14.md) · [FEATURE-15](../../features/FEATURE-15.md) · [12-planejamento](../../data-model/12-planejamento.md) · [33-reservas](../../contracts/33-reservas.md) · [43-encerramento-projetos](../../ux/43-encerramento-projetos.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
