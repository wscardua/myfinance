# SPEC-316 — MD-16 · Consumo e saldo das cotas de IA

```yaml
{
  "id": "SPEC-316",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/data-model/16-consumo-ia.md",
    "docs/adr/ADR-061.md",
    "docs/adr/ADR-062.md",
    "docs/adr/ADR-063.md",
    "docs/contracts/39-ativacao.md",
    "docs/ux/30-cotas-ia.md",
    "docs/data-model/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "database",
    "security"
  ],
  "tarefas": {
    "TASK-0316": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "MD-16"
  ],
  "requisitos": {
    "FR-001": "Atualizar os totais de cada cota diária e mensal na mesma transação dos registros da tentativa. Manter o histórico por tentativa como fonte de conferência e reconstrução. Calcular o disponível subtraindo do limite o consumo confirmado e as reservas pendentes. Uma tentativa afeta todos os limites aplicáveis, mas seu custo entra apenas uma vez no relatório de gastos.",
    "FR-002": "Verificar o limite da decisão MD-16."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Consumo e saldo das cotas de IA no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Administration mantém as políticas de cotas. Intelligence registra tentativas e controla o consumo pelos contratos públicos. Aplicar as chaves por workspace ao uso privado e a precisão decimal aos custos, preservando a moeda. Separar o escopo operacional das avaliações. Não registrar conteúdo de conversas, documentos ou credenciais nessa trilha."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Repetir conciliação de uma tentativa.",
      "esperado": "Consumo não é lançado em duplicidade."
    }
  }
}
```

## Objetivo e limites

Verificar Consumo e saldo das cotas de IA conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Atualizar os totais de cada cota diária e mensal na mesma transação dos registros da tentativa. Manter o histórico por tentativa como fonte de conferência e reconstrução. Calcular o disponível subtraindo do limite o consumo confirmado e as reservas pendentes. Uma tentativa afeta todos os limites aplicáveis, mas seu custo entra apenas uma vez no relatório de gastos.

Administration mantém as políticas de cotas. Intelligence registra tentativas e controla o consumo pelos contratos públicos. Aplicar as chaves por workspace ao uso privado e a precisão decimal aos custos, preservando a moeda. Separar o escopo operacional das avaliações. Não registrar conteúdo de conversas, documentos ou credenciais nessa trilha.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0316** — Verificar backend/migrations, modelos SQLAlchemy e repositórios do proprietário. Comparar restrições e índices no catálogo PostgreSQL antes e após a migração.

- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [16-consumo-ia](../../data-model/16-consumo-ia.md) · [ADR-061](../../adr/ADR-061.md) · [ADR-062](../../adr/ADR-062.md) · [ADR-063](../../adr/ADR-063.md) · [39-ativacao](../../contracts/39-ativacao.md) · [30-cotas-ia](../../ux/30-cotas-ia.md) · [REVIEW](../../data-model/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
