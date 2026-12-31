# SPEC-021 — ARQ-01 · Arquitetura da solução

```yaml
{
  "id": "SPEC-021",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/architecture/ARQ-01-solution.md",
    "docs/architecture/REVIEW.md",
    "docs/adr/ADR-386.md",
    "docs/adr/ADR-354.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "operations"
  ],
  "tarefas": {
    "TASK-0021": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ARQ-01"
  ],
  "requisitos": {
    "FR-001": "Manter oito domínios e clientes conectados."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Desconectar o desktop durante uma gravação.",
      "esperado": "Sem execução financeira local nem repetição automática como nova intenção."
    }
  }
}
```

## Objetivo e limites

Manter oito domínios e clientes conectados. A revisão conceitual não fixa os exemplos de estrutura nem autoriza provisionamento.

## Fluxo e invariantes

Conferir os pontos abaixo junto à revisão vigente.

- Arquitetura client-server.
- Funcionamento exclusivamente conectado ao servidor inicialmente.
- Clientes leves.
- Todas as regras de negócio no servidor.
- Toda a inteligência no servidor.
- Monólito modular Python.
- Workers independentes do processo principal.
- Arquitetura orientada a eventos.
- PostgreSQL compartilhado.
- Isolamento lógico por workspace.
- Amazon S3 em produção.
- Emulação de S3 local em desenvolvimento.
- IA desacoplada, extensível e independente de provedor.
- Fila persistente no PostgreSQL.
- Código-base único do backend.
- AWS como ambiente de produção.
- Amazon Bedrock como provedor suportado prioritário.
- BAAI/bge-m3 como referência para embeddings locais, condicionado ao benchmark da REV-09.

Decisões vinculadas · [SPEC-501](SPEC-501.md) · [SPEC-505](../operations/SPEC-505.md) · [SPEC-510](../intelligence/SPEC-510.md)

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0021** — Revisar dependências, fronteiras públicas e o cenário de regressão no primeiro componente afetado. Registrar divergências antes de alterar os contratos.

- **operations** — Usar apenas ambiente local, sem publicar. Registrar saída, falhas e recuperação sem segredos ou conteúdo privado. Encerrar os processos criados pelo ensaio.

Fontes · [ARQ-01-solution](../../architecture/ARQ-01-solution.md) · [REVIEW](../../architecture/REVIEW.md) · [ADR-386](../../adr/ADR-386.md) · [ADR-354](../../adr/ADR-354.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
