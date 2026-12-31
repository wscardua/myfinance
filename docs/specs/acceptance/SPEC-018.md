# SPEC-018 — Revisão da entrega V0.8

```yaml
{
  "id": "SPEC-018",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "V0.8",
  "fontes": [
    "docs/roadmap/REVIEW.md",
    "docs/architecture/GAPS.md",
    "docs/features/FEATURE-23.md",
    "docs/features/FEATURE-24.md",
    "docs/features/FEATURE-27.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "operations"
  ],
  "tarefas": {
    "TASK-0018": "planejada"
  },
  "pendencias": [],
  "decisoes": [],
  "requisitos": {
    "FR-001": "V0.8 · Distinguir histórico insuficiente de valor zero. Documentar condições de disparo e cancelamento. Revogar acesso antes da entrega impede o envio.",
    "FR-002": "FEATURE-23 · Entregar resumo somente por opção pessoal.",
    "FR-003": "FEATURE-24 · Revalidar a condição antes do aviso.",
    "FR-004": "FEATURE-27 · Calcular nota somente com cobertura elegível.",
    "FR-005": "Não declarar aceite sem evidência."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Comparar os resultados reproduzíveis com o backlog da entrega.",
      "esperado": "Distinguir histórico insuficiente de valor zero. Documentar condições de disparo e cancelamento. Revogar acesso antes da entrega impede o envio."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Desativar resumo antes do próximo ciclo.",
      "esperado": "Nenhum novo resumo automático do ciclo."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Revogar acesso entre agendamento e entrega.",
      "esperado": "Não há aviso com dados restritos."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Fornecer 80% do peso mas omitir dimensão obrigatória.",
      "esperado": "Sem índice geral artificial."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Omitir um resultado obrigatório e repetir a revisão.",
      "esperado": "O relatório mantém a pendência identificada. Não liberar publicação."
    }
  }
}
```

## Objetivo e limites

Revisar o incremento V0.8 após a entrega anterior. O aceite documental não comprova o resultado funcional.

## Fluxo e invariantes

Conferir individualmente as funcionalidades e verificações transversais relacionadas.

[SPEC-123](../analytics/SPEC-123.md) · [SPEC-124](../automation/SPEC-124.md) · [SPEC-127](../analytics/SPEC-127.md) · [SPEC-063](SPEC-063.md) · [SPEC-067](SPEC-067.md) · [SPEC-072](SPEC-072.md)

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0018** — Consolidar os resultados por revisão de CT em relatório local. Separar bloqueios, observações de carga e decisões pendentes do proprietário.

- **operations** — Usar apenas ambiente local, sem publicar. Registrar saída, falhas e recuperação sem segredos ou conteúdo privado. Encerrar os processos criados pelo ensaio.

Fontes · [REVIEW](../../roadmap/REVIEW.md) · [GAPS](../../architecture/GAPS.md) · [FEATURE-23](../../features/FEATURE-23.md) · [FEATURE-24](../../features/FEATURE-24.md) · [FEATURE-27](../../features/FEATURE-27.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
