# SPEC-320 — MD-20 · Configurações administrativas e cotas

```yaml
{
  "id": "SPEC-320",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/data-model/20-configuracoes.md",
    "docs/adr/ADR-060.md",
    "docs/architecture/ARQ-02-backend.md",
    "docs/features/FEATURE-31.md",
    "docs/data-model/16-consumo-ia.md",
    "docs/contracts/04-compatibilidade.md",
    "docs/contracts/39-ativacao.md",
    "docs/ux/26-consultas-cotacoes.md",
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
    "TASK-0320": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "MD-20"
  ],
  "requisitos": {
    "FR-001": "Compartilhar o mecanismo de publicação. Manter as regras de cada família nos respectivos contratos e os segredos fora das configurações, conforme a ARQ-02.",
    "FR-002": "Verificar o limite da decisão MD-20."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Configurações administrativas e cotas no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Ativar somente uma versão completa e compatível. Validar permissões, elegibilidade e versão vigente esperada no servidor. Trocar a vigência e registrar a auditoria na mesma transação. Uma reversão abre nova vigência de uma versão ainda elegível."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Reverter configuração ativa.",
      "esperado": "Recuperar a versão usada na execução anterior."
    }
  }
}
```

## Objetivo e limites

Verificar Configurações administrativas e cotas conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Compartilhar o mecanismo de publicação. Manter as regras de cada família nos respectivos contratos e os segredos fora das configurações, conforme a ARQ-02.

Ativar somente uma versão completa e compatível. Validar permissões, elegibilidade e versão vigente esperada no servidor. Trocar a vigência e registrar a auditoria na mesma transação. Uma reversão abre nova vigência de uma versão ainda elegível.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0320** — Verificar backend/migrations, modelos SQLAlchemy e repositórios do proprietário. Comparar restrições e índices no catálogo PostgreSQL antes e após a migração.

- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [20-configuracoes](../../data-model/20-configuracoes.md) · [ADR-060](../../adr/ADR-060.md) · [ARQ-02-backend](../../architecture/ARQ-02-backend.md) · [FEATURE-31](../../features/FEATURE-31.md) · [16-consumo-ia](../../data-model/16-consumo-ia.md) · [04-compatibilidade](../../contracts/04-compatibilidade.md) · [39-ativacao](../../contracts/39-ativacao.md) · [26-consultas-cotacoes](../../ux/26-consultas-cotacoes.md) · [30-cotas-ia](../../ux/30-cotas-ia.md) · [REVIEW](../../data-model/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
