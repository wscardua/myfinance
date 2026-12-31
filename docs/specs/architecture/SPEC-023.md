# SPEC-023 — ARQ-03 · Comunicação e contratos gRPC

```yaml
{
  "id": "SPEC-023",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/architecture/ARQ-03-grpc.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "contracts"
  ],
  "tarefas": {
    "TASK-0023": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ARQ-03"
  ],
  "requisitos": {
    "FR-001": "Gerar contratos por domínio antes dos clientes."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Comparar tipos compartilhados em gRPC e gRPC-Web com campos ausentes.",
      "esperado": "Consumidores compatíveis preservam valores exatos e erros seguros."
    }
  }
}
```

## Objetivo e limites

Gerar contratos por domínio antes dos clientes. A revisão conceitual não fixa os exemplos de estrutura nem autoriza provisionamento.

## Fluxo e invariantes

Conferir os pontos abaixo junto à revisão vigente.

- gRPC como protocolo principal.
- Contract-first com Protobuf e Buf.
- Serviços gRPC organizados por domínio.
- Tipos financeiros compartilhados.
- Autenticação e autorização centralizadas.
- Idempotência e controle de concorrência.
- Streaming estruturado de IA.
- Upload e download documental via gRPC.
- Tarefas assíncronas persistentes.
- Canal de notificações em tempo real.
- Deadlines, reconexão e retries controlados.
- Versionamento e geração automática de clientes.
- gRPC-Web para administração web.

Decisões vinculadas · [SPEC-501](SPEC-501.md)

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0023** — Revisar dependências, fronteiras públicas e o cenário de regressão no primeiro componente afetado. Registrar divergências antes de alterar os contratos.

- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.

Fontes · [ARQ-03-grpc](../../architecture/ARQ-03-grpc.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
