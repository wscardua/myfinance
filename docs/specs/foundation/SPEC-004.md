# SPEC-004 — Integração da fundação à CI local

```yaml
{
  "id": "SPEC-004",
  "versao": "0.1.0",
  "estado": "revisao",
  "entrega": "V0.1",
  "fontes": [
    "docs/architecture/ARQ-12-operations.md",
    "docs/adr/ADR-387.md",
    "docs/development/INDEX.md",
    "docs/architecture/REVIEW.md",
    "ci/README.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "operations"
  ],
  "tarefas": {
    "TASK-0004": "planejada"
  },
  "pendencias": [],
  "decisoes": [],
  "requisitos": {
    "FR-001": "Propagar resultado dos testes.",
    "FR-002": "Falhar sem pré-requisito.",
    "FR-003": "Proteger a publicação."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Executar os alvos em checkout limpo da fundação completa.",
      "esperado": "Ambos exercitam código real e terminam com sucesso somente com testes e migrações aprovados."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Remover a configuração do PostgreSQL de testes e repetir em cópia temporária.",
      "esperado": "test-migrations e validação retornam erro, sem tentar outro banco."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Executar o simulador com erro de migração.",
      "esperado": "Publicação real não ocorre e o cenário de falha é detectado."
    }
  }
}
```

## Objetivo e limites

Integrar SPEC-001 a 003 aos testes reais exigidos ao criar backend ou contracts. Publicação permanece desabilitada.

## Fluxo e invariantes

Incluir ci/application.mk junto ao primeiro componente. test instala dependências travadas e verifica Python e contratos. test-migrations exige banco descartável e as migrações da SPEC-003. Enquanto faltar uma parte, explicitar a falha.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

Integra [SPEC-001](SPEC-001.md) e [SPEC-002](SPEC-002.md) e [SPEC-003](SPEC-003.md).

**TASK-0004** — Rodar make -f ci/application.mk test test-migrations, bash ci/validate.sh e actionlint .github/workflows/*.yml. Conservar os testes do simulador de release e os bloqueios de produção.

- **operations** — Usar apenas ambiente local, sem publicar. Registrar saída, falhas e recuperação sem segredos ou conteúdo privado. Encerrar os processos criados pelo ensaio.

Fontes · [ARQ-12-operations](../../architecture/ARQ-12-operations.md) · [ADR-387](../../adr/ADR-387.md) · [INDEX](../../development/INDEX.md) · [REVIEW](../../architecture/REVIEW.md) · [README](../../../ci/README.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
