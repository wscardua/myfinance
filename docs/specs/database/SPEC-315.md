# SPEC-315 — MD-15 · Memórias da IA e suas fontes

```yaml
{
  "id": "SPEC-315",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/data-model/15-memorias.md",
    "docs/adr/ADR-046.md",
    "docs/adr/ADR-093.md",
    "docs/adr/ADR-095.md",
    "docs/adr/ADR-098.md",
    "docs/adr/ADR-099.md",
    "docs/adr/ADR-106.md",
    "docs/adr/ADR-108.md",
    "docs/architecture/ARQ-07-memory.md",
    "docs/data-model/01-chaves.md",
    "docs/contracts/36-aprendizado.md",
    "docs/ux/18-personalizacao.md",
    "docs/ux/40-memorias.md",
    "docs/data-model/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "database",
    "security"
  ],
  "tarefas": {
    "TASK-0315": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "MD-15"
  ],
  "requisitos": {
    "FR-001": "Registrar cada vínculo individualmente em memory_sources, com índices para consultar as fontes de uma memória e as memórias afetadas por uma fonte. Guardar apenas os identificadores e versões necessários à comprovação da origem. Consultar os dados pelo contrato do domínio responsável. Não copiar extratos, conversas ou documentos completos para a memória.",
    "FR-002": "Verificar o limite da decisão MD-15."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Memórias da IA e suas fontes no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "No schema intelligence, aplicar a MD-01 às referências locais. Exigir usuário e workspace nos registros de aprendizado financeiro. As preferências pessoais globais de apresentação ficam separadas e admitem exceções por workspace."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Revogar acesso à fonte de memória.",
      "esperado": "Memória dependente não é retornada."
    }
  }
}
```

## Objetivo e limites

Verificar Memórias da IA e suas fontes conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Registrar cada vínculo individualmente em memory_sources, com índices para consultar as fontes de uma memória e as memórias afetadas por uma fonte. Guardar apenas os identificadores e versões necessários à comprovação da origem. Consultar os dados pelo contrato do domínio responsável. Não copiar extratos, conversas ou documentos completos para a memória.

No schema intelligence, aplicar a MD-01 às referências locais. Exigir usuário e workspace nos registros de aprendizado financeiro. As preferências pessoais globais de apresentação ficam separadas e admitem exceções por workspace.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0315** — Verificar backend/migrations, modelos SQLAlchemy e repositórios do proprietário. Comparar restrições e índices no catálogo PostgreSQL antes e após a migração.

- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [15-memorias](../../data-model/15-memorias.md) · [ADR-046](../../adr/ADR-046.md) · [ADR-093](../../adr/ADR-093.md) · [ADR-095](../../adr/ADR-095.md) · [ADR-098](../../adr/ADR-098.md) · [ADR-099](../../adr/ADR-099.md) · [ADR-106](../../adr/ADR-106.md) · [ADR-108](../../adr/ADR-108.md) · [ARQ-07-memory](../../architecture/ARQ-07-memory.md) · [01-chaves](../../data-model/01-chaves.md) · [36-aprendizado](../../contracts/36-aprendizado.md) · [18-personalizacao](../../ux/18-personalizacao.md) · [40-memorias](../../ux/40-memorias.md) · [REVIEW](../../data-model/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
