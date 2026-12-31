# SPEC-304 — MD-04 · Integridade dos lançamentos financeiros

```yaml
{
  "id": "SPEC-304",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/data-model/04-lancamentos.md",
    "docs/adr/ADR-013.md",
    "docs/adr/ADR-015.md",
    "docs/adr/ADR-017.md",
    "docs/adr/ADR-024.md",
    "docs/adr/ADR-030.md",
    "docs/adr/ADR-037.md",
    "docs/adr/ADR-044.md",
    "docs/adr/ADR-055.md",
    "docs/architecture/ARQ-05-financial.md",
    "docs/data-model/01-chaves.md",
    "docs/data-model/05-contas.md",
    "docs/data-model/06-precisao.md",
    "docs/data-model/07-criptoativos.md",
    "docs/contracts/01-gravacoes.md",
    "docs/contracts/02-conflitos.md",
    "docs/contracts/06-operacoes.md",
    "docs/ux/33-devolucoes.md",
    "docs/data-model/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "database",
    "security"
  ],
  "tarefas": {
    "TASK-0304": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "MD-04"
  ],
  "requisitos": {
    "FR-001": "Financial calcula valores e valida a coerência econômica. O PostgreSQL verifica apenas a integridade do conjunto persistido. Uma diferença em qualquer moeda impede a confirmação de toda a transação, inclusive dos saldos atuais e das demais partidas vinculadas ao fato. Não compensar lançamentos distintos nem gerar ajustes automáticos.",
    "FR-002": "Verificar o limite da decisão MD-04."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Integridade dos lançamentos financeiros no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "No schema financial, cada tabela possui id UUID como chave primária e workspace_id UUID obrigatório. Aplicar a MD-01 a todas as referências internas. Os campos abaixo são obrigatórios salvo indicação contrária."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Confirmar lançamento com partidas desiguais.",
      "esperado": "Transação recusada sem saldo parcial."
    }
  }
}
```

## Objetivo e limites

Verificar Integridade dos lançamentos financeiros conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Financial calcula valores e valida a coerência econômica. O PostgreSQL verifica apenas a integridade do conjunto persistido. Uma diferença em qualquer moeda impede a confirmação de toda a transação, inclusive dos saldos atuais e das demais partidas vinculadas ao fato. Não compensar lançamentos distintos nem gerar ajustes automáticos.

No schema financial, cada tabela possui id UUID como chave primária e workspace_id UUID obrigatório. Aplicar a MD-01 a todas as referências internas. Os campos abaixo são obrigatórios salvo indicação contrária.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0304** — Verificar backend/migrations, modelos SQLAlchemy e repositórios do proprietário. Comparar restrições e índices no catálogo PostgreSQL antes e após a migração.

- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [04-lancamentos](../../data-model/04-lancamentos.md) · [ADR-013](../../adr/ADR-013.md) · [ADR-015](../../adr/ADR-015.md) · [ADR-017](../../adr/ADR-017.md) · [ADR-024](../../adr/ADR-024.md) · [ADR-030](../../adr/ADR-030.md) · [ADR-037](../../adr/ADR-037.md) · [ADR-044](../../adr/ADR-044.md) · [ADR-055](../../adr/ADR-055.md) · [ARQ-05-financial](../../architecture/ARQ-05-financial.md) · [01-chaves](../../data-model/01-chaves.md) · [05-contas](../../data-model/05-contas.md) · [06-precisao](../../data-model/06-precisao.md) · [07-criptoativos](../../data-model/07-criptoativos.md) · [01-gravacoes](../../contracts/01-gravacoes.md) · [02-conflitos](../../contracts/02-conflitos.md) · [06-operacoes](../../contracts/06-operacoes.md) · [33-devolucoes](../../ux/33-devolucoes.md) · [REVIEW](../../data-model/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
