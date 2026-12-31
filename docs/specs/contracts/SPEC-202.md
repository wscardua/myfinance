# SPEC-202 — PB-02 · Conflitos de edição e releitura

```yaml
{
  "id": "SPEC-202",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/contracts/02-conflitos.md",
    "docs/adr/ADR-044.md",
    "docs/adr/ADR-260.md",
    "docs/adr/ADR-261.md",
    "docs/adr/ADR-262.md",
    "docs/adr/ADR-263.md",
    "docs/adr/ADR-264.md",
    "docs/architecture/ARQ-03-grpc.md",
    "docs/contracts/01-gravacoes.md",
    "docs/contracts/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "contracts",
    "security"
  ],
  "tarefas": {
    "TASK-0202": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "PB-02"
  ],
  "requisitos": {
    "FR-001": "Informar o conflito com um código comum e consultar o recurso pelo serviço de origem.",
    "FR-002": "Verificar o limite da decisão PB-02."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Conflitos de edição e releitura no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Retornar apenas o código de conflito e consultar os dados atuais pelo serviço de origem. Antes de comparar, distinguir conflito confirmado de resposta perdida. Se o resultado da gravação for incerto, aplicar a PB-01. Uma diferença de versão, por si só, não informa quem alterou o registro."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Alterar versão antes de salvar.",
      "esperado": "Conflito não revela o recurso sem nova autorização."
    }
  }
}
```

## Objetivo e limites

Verificar Conflitos de edição e releitura conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Retornar apenas o código de conflito e consultar os dados atuais pelo serviço de origem. Antes de comparar, distinguir conflito confirmado de resposta perdida. Se o resultado da gravação for incerto, aplicar a PB-01. Uma diferença de versão, por si só, não informa quem alterou o registro.

Usar chamadas unárias no serviço de lançamentos da ARQ-03. Os números abaixo pertencem a mensagens auxiliares distintas. O pedido de edição mantém a chave de idempotência da intenção e os dados próprios da operação.

**Amostra de mensagens da referência**

- EditPrecondition · 1 · expected_version · int64 positivo obrigatório. Versão da operação revisada pelo usuário.
- ConflictDetail · 1 · reason_code · string obrigatória com VERSION_CONFLICT no erro ABORTED. Excluir valores, descrições e cópias do pedido.
- GetExpenseRequest · 1 · workspace_id, 2 · operation_id · Duas strings UUID obrigatórias. Consultar apenas no workspace original.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0202** — Conferir contracts/proto, adaptador gRPC do domínio e clientes gerados com o mapa de cobertura. Testar o pedido válido, presença dos campos, erro e retomada na mesma versão.

- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [02-conflitos](../../contracts/02-conflitos.md) · [ADR-044](../../adr/ADR-044.md) · [ADR-260](../../adr/ADR-260.md) · [ADR-261](../../adr/ADR-261.md) · [ADR-262](../../adr/ADR-262.md) · [ADR-263](../../adr/ADR-263.md) · [ADR-264](../../adr/ADR-264.md) · [ARQ-03-grpc](../../architecture/ARQ-03-grpc.md) · [01-gravacoes](../../contracts/01-gravacoes.md) · [REVIEW](../../contracts/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
