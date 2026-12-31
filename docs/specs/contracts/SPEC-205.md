# SPEC-205 — PB-05 · Sessões e abertura do workspace

```yaml
{
  "id": "SPEC-205",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/contracts/05-sessoes.md",
    "docs/adr/ADR-192.md",
    "docs/adr/ADR-193.md",
    "docs/adr/ADR-194.md",
    "docs/adr/ADR-214.md",
    "docs/adr/ADR-249.md",
    "docs/adr/ADR-251.md",
    "docs/adr/ADR-257.md",
    "docs/adr/ADR-267.md",
    "docs/architecture/ARQ-03-grpc.md",
    "docs/data-model/02-acesso.md",
    "docs/data-model/03-papeis-sessoes.md",
    "docs/data-model/19-auditoria.md",
    "docs/contracts/03-paginacao.md",
    "docs/contracts/04-compatibilidade.md",
    "docs/ux/27-exclusao-espacos.md",
    "docs/contracts/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [
    "REL-001",
    "REL-007"
  ],
  "extensoes": [
    "contracts",
    "security"
  ],
  "tarefas": {
    "TASK-0205": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "PB-05"
  ],
  "requisitos": {
    "FR-001": "Obter o vínculo, as seções permitidas e as capacidades em uma resposta de Identity.",
    "FR-002": "Verificar o limite da decisão PB-05."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Sessões e abertura do workspace no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Reunir vínculo, seções e capacidades em uma resposta de Identity. Usar GetWorkspaceContext na entrada, na troca de espaço e na reconexão. Reaproveitar a consulta de capacidades da PB-04 pelo contrato interno de Administration. Manter GetClientCapabilities para atualização independente. Carregar saldos, documentos e demais recursos somente pelos serviços responsáveis, com autorização própria conforme as REV-03 e REV-04."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Trocar para espaço revogado.",
      "esperado": "Nenhuma seção privada do contexto anterior permanece."
    }
  }
}
```

## Objetivo e limites

Verificar Sessões e abertura do workspace conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Reunir vínculo, seções e capacidades em uma resposta de Identity. Usar GetWorkspaceContext na entrada, na troca de espaço e na reconexão. Reaproveitar a consulta de capacidades da PB-04 pelo contrato interno de Administration. Manter GetClientCapabilities para atualização independente. Carregar saldos, documentos e demais recursos somente pelos serviços responsáveis, com autorização própria conforme as REV-03 e REV-04.

Autenticar pelos metadados da ARQ-03. Derivar usuário e sessão atual no servidor. Os números são locais a cada mensagem. Campos obrigatórios salvo indicação contrária.

**Amostra de mensagens da referência**

- ListSessions · Vazio · 1 · sessions, repeated SessionSummary das sessões ativas do próprio usuário.
- EndSession · 1 · session_id, string UUID de uma sessão própria · Vazia após encerramento. Permitir indicar a sessão atual.
- EndOtherSessions · 1 · idempotency_key, string da intenção · Vazia. Preservar a sessão solicitante. Uma repetição confirmada não encerra sessões abertas depois.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0205** — Conferir contracts/proto, adaptador gRPC do domínio e clientes gerados com o mapa de cobertura. Testar o pedido válido, presença dos campos, erro e retomada na mesma versão.

- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [05-sessoes](../../contracts/05-sessoes.md) · [ADR-192](../../adr/ADR-192.md) · [ADR-193](../../adr/ADR-193.md) · [ADR-194](../../adr/ADR-194.md) · [ADR-214](../../adr/ADR-214.md) · [ADR-249](../../adr/ADR-249.md) · [ADR-251](../../adr/ADR-251.md) · [ADR-257](../../adr/ADR-257.md) · [ADR-267](../../adr/ADR-267.md) · [ARQ-03-grpc](../../architecture/ARQ-03-grpc.md) · [02-acesso](../../data-model/02-acesso.md) · [03-papeis-sessoes](../../data-model/03-papeis-sessoes.md) · [19-auditoria](../../data-model/19-auditoria.md) · [03-paginacao](../../contracts/03-paginacao.md) · [04-compatibilidade](../../contracts/04-compatibilidade.md) · [27-exclusao-espacos](../../ux/27-exclusao-espacos.md) · [REVIEW](../../contracts/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
