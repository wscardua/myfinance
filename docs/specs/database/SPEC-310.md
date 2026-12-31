# SPEC-310 — MD-10 · Cartões, parcelas e revisões de faturas

```yaml
{
  "id": "SPEC-310",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/data-model/10-faturas.md",
    "docs/adr/ADR-024.md",
    "docs/adr/ADR-027.md",
    "docs/adr/ADR-028.md",
    "docs/adr/ADR-042.md",
    "docs/adr/ADR-044.md",
    "docs/features/FEATURE-09.md",
    "docs/data-model/09-compromissos.md",
    "docs/contracts/09-liquidacoes.md",
    "docs/contracts/12-antecipacao.md",
    "docs/contracts/25-arquivamento.md",
    "docs/contracts/30-parcelamentos.md",
    "docs/ux/09-fatura.md",
    "docs/ux/34-primeira-fatura.md",
    "docs/data-model/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "database",
    "security"
  ],
  "tarefas": {
    "TASK-0310": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "MD-10"
  ],
  "requisitos": {
    "FR-001": "Manter uma fatura por conta de crédito e ciclo. A cada mudança comprovada, registrar a composição completa em uma versão imutável, preservando as anteriores. Apenas uma versão pode estar vigente. Reimportar os mesmos dados não cria outra versão. Uma alteração de estimativa ou uma simulação não substitui a versão confirmada. Pagamentos e baixas seguem a MD-09, ligados ao compromisso da fatura, sem duplicá-lo a cada revisão.",
    "FR-002": "Verificar o limite da decisão MD-10."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Cartões, parcelas e revisões de faturas no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "No schema financial, aplicar chaves por workspace, precisão decimal e permissões por recurso. Entidades têm id UUID e workspace_id UUID obrigatórios. A tabela resume os campos principais."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Reprocessar compra já conciliada.",
      "esperado": "Não há segunda despesa na fatura."
    }
  }
}
```

## Objetivo e limites

Verificar Cartões, parcelas e revisões de faturas conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Manter uma fatura por conta de crédito e ciclo. A cada mudança comprovada, registrar a composição completa em uma versão imutável, preservando as anteriores. Apenas uma versão pode estar vigente. Reimportar os mesmos dados não cria outra versão. Uma alteração de estimativa ou uma simulação não substitui a versão confirmada. Pagamentos e baixas seguem a MD-09, ligados ao compromisso da fatura, sem duplicá-lo a cada revisão.

No schema financial, aplicar chaves por workspace, precisão decimal e permissões por recurso. Entidades têm id UUID e workspace_id UUID obrigatórios. A tabela resume os campos principais.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0310** — Verificar backend/migrations, modelos SQLAlchemy e repositórios do proprietário. Comparar restrições e índices no catálogo PostgreSQL antes e após a migração.

- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [10-faturas](../../data-model/10-faturas.md) · [ADR-024](../../adr/ADR-024.md) · [ADR-027](../../adr/ADR-027.md) · [ADR-028](../../adr/ADR-028.md) · [ADR-042](../../adr/ADR-042.md) · [ADR-044](../../adr/ADR-044.md) · [FEATURE-09](../../features/FEATURE-09.md) · [09-compromissos](../../data-model/09-compromissos.md) · [09-liquidacoes](../../contracts/09-liquidacoes.md) · [12-antecipacao](../../contracts/12-antecipacao.md) · [25-arquivamento](../../contracts/25-arquivamento.md) · [30-parcelamentos](../../contracts/30-parcelamentos.md) · [09-fatura](../../ux/09-fatura.md) · [34-primeira-fatura](../../ux/34-primeira-fatura.md) · [REVIEW](../../data-model/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
