# SPEC-104 — FEATURE-04 · TRANSFERÊNCIAS

```yaml
{
  "id": "SPEC-104",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "V0.2",
  "fontes": [
    "docs/features/FEATURE-04.md",
    "docs/contracts/COVERAGE.md",
    "docs/features/REVIEW.md",
    "docs/contracts/06-operacoes.md",
    "docs/contracts/28-transferencias.md",
    "docs/ux/33-devolucoes.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "financial",
    "database",
    "security"
  ],
  "tarefas": {
    "TASK-0104": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "FEATURE-04"
  ],
  "requisitos": {
    "FR-001": "Transferir entre contas próprias.",
    "FR-002": "Respeitar os limites de leitura e execução da funcionalidade."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Mover 500 com tarifa de 5 BRL.",
      "esperado": "Origem −505, destino +500, despesa 5, sem receita interna."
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

Delimitar transferências no catálogo. A entrega cobre o recorte do backlog vinculado.

## Fluxo e invariantes

Transferir entre contas próprias. Mover 500 com tarifa de 5 BRL. Origem −505, destino +500, despesa 5, sem receita interna.

**Especificações complementares** · [SPEC-206](../contracts/SPEC-206.md) · [SPEC-228](../contracts/SPEC-228.md) · [SPEC-433](../experience/SPEC-433.md)

### Pontos do catálogo para revisão

Conferir na fonte o alcance de cada item antes de detalhar novas operações.

- Transferências na mesma moeda.
- Transferências com conversão cambial.
- Registro de tarifas e impostos.
- Transferências previstas e realizadas.
- Estorno de transferências.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0104** — Conferir backend/src/finance/modules/financial e as superfícies autorizadas. Usar a matriz de cobertura para selecionar as PB, MD e UX do caso. Isolar operações com especificação incompleta antes de programar.

- **financial** — Financial usa decimal exato e moeda explícita. Compare o saldo com as partidas por moeda e data de efeito. Reenvio da intenção não duplica efeitos. Preserve liquidações e separe projeções.
- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [FEATURE-04](../../features/FEATURE-04.md) · [COVERAGE](../../contracts/COVERAGE.md) · [REVIEW](../../features/REVIEW.md) · [06-operacoes](../../contracts/06-operacoes.md) · [28-transferencias](../../contracts/28-transferencias.md) · [33-devolucoes](../../ux/33-devolucoes.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
