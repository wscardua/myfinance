# SPEC-318 — MD-18 · Filas e histórico de execução

```yaml
{
  "id": "SPEC-318",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/data-model/18-filas.md",
    "docs/adr/ADR-008.md",
    "docs/adr/ADR-009.md",
    "docs/adr/ADR-147.md",
    "docs/adr/ADR-148.md",
    "docs/adr/ADR-149.md",
    "docs/adr/ADR-152.md",
    "docs/adr/ADR-154.md",
    "docs/adr/ADR-156.md",
    "docs/adr/ADR-157.md",
    "docs/adr/ADR-165.md",
    "docs/adr/ADR-168.md",
    "docs/architecture/ARQ-04-data.md",
    "docs/architecture/ARQ-09-events.md",
    "docs/contracts/19-reconexao.md",
    "docs/contracts/37-alertas.md",
    "docs/ux/26-consultas-cotacoes.md",
    "docs/data-model/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "database",
    "security"
  ],
  "tarefas": {
    "TASK-0318": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "MD-18"
  ],
  "requisitos": {
    "FR-001": "Usar automation.jobs como tabela compartilhada, com fila lógica obrigatória para cada tarefa. Preservar a prioridade e os limites por fila, tipo de tarefa e workspace. Usar índices seletivos para separar o trabalho elegível do histórico concluído. Medir espera, concorrência e vazão com carga mista antes de decidir sobre particionamento ou separação física conforme L13.",
    "FR-002": "Verificar o limite da decisão MD-18."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Filas e histórico de execução no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Automation mantém os registros de execução. Aplicar chaves por workspace a tarefas privadas e escopo operacional explícito às rotinas administrativas. Revalidar permissões por recurso no servidor, inclusive antes de publicar resultados. Manter conteúdo privado e credenciais fora do histórico operacional."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Disputar a mesma reserva em dois workers.",
      "esperado": "Apenas o detentor vigente confirma o efeito."
    }
  }
}
```

## Objetivo e limites

Verificar Filas e histórico de execução conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Usar automation.jobs como tabela compartilhada, com fila lógica obrigatória para cada tarefa. Preservar a prioridade e os limites por fila, tipo de tarefa e workspace. Usar índices seletivos para separar o trabalho elegível do histórico concluído. Medir espera, concorrência e vazão com carga mista antes de decidir sobre particionamento ou separação física conforme L13.

Automation mantém os registros de execução. Aplicar chaves por workspace a tarefas privadas e escopo operacional explícito às rotinas administrativas. Revalidar permissões por recurso no servidor, inclusive antes de publicar resultados. Manter conteúdo privado e credenciais fora do histórico operacional.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0318** — Verificar backend/migrations, modelos SQLAlchemy e repositórios do proprietário. Comparar restrições e índices no catálogo PostgreSQL antes e após a migração.

- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [18-filas](../../data-model/18-filas.md) · [ADR-008](../../adr/ADR-008.md) · [ADR-009](../../adr/ADR-009.md) · [ADR-147](../../adr/ADR-147.md) · [ADR-148](../../adr/ADR-148.md) · [ADR-149](../../adr/ADR-149.md) · [ADR-152](../../adr/ADR-152.md) · [ADR-154](../../adr/ADR-154.md) · [ADR-156](../../adr/ADR-156.md) · [ADR-157](../../adr/ADR-157.md) · [ADR-165](../../adr/ADR-165.md) · [ADR-168](../../adr/ADR-168.md) · [ARQ-04-data](../../architecture/ARQ-04-data.md) · [ARQ-09-events](../../architecture/ARQ-09-events.md) · [19-reconexao](../../contracts/19-reconexao.md) · [37-alertas](../../contracts/37-alertas.md) · [26-consultas-cotacoes](../../ux/26-consultas-cotacoes.md) · [REVIEW](../../data-model/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
