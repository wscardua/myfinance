# SPEC-132 — FEATURE-32 · CARTEIRA DE CRIPTOATIVOS

```yaml
{
  "id": "SPEC-132",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "V0.2",
  "fontes": [
    "docs/features/FEATURE-32.md",
    "docs/contracts/COVERAGE.md",
    "docs/features/REVIEW.md",
    "docs/adr/ADR-039.md",
    "docs/adr/ADR-041.md",
    "docs/adr/ADR-047.md",
    "docs/adr/ADR-049.md",
    "docs/adr/ADR-050.md",
    "docs/adr/ADR-051.md",
    "docs/adr/ADR-052.md",
    "docs/adr/ADR-053.md",
    "docs/adr/ADR-054.md",
    "docs/adr/ADR-055.md",
    "docs/adr/ADR-087.md",
    "docs/adr/ADR-174.md",
    "docs/adr/ADR-175.md",
    "docs/adr/ADR-230.md",
    "docs/adr/ADR-258.md",
    "docs/adr/ADR-283.md",
    "docs/architecture/ARQ-05-financial.md",
    "docs/architecture/ARQ-06-ai.md",
    "docs/features/FEATURE-11.md",
    "docs/features/FEATURE-24.md",
    "docs/features/FEATURE-29.md",
    "docs/data-model/07-criptoativos.md",
    "docs/data-model/08-cotacoes.md",
    "docs/contracts/10-carteira.md",
    "docs/contracts/11-movimentacoes.md",
    "docs/contracts/23-cadastros.md",
    "docs/contracts/25-arquivamento.md",
    "docs/contracts/31-cotacoes.md",
    "docs/contracts/37-alertas.md",
    "docs/contracts/38-abertura-cripto.md",
    "docs/ux/14-criptoativos.md",
    "docs/ux/15-transferencia-cripto.md",
    "docs/ux/26-consultas-cotacoes.md",
    "docs/ux/31-alertas-cripto.md",
    "docs/ux/36-cotacoes-manuais.md",
    "docs/ux/37-cadastro-cripto.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "financial",
    "database",
    "security"
  ],
  "tarefas": {
    "TASK-0132": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "FEATURE-32"
  ],
  "requisitos": {
    "FR-001": "Consolidar posição em trânsito uma vez.",
    "FR-002": "Respeitar os limites de leitura e execução da funcionalidade."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Registrar saída entre carteiras próprias antes da chegada.",
      "esperado": "Quantidade transferida aparece uma vez e a taxa fica discriminada."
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

Delimitar carteira de criptoativos no catálogo. A entrega cobre o recorte do backlog vinculado.

## Fluxo e invariantes

Consolidar posição em trânsito uma vez. Registrar saída entre carteiras próprias antes da chegada. Quantidade transferida aparece uma vez e a taxa fica discriminada.

**Especificações complementares** · [SPEC-307](../database/SPEC-307.md) · [SPEC-308](../database/SPEC-308.md) · [SPEC-210](../contracts/SPEC-210.md) · [SPEC-211](../contracts/SPEC-211.md) · [SPEC-223](../contracts/SPEC-223.md) · [SPEC-225](../contracts/SPEC-225.md) · [SPEC-231](../contracts/SPEC-231.md) · [SPEC-237](../contracts/SPEC-237.md) · [SPEC-238](../contracts/SPEC-238.md) · [SPEC-414](../experience/SPEC-414.md) · [SPEC-415](../experience/SPEC-415.md) · [SPEC-426](../experience/SPEC-426.md) · [SPEC-431](../experience/SPEC-431.md) · [SPEC-436](../experience/SPEC-436.md) · [SPEC-437](../experience/SPEC-437.md)

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0132** — Conferir backend/src/finance/modules/financial e as superfícies autorizadas. Usar a matriz de cobertura para selecionar as PB, MD e UX do caso. Isolar operações com especificação incompleta antes de programar.

- **financial** — Financial usa decimal exato e moeda explícita. Compare o saldo com as partidas por moeda e data de efeito. Reenvio da intenção não duplica efeitos. Preserve liquidações e separe projeções.
- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [FEATURE-32](../../features/FEATURE-32.md) · [COVERAGE](../../contracts/COVERAGE.md) · [REVIEW](../../features/REVIEW.md) · [ADR-039](../../adr/ADR-039.md) · [ADR-041](../../adr/ADR-041.md) · [ADR-047](../../adr/ADR-047.md) · [ADR-049](../../adr/ADR-049.md) · [ADR-050](../../adr/ADR-050.md) · [ADR-051](../../adr/ADR-051.md) · [ADR-052](../../adr/ADR-052.md) · [ADR-053](../../adr/ADR-053.md) · [ADR-054](../../adr/ADR-054.md) · [ADR-055](../../adr/ADR-055.md) · [ADR-087](../../adr/ADR-087.md) · [ADR-174](../../adr/ADR-174.md) · [ADR-175](../../adr/ADR-175.md) · [ADR-230](../../adr/ADR-230.md) · [ADR-258](../../adr/ADR-258.md) · [ADR-283](../../adr/ADR-283.md) · [ARQ-05-financial](../../architecture/ARQ-05-financial.md) · [ARQ-06-ai](../../architecture/ARQ-06-ai.md) · [FEATURE-11](../../features/FEATURE-11.md) · [FEATURE-24](../../features/FEATURE-24.md) · [FEATURE-29](../../features/FEATURE-29.md) · [07-criptoativos](../../data-model/07-criptoativos.md) · [08-cotacoes](../../data-model/08-cotacoes.md) · [10-carteira](../../contracts/10-carteira.md) · [11-movimentacoes](../../contracts/11-movimentacoes.md) · [23-cadastros](../../contracts/23-cadastros.md) · [25-arquivamento](../../contracts/25-arquivamento.md) · [31-cotacoes](../../contracts/31-cotacoes.md) · [37-alertas](../../contracts/37-alertas.md) · [38-abertura-cripto](../../contracts/38-abertura-cripto.md) · [14-criptoativos](../../ux/14-criptoativos.md) · [15-transferencia-cripto](../../ux/15-transferencia-cripto.md) · [26-consultas-cotacoes](../../ux/26-consultas-cotacoes.md) · [31-alertas-cripto](../../ux/31-alertas-cripto.md) · [36-cotacoes-manuais](../../ux/36-cotacoes-manuais.md) · [37-cadastro-cripto](../../ux/37-cadastro-cripto.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
