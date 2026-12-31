# SPEC-022 — ARQ-02 · Arquitetura do backend

```yaml
{
  "id": "SPEC-022",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/architecture/ARQ-02-backend.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "operations"
  ],
  "tarefas": {
    "TASK-0022": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ARQ-02"
  ],
  "requisitos": {
    "FR-001": "Separar adaptadores, aplicação e domínio no mesmo monólito."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Trocar o adaptador de entrada e injetar falha antes do commit.",
      "esperado": "O caso de uso mantém as regras e a unidade de trabalho desfaz o efeito."
    }
  }
}
```

## Objetivo e limites

Separar adaptadores, aplicação e domínio no mesmo monólito. A revisão conceitual não fixa os exemplos de estrutura nem autoriza provisionamento.

## Fluxo e invariantes

Conferir os pontos abaixo junto à revisão vigente.

- Monorepo.
- DDD pragmático e arquitetura hexagonal.
- Oito domínios de negócio.
- Casos de uso centralizados.
- Injeção de dependências explícita.
- Repository e Unit of Work.
- Processos especializados do mesmo código-base.
- Padronização de erros gRPC.
- Configurações hierárquicas.
- Testes automatizados e avaliações de IA.
- Padronização do desenvolvimento Python.

Decisões vinculadas · [SPEC-501](SPEC-501.md) · [SPEC-510](../intelligence/SPEC-510.md)

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0022** — Revisar dependências, fronteiras públicas e o cenário de regressão no primeiro componente afetado. Registrar divergências antes de alterar os contratos.

- **operations** — Usar apenas ambiente local, sem publicar. Registrar saída, falhas e recuperação sem segredos ou conteúdo privado. Encerrar os processos criados pelo ensaio.

Fontes · [ARQ-02-backend](../../architecture/ARQ-02-backend.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
