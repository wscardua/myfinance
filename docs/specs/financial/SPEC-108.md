# SPEC-108 — FEATURE-08 · CONTAS A PAGAR E RECEBER

```yaml
{
  "id": "SPEC-108",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "V0.3",
  "fontes": [
    "docs/features/FEATURE-08.md",
    "docs/contracts/COVERAGE.md",
    "docs/features/REVIEW.md",
    "docs/data-model/09-compromissos.md",
    "docs/contracts/09-liquidacoes.md",
    "docs/ux/08-diferenca.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "financial",
    "database",
    "security"
  ],
  "tarefas": {
    "TASK-0108": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "FEATURE-08"
  ],
  "requisitos": {
    "FR-001": "Separar compromisso e liquidação.",
    "FR-002": "Respeitar os limites de leitura e execução da funcionalidade."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Pagar 40 de 100 BRL.",
      "esperado": "Residual de 60 e saída efetiva de 40."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Repetir o fluxo com a sessão encerrada antes da ação.",
      "esperado": "Sem nova leitura privada, alteração confirmada ou efeito derivado autorizado pela sessão anterior."
    }
  }
}
```

## Objetivo e limites

Delimitar contas a pagar e receber no catálogo. A entrega cobre o recorte do backlog vinculado.

## Fluxo e invariantes

Separar compromisso e liquidação. Pagar 40 de 100 BRL. Residual de 60 e saída efetiva de 40.

**Especificações complementares** · [SPEC-309](../database/SPEC-309.md) · [SPEC-209](../contracts/SPEC-209.md) · [SPEC-408](../experience/SPEC-408.md)

### Pontos do catálogo para revisão

Conferir na fonte o alcance de cada item antes de detalhar novas operações.

- Controle de atrasos.
- Juros, multas e descontos.
- Previsão de recebimentos.
- Lembretes.
- Renegociação de datas e valores.
- Impacto no fluxo de caixa.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0108** — Conferir backend/src/finance/modules/financial e as superfícies autorizadas. Usar a matriz de cobertura para selecionar as PB, MD e UX do caso. Isolar operações com especificação incompleta antes de programar.

- **financial** — Financial usa decimal exato e moeda explícita. Compare o saldo com as partidas por moeda e data de efeito. Reenvio da intenção não duplica efeitos. Preserve liquidações e separe projeções.
- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [FEATURE-08](../../features/FEATURE-08.md) · [COVERAGE](../../contracts/COVERAGE.md) · [REVIEW](../../features/REVIEW.md) · [09-compromissos](../../data-model/09-compromissos.md) · [09-liquidacoes](../../contracts/09-liquidacoes.md) · [08-diferenca](../../ux/08-diferenca.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
