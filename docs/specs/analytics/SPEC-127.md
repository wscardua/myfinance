# SPEC-127 — FEATURE-27 · INDICADOR DE SAÚDE FINANCEIRA

```yaml
{
  "id": "SPEC-127",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "V0.8",
  "fontes": [
    "docs/features/FEATURE-27.md",
    "docs/contracts/COVERAGE.md",
    "docs/features/REVIEW.md",
    "docs/features/FEATURE-01.md",
    "docs/features/FEATURE-16.md",
    "docs/features/FEATURE-22.md",
    "docs/features/FEATURE-24.md",
    "docs/data-model/11-simulacoes.md",
    "docs/contracts/22-dashboard.md",
    "docs/ux/22-saude-financeira.md",
    "docs/features/PENDING.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "security"
  ],
  "tarefas": {
    "TASK-0127": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "FEATURE-27",
    "Q14"
  ],
  "requisitos": {
    "FR-001": "Calcular nota somente com cobertura elegível.",
    "FR-002": "Q14 · Incluir na V1.0 os indicadores individuais e um índice geral de 0 a 100. Mostrar o índice somente quando os dados autorizados forem suficientes. Manter os indicadores disponíveis separadamente e explicar as limitações. O índice é informativo, sem finalidade de avaliação de crédito. A questão 14 remeteu a fórmula, os pesos e a cobertura à etapa 6. A RN-03.01 aprovou a agregação ponderada, os pesos e a cobertura mínima em 30/12/2026. Na mesma data, a RN-03.02 definiu as seis escalas e a janela móvel de três meses completos. Manter o versionamento do método.",
    "FR-003": "Respeitar os limites de leitura e execução da funcionalidade."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Fornecer 80% do peso mas omitir dimensão obrigatória.",
      "esperado": "Sem índice geral artificial."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Conferir o caso da questão 14 do refinamento funcional.",
      "esperado": "Com dados insuficientes, manter as dimensões válidas e explicar a indisponibilidade da nota geral sem atribuir zero a informações ausentes."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Repetir o fluxo com a sessão encerrada antes da ação.",
      "esperado": "Sem nova leitura privada, alteração confirmada ou efeito derivado autorizado pela sessão anterior."
    }
  }
}
```

## Objetivo e limites

Delimitar indicador de saúde financeira no catálogo. A entrega cobre o recorte do backlog vinculado.

## Fluxo e invariantes

Calcular nota somente com cobertura elegível. Fornecer 80% do peso mas omitir dimensão obrigatória. Sem índice geral artificial.

**Especificações complementares** · [SPEC-311](../database/SPEC-311.md) · [SPEC-222](../contracts/SPEC-222.md) · [SPEC-422](../experience/SPEC-422.md)

### Pontos do catálogo para revisão

Conferir na fonte o alcance de cada item antes de detalhar novas operações.

- Equilíbrio entre receitas e despesas.
- Capacidade de poupança.
- Comprometimento de renda.
- Reservas.
- Regularidade de pagamentos.
- Indicadores de endividamento conforme dados disponíveis.
- Explicação transparente dos critérios.
- Recomendações de melhoria.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0127** — Conferir backend/src/finance/modules/analytics e as superfícies autorizadas. Usar a matriz de cobertura para selecionar as PB, MD e UX do caso. Isolar operações com especificação incompleta antes de programar.

- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [FEATURE-27](../../features/FEATURE-27.md) · [COVERAGE](../../contracts/COVERAGE.md) · [REVIEW](../../features/REVIEW.md) · [FEATURE-01](../../features/FEATURE-01.md) · [FEATURE-16](../../features/FEATURE-16.md) · [FEATURE-22](../../features/FEATURE-22.md) · [FEATURE-24](../../features/FEATURE-24.md) · [11-simulacoes](../../data-model/11-simulacoes.md) · [22-dashboard](../../contracts/22-dashboard.md) · [22-saude-financeira](../../ux/22-saude-financeira.md) · [PENDING](../../features/PENDING.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
