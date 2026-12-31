# SPEC-312 — MD-12 · Orçamentos, projetos e metas

```yaml
{
  "id": "SPEC-312",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/data-model/12-planejamento.md",
    "docs/adr/ADR-040.md",
    "docs/adr/ADR-045.md",
    "docs/adr/ADR-188.md",
    "docs/features/FEATURE-12.md",
    "docs/features/FEATURE-14.md",
    "docs/features/FEATURE-15.md",
    "docs/contracts/32-rateios.md",
    "docs/contracts/33-reservas.md",
    "docs/ux/12-orcamento.md",
    "docs/ux/13-meta-projeto.md",
    "docs/ux/43-encerramento-projetos.md",
    "docs/ux/44-orcamentos-recorrentes.md",
    "docs/data-model/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "database",
    "security"
  ],
  "tarefas": {
    "TASK-0312": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "MD-12"
  ],
  "requisitos": {
    "FR-001": "Cada orçamento ou projeto conserva sua identidade, período e controle de acesso. Reutilizar a estrutura de itens e atribuições. Manter as metas independentes, com vínculo opcional ao projeto. Não compartilhar automaticamente informações entre os participantes de cada plano.",
    "FR-002": "Verificar o limite da decisão MD-12."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Orçamentos, projetos e metas no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Planning mantém as tabelas no schema planning. Exigir workspace_id UUID e aplicar as chaves compostas aos vínculos do espaço. Entidades com identidade própria têm id UUID como chave primária. Usar precisão decimal e preservar a moeda de cada valor."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Encerrar atividades com compromisso aberto.",
      "esperado": "Obrigação permanece no livro."
    }
  }
}
```

## Objetivo e limites

Verificar Orçamentos, projetos e metas conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Cada orçamento ou projeto conserva sua identidade, período e controle de acesso. Reutilizar a estrutura de itens e atribuições. Manter as metas independentes, com vínculo opcional ao projeto. Não compartilhar automaticamente informações entre os participantes de cada plano.

Planning mantém as tabelas no schema planning. Exigir workspace_id UUID e aplicar as chaves compostas aos vínculos do espaço. Entidades com identidade própria têm id UUID como chave primária. Usar precisão decimal e preservar a moeda de cada valor.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0312** — Verificar backend/migrations, modelos SQLAlchemy e repositórios do proprietário. Comparar restrições e índices no catálogo PostgreSQL antes e após a migração.

- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [12-planejamento](../../data-model/12-planejamento.md) · [ADR-040](../../adr/ADR-040.md) · [ADR-045](../../adr/ADR-045.md) · [ADR-188](../../adr/ADR-188.md) · [FEATURE-12](../../features/FEATURE-12.md) · [FEATURE-14](../../features/FEATURE-14.md) · [FEATURE-15](../../features/FEATURE-15.md) · [32-rateios](../../contracts/32-rateios.md) · [33-reservas](../../contracts/33-reservas.md) · [12-orcamento](../../ux/12-orcamento.md) · [13-meta-projeto](../../ux/13-meta-projeto.md) · [43-encerramento-projetos](../../ux/43-encerramento-projetos.md) · [44-orcamentos-recorrentes](../../ux/44-orcamentos-recorrentes.md) · [REVIEW](../../data-model/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
