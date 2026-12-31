# SPEC-317 — MD-17 · Indicadores e agregações do dashboard

```yaml
{
  "id": "SPEC-317",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/data-model/17-indicadores.md",
    "docs/adr/ADR-009.md",
    "docs/adr/ADR-023.md",
    "docs/architecture/ARQ-04-data.md",
    "docs/features/FEATURE-01.md",
    "docs/contracts/22-dashboard.md",
    "docs/ux/03-dashboard.md",
    "docs/ux/22-saude-financeira.md",
    "docs/data-model/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "database",
    "security"
  ],
  "tarefas": {
    "TASK-0317": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "MD-17"
  ],
  "requisitos": {
    "FR-001": "Persistir resumos diários reconstruíveis de receitas e despesas. Consultar diretamente a origem para detalhes e períodos sem cobertura válida. Começar com totais aditivos por dia, moeda e categoria, separados por recurso e por regime de caixa ou competência. Incluir despesas sem categoria em grupo próprio. Usar resumos apenas quando a composição puder ser autorizada integralmente e cada fato entrar uma única vez. Se houver permissões diferentes dentro de um grupo, consultar os fatos autorizados pelo contrato de Financial.",
    "FR-002": "Verificar o limite da decisão MD-17."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Indicadores e agregações do dashboard no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Analytics mantém as tabelas no schema analytics. Aplicar as chaves por workspace, a precisão decimal e as REV-03, REV-04, REV-07 e REV-08. Financial continua responsável pelos cálculos financeiros e Planning pelas projeções."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Remover acesso antes de consultar resumo.",
      "esperado": "Agregado não expõe recurso privado."
    }
  }
}
```

## Objetivo e limites

Verificar Indicadores e agregações do dashboard conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Persistir resumos diários reconstruíveis de receitas e despesas. Consultar diretamente a origem para detalhes e períodos sem cobertura válida. Começar com totais aditivos por dia, moeda e categoria, separados por recurso e por regime de caixa ou competência. Incluir despesas sem categoria em grupo próprio. Usar resumos apenas quando a composição puder ser autorizada integralmente e cada fato entrar uma única vez. Se houver permissões diferentes dentro de um grupo, consultar os fatos autorizados pelo contrato de Financial.

Analytics mantém as tabelas no schema analytics. Aplicar as chaves por workspace, a precisão decimal e as REV-03, REV-04, REV-07 e REV-08. Financial continua responsável pelos cálculos financeiros e Planning pelas projeções.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0317** — Verificar backend/migrations, modelos SQLAlchemy e repositórios do proprietário. Comparar restrições e índices no catálogo PostgreSQL antes e após a migração.

- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [17-indicadores](../../data-model/17-indicadores.md) · [ADR-009](../../adr/ADR-009.md) · [ADR-023](../../adr/ADR-023.md) · [ARQ-04-data](../../architecture/ARQ-04-data.md) · [FEATURE-01](../../features/FEATURE-01.md) · [22-dashboard](../../contracts/22-dashboard.md) · [03-dashboard](../../ux/03-dashboard.md) · [22-saude-financeira](../../ux/22-saude-financeira.md) · [REVIEW](../../data-model/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
