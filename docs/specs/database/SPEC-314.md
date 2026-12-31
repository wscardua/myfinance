# SPEC-314 — MD-14 · Trechos e vetores entre gerações de busca

```yaml
{
  "id": "SPEC-314",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/data-model/14-geracoes.md",
    "docs/adr/ADR-084.md",
    "docs/adr/ADR-117.md",
    "docs/adr/ADR-120.md",
    "docs/adr/ADR-121.md",
    "docs/adr/ADR-131.md",
    "docs/architecture/ARQ-04-data.md",
    "docs/architecture/ARQ-08-documents.md",
    "docs/contracts/15-consulta-documental.md",
    "docs/data-model/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "database",
    "security"
  ],
  "tarefas": {
    "TASK-0314": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "MD-14"
  ],
  "requisitos": {
    "FR-001": "Cada geração referencia os trechos e vetores imutáveis que utiliza, sem copiar resultados compatíveis já armazenados. Limitar o reaproveitamento ao mesmo workspace, cadastro e versão documental. Duas cópias independentes de um original idêntico preservam resultados e permissões próprios. Validar conteúdo, localização de origem, dependências, processamento e configuração efetiva conforme o ADR-084. A igualdade do texto, por si só, não basta.",
    "FR-002": "Verificar o limite da decisão MD-14."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Trechos e vetores entre gerações de busca no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Documents mantém as tabelas no schema documents. Exigir workspace_id UUID e referências compostas que preservem o documento e sua versão. Manter a origem das extrações e correções e as versões dos perfis por tipo."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Falhar ao construir geração nova.",
      "esperado": "Geração válida continua recuperável."
    }
  }
}
```

## Objetivo e limites

Verificar Trechos e vetores entre gerações de busca conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Cada geração referencia os trechos e vetores imutáveis que utiliza, sem copiar resultados compatíveis já armazenados. Limitar o reaproveitamento ao mesmo workspace, cadastro e versão documental. Duas cópias independentes de um original idêntico preservam resultados e permissões próprios. Validar conteúdo, localização de origem, dependências, processamento e configuração efetiva conforme o ADR-084. A igualdade do texto, por si só, não basta.

Documents mantém as tabelas no schema documents. Exigir workspace_id UUID e referências compostas que preservem o documento e sua versão. Manter a origem das extrações e correções e as versões dos perfis por tipo.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0314** — Verificar backend/migrations, modelos SQLAlchemy e repositórios do proprietário. Comparar restrições e índices no catálogo PostgreSQL antes e após a migração.

- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [14-geracoes](../../data-model/14-geracoes.md) · [ADR-084](../../adr/ADR-084.md) · [ADR-117](../../adr/ADR-117.md) · [ADR-120](../../adr/ADR-120.md) · [ADR-121](../../adr/ADR-121.md) · [ADR-131](../../adr/ADR-131.md) · [ARQ-04-data](../../architecture/ARQ-04-data.md) · [ARQ-08-documents](../../architecture/ARQ-08-documents.md) · [15-consulta-documental](../../contracts/15-consulta-documental.md) · [REVIEW](../../data-model/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
