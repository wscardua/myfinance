# SPEC-214 — PB-14 · Retomada do envio de documentos

```yaml
{
  "id": "SPEC-214",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/contracts/14-envios.md",
    "docs/adr/ADR-130.md",
    "docs/adr/ADR-131.md",
    "docs/adr/ADR-194.md",
    "docs/architecture/ARQ-03-grpc.md",
    "docs/architecture/ARQ-08-documents.md",
    "docs/contracts/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "contracts",
    "security"
  ],
  "tarefas": {
    "TASK-0214": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "PB-14"
  ],
  "requisitos": {
    "FR-001": "Consultar o intervalo contínuo já armazenado e enviar somente o restante do mesmo arquivo.",
    "FR-002": "Verificar o limite da decisão PB-14."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Retomada do envio de documentos no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Manter uma referência temporária por envio. O servidor informa em next_offset a quantidade de bytes consecutivos confirmados, que corresponde à posição inicial do próximo bloco. Revalidar a identidade, o workspace e o destino em cada retomada. O identificador do envio não concede acesso ao arquivo."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Interromper envio durante um bloco.",
      "esperado": "Retomar a partir do intervalo confirmado."
    }
  }
}
```

## Objetivo e limites

Verificar Retomada do envio de documentos conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Manter uma referência temporária por envio. O servidor informa em next_offset a quantidade de bytes consecutivos confirmados, que corresponde à posição inicial do próximo bloco. Revalidar a identidade, o workspace e o destino em cada retomada. O identificador do envio não concede acesso ao arquivo.

Usar chamadas unárias, exceto UploadDocument, que recebe um fluxo de blocos do cliente. Campos obrigatórios salvo indicação contrária.

**Amostra de mensagens da referência**

- BeginUpload · 1 · workspace_id string UUID, 2 · idempotency_key string, 3 · size_bytes int64 positivo, 4 · file_digest bytes, 5 · document_id string UUID opcional · Criar ou recuperar a intenção autorizada. Vincular tamanho, identidade binária e destino. Para nova versão, exigir autorização sobre o cadastro. Retornar UploadStatus.
- UploadDocument · Cada bloco contém 1 · upload_id string UUID, 2 · offset int64 não negativo, 3 · data bytes, 4 · block_digest bytes · Uma transferência por fluxo. Validar limite, posição e integridade antes de confirmar armazenamento. Retornar UploadStatus ao encerrar o fluxo.
- GetUploadStatus · 1 · workspace_id e 2 · upload_id strings UUID · Consultar sem gravar conteúdo. Após desconexão, usar o progresso confirmado pelo servidor.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0214** — Conferir contracts/proto, adaptador gRPC do domínio e clientes gerados com o mapa de cobertura. Testar o pedido válido, presença dos campos, erro e retomada na mesma versão.

- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [14-envios](../../contracts/14-envios.md) · [ADR-130](../../adr/ADR-130.md) · [ADR-131](../../adr/ADR-131.md) · [ADR-194](../../adr/ADR-194.md) · [ARQ-03-grpc](../../architecture/ARQ-03-grpc.md) · [ARQ-08-documents](../../architecture/ARQ-08-documents.md) · [REVIEW](../../contracts/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
