# SPEC-117 — FEATURE-17 · IMPORTAÇÃO FINANCEIRA

```yaml
{
  "id": "SPEC-117",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "V0.4",
  "fontes": [
    "docs/features/FEATURE-17.md",
    "docs/contracts/COVERAGE.md",
    "docs/features/REVIEW.md",
    "docs/adr/ADR-024.md",
    "docs/adr/ADR-106.md",
    "docs/adr/ADR-107.md",
    "docs/adr/ADR-108.md",
    "docs/adr/ADR-125.md",
    "docs/adr/ADR-175.md",
    "docs/adr/ADR-178.md",
    "docs/adr/ADR-179.md",
    "docs/adr/ADR-180.md",
    "docs/adr/ADR-181.md",
    "docs/adr/ADR-285.md",
    "docs/adr/ADR-286.md",
    "docs/adr/ADR-287.md",
    "docs/adr/ADR-288.md",
    "docs/adr/ADR-289.md",
    "docs/adr/ADR-290.md",
    "docs/adr/ADR-291.md",
    "docs/adr/ADR-292.md",
    "docs/adr/ADR-293.md",
    "docs/contracts/07-importacoes.md",
    "docs/contracts/30-parcelamentos.md",
    "docs/ux/05-saldo-inicial.md",
    "docs/ux/06-revisao-importacao.md",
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
    "TASK-0117": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "FEATURE-17",
    "Q11"
  ],
  "requisitos": {
    "FR-001": "Revisar importação por linha.",
    "FR-002": "Q11 · Permitir reverter todo o lote quando todos os efeitos forem elegíveis ou selecionar operações independentes. Apresentar os impactos nos saldos por conta e moeda, os vínculos afetados, os impedimentos e o que permanecerá ativo. Exigir confirmação explícita da seleção. O servidor revalida acesso ao workspace e aos recursos, vínculos e períodos fechados na prévia e na execução. Se os impactos mudarem, atualizar a prévia e solicitar nova confirmação. Aplicar reversões vinculadas apenas aos efeitos do lote, preservar lançamentos preexistentes e identificar no histórico os itens revertidos e os que permaneceram ativos.",
    "FR-003": "Respeitar os limites de leitura e execução da funcionalidade."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Reenviar o mesmo arquivo já confirmado.",
      "esperado": "Nenhum novo fato sem intenção independente."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Conferir o caso da questão 11 do refinamento funcional.",
      "esperado": "Em um lote de 100 linhas, com 80 independentes, 15 conciliadas e 5 com outras dependências, selecionar 30 das independentes. Conferir 30 reversões e 70 linhas preservadas, incluindo as 20 que exigem revisão."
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

Delimitar importação financeira no catálogo. A entrega cobre o recorte do backlog vinculado.

## Fluxo e invariantes

Revisar importação por linha. Reenviar o mesmo arquivo já confirmado. Nenhum novo fato sem intenção independente.

**Especificações complementares** · [SPEC-207](../contracts/SPEC-207.md) · [SPEC-230](../contracts/SPEC-230.md) · [SPEC-405](../experience/SPEC-405.md) · [SPEC-406](../experience/SPEC-406.md)

### Pontos do catálogo para revisão

Conferir na fonte o alcance de cada item antes de detalhar novas operações.

- Arquivos OFX.
- CSV.
- XLSX.
- PDF conforme capacidade de extração.
- Identificação de layouts.
- Mapeamento de colunas.
- Identificação de conta e moeda.
- Reconhecimento de categorias e fornecedores existentes.
- Sugestão de novos cadastros quando necessário.
- Validação.
- Histórico de importações.
- Reversão controlada de lotes.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0117** — Conferir backend/src/finance/modules/financial e as superfícies autorizadas. Usar a matriz de cobertura para selecionar as PB, MD e UX do caso. Isolar operações com especificação incompleta antes de programar.

- **financial** — Financial usa decimal exato e moeda explícita. Compare o saldo com as partidas por moeda e data de efeito. Reenvio da intenção não duplica efeitos. Preserve liquidações e separe projeções.
- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [FEATURE-17](../../features/FEATURE-17.md) · [COVERAGE](../../contracts/COVERAGE.md) · [REVIEW](../../features/REVIEW.md) · [ADR-024](../../adr/ADR-024.md) · [ADR-106](../../adr/ADR-106.md) · [ADR-107](../../adr/ADR-107.md) · [ADR-108](../../adr/ADR-108.md) · [ADR-125](../../adr/ADR-125.md) · [ADR-175](../../adr/ADR-175.md) · [ADR-178](../../adr/ADR-178.md) · [ADR-179](../../adr/ADR-179.md) · [ADR-180](../../adr/ADR-180.md) · [ADR-181](../../adr/ADR-181.md) · [ADR-285](../../adr/ADR-285.md) · [ADR-286](../../adr/ADR-286.md) · [ADR-287](../../adr/ADR-287.md) · [ADR-288](../../adr/ADR-288.md) · [ADR-289](../../adr/ADR-289.md) · [ADR-290](../../adr/ADR-290.md) · [ADR-291](../../adr/ADR-291.md) · [ADR-292](../../adr/ADR-292.md) · [ADR-293](../../adr/ADR-293.md) · [07-importacoes](../../contracts/07-importacoes.md) · [30-parcelamentos](../../contracts/30-parcelamentos.md) · [05-saldo-inicial](../../ux/05-saldo-inicial.md) · [06-revisao-importacao](../../ux/06-revisao-importacao.md) · [PENDING](../../features/PENDING.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
