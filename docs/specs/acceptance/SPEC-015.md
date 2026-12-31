# SPEC-015 — Revisão da entrega V0.5

```yaml
{
  "id": "SPEC-015",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "V0.5",
  "fontes": [
    "docs/roadmap/REVIEW.md",
    "docs/architecture/GAPS.md",
    "docs/features/FEATURE-19.md",
    "docs/features/FEATURE-28.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "operations"
  ],
  "tarefas": {
    "TASK-0015": "planejada"
  },
  "pendencias": [],
  "decisoes": [],
  "requisitos": {
    "FR-001": "V0.5 · Reprocessar por perfil, preservar correções humanas e citar a evidência autorizada. Revogar acesso impede recuperação posterior. Registrar benchmark do BGE-M3 antes de decidir seu uso.",
    "FR-002": "FEATURE-19 · Preservar revisão humana de comprovante.",
    "FR-003": "FEATURE-28 · Recuperar somente evidência autorizada.",
    "FR-004": "Não declarar aceite sem evidência."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Comparar os resultados reproduzíveis com o backlog da entrega.",
      "esperado": "Reprocessar por perfil, preservar correções humanas e citar a evidência autorizada. Revogar acesso impede recuperação posterior. Registrar benchmark do BGE-M3 antes de decidir seu uso."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Reprocessar campo corrigido com correspondência segura.",
      "esperado": "Correção permanece vigente e a nova extração fica distinguível."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Revogar o original antes de recuperar trecho.",
      "esperado": "Sem trecho, citação privada ou memória derivada no retorno."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Omitir um resultado obrigatório e repetir a revisão.",
      "esperado": "O relatório mantém a pendência identificada. Não liberar publicação."
    }
  }
}
```

## Objetivo e limites

Revisar o incremento V0.5 após a entrega anterior. O aceite documental não comprova o resultado funcional.

## Fluxo e invariantes

Conferir individualmente as funcionalidades e verificações transversais relacionadas.

[SPEC-119](../document/SPEC-119.md) · [SPEC-128](../document/SPEC-128.md) · [SPEC-063](SPEC-063.md) · [SPEC-064](SPEC-064.md) · [SPEC-065](SPEC-065.md) · [SPEC-071](SPEC-071.md)

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0015** — Consolidar os resultados por revisão de CT em relatório local. Separar bloqueios, observações de carga e decisões pendentes do proprietário.

- **operations** — Usar apenas ambiente local, sem publicar. Registrar saída, falhas e recuperação sem segredos ou conteúdo privado. Encerrar os processos criados pelo ensaio.

Fontes · [REVIEW](../../roadmap/REVIEW.md) · [GAPS](../../architecture/GAPS.md) · [FEATURE-19](../../features/FEATURE-19.md) · [FEATURE-28](../../features/FEATURE-28.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
