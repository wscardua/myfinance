# SPEC-303 — MD-03 · Papéis por escopo e sessões

```yaml
{
  "id": "SPEC-303",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/data-model/03-papeis-sessoes.md",
    "docs/adr/ADR-177.md",
    "docs/adr/ADR-192.md",
    "docs/adr/ADR-193.md",
    "docs/adr/ADR-194.md",
    "docs/adr/ADR-195.md",
    "docs/adr/ADR-196.md",
    "docs/adr/ADR-204.md",
    "docs/adr/ADR-219.md",
    "docs/adr/ADR-234.md",
    "docs/adr/ADR-345.md",
    "docs/architecture/ARQ-04-data.md",
    "docs/features/FEATURE-30.md",
    "docs/data-model/01-chaves.md",
    "docs/data-model/02-acesso.md",
    "docs/contracts/05-sessoes.md",
    "docs/data-model/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "database",
    "security"
  ],
  "tarefas": {
    "TASK-0303": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "MD-03"
  ],
  "requisitos": {
    "FR-001": "Atribuir um papel por vínculo vigente e, separadamente, no máximo um papel administrativo por usuário. Uma pessoa pode ter papéis diferentes em espaços distintos. O papel administrativo não libera conteúdo privado. Preservar a análise de feedback e o atendimento direto exclusivos do administrador geral. Manter o MFA como melhoria futura.",
    "FR-002": "Verificar o limite da decisão MD-03."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Papéis por escopo e sessões no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Campos obrigatórios salvo indicação contrária. Os catálogos são globais e distinguem os escopos platform e workspace. Aplicar as convenções da ARQ-04 e da MD-01."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Encerrar sessão mantendo vínculo ativo.",
      "esperado": "O vínculo não reativa a sessão."
    }
  }
}
```

## Objetivo e limites

Verificar Papéis por escopo e sessões conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Atribuir um papel por vínculo vigente e, separadamente, no máximo um papel administrativo por usuário. Uma pessoa pode ter papéis diferentes em espaços distintos. O papel administrativo não libera conteúdo privado. Preservar a análise de feedback e o atendimento direto exclusivos do administrador geral. Manter o MFA como melhoria futura.

Campos obrigatórios salvo indicação contrária. Os catálogos são globais e distinguem os escopos platform e workspace. Aplicar as convenções da ARQ-04 e da MD-01.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0303** — Verificar backend/migrations, modelos SQLAlchemy e repositórios do proprietário. Comparar restrições e índices no catálogo PostgreSQL antes e após a migração.

- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [03-papeis-sessoes](../../data-model/03-papeis-sessoes.md) · [ADR-177](../../adr/ADR-177.md) · [ADR-192](../../adr/ADR-192.md) · [ADR-193](../../adr/ADR-193.md) · [ADR-194](../../adr/ADR-194.md) · [ADR-195](../../adr/ADR-195.md) · [ADR-196](../../adr/ADR-196.md) · [ADR-204](../../adr/ADR-204.md) · [ADR-219](../../adr/ADR-219.md) · [ADR-234](../../adr/ADR-234.md) · [ADR-345](../../adr/ADR-345.md) · [ARQ-04-data](../../architecture/ARQ-04-data.md) · [FEATURE-30](../../features/FEATURE-30.md) · [01-chaves](../../data-model/01-chaves.md) · [02-acesso](../../data-model/02-acesso.md) · [05-sessoes](../../contracts/05-sessoes.md) · [REVIEW](../../data-model/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
