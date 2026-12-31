# SPEC-107 — FEATURE-07 · RECORRÊNCIAS

```yaml
{
  "id": "SPEC-107",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "V0.3",
  "fontes": [
    "docs/features/FEATURE-07.md",
    "docs/contracts/COVERAGE.md",
    "docs/features/REVIEW.md",
    "docs/contracts/27-recorrencias.md",
    "docs/ux/10-recorrencias.md",
    "docs/ux/35-criacao-recorrencias.md",
    "docs/features/PENDING.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "financial",
    "database",
    "security"
  ],
  "tarefas": {
    "TASK-0107": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "FEATURE-07",
    "Q07"
  ],
  "requisitos": {
    "FR-001": "Ocorrências têm identidade estável.",
    "FR-002": "Q07 · Escolher por série entre estimativa manual e média aritmética das três últimas ocorrências comparáveis integralmente liquidadas. Atualizar automaticamente as estimativas históricas quando a base mudar. Permitir ajustar uma ocorrência sem alterar a série nem perder o ajuste em recálculos posteriores. Para a média, exigir três ocorrências completas da mesma série e moeda, com acesso autorizado. Se faltar histórico, solicitar uma estimativa manual. O motor financeiro calcula os valores. Quando a fatura chegar, substituir a estimativa pelo compromisso correspondente e projetar apenas o saldo em aberto, conforme ADR-026 e ADR-045. A estimativa não gera baixa nem altera o saldo efetivo.",
    "FR-003": "Respeitar os limites de leitura e execução da funcionalidade."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Deslocar vencimento de domingo para segunda e regenerar a janela.",
      "esperado": "A mesma ocorrência é preservada sem duplicação."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Conferir o caso da questão 7 do refinamento funcional.",
      "esperado": "Com três despesas liquidadas de R$ 280, R$ 320 e R$ 300, projetar R$ 300. Ao receber uma fatura de R$ 330 para a próxima ocorrência, substituir integralmente a previsão de R$ 300. Após pagar R$ 100, registrar R$ 100 realizados e projetar R$ 230 em aberto."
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

Delimitar recorrências no catálogo. A entrega cobre o recorte do backlog vinculado.

## Fluxo e invariantes

Ocorrências têm identidade estável. Deslocar vencimento de domingo para segunda e regenerar a janela. A mesma ocorrência é preservada sem duplicação.

**Especificações complementares** · [SPEC-227](../contracts/SPEC-227.md) · [SPEC-410](../experience/SPEC-410.md) · [SPEC-435](../experience/SPEC-435.md)

### Pontos do catálogo para revisão

Conferir na fonte o alcance de cada item antes de detalhar novas operações.

- Receitas e despesas recorrentes.
- Valores fixos e estimados.
- Data inicial e final.
- Geração de lançamentos previstos.
- Alteração de ocorrências individuais.
- Identificação inteligente de assinaturas e recorrências.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0107** — Conferir backend/src/finance/modules/financial e as superfícies autorizadas. Usar a matriz de cobertura para selecionar as PB, MD e UX do caso. Isolar operações com especificação incompleta antes de programar.

- **financial** — Financial usa decimal exato e moeda explícita. Compare o saldo com as partidas por moeda e data de efeito. Reenvio da intenção não duplica efeitos. Preserve liquidações e separe projeções.
- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [FEATURE-07](../../features/FEATURE-07.md) · [COVERAGE](../../contracts/COVERAGE.md) · [REVIEW](../../features/REVIEW.md) · [27-recorrencias](../../contracts/27-recorrencias.md) · [10-recorrencias](../../ux/10-recorrencias.md) · [35-criacao-recorrencias](../../ux/35-criacao-recorrencias.md) · [PENDING](../../features/PENDING.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
