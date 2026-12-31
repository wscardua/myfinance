# SPEC-215 — PB-15 · Busca, trechos e abertura de documentos

```yaml
{
  "id": "SPEC-215",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/contracts/15-consulta-documental.md",
    "docs/adr/ADR-114.md",
    "docs/adr/ADR-131.md",
    "docs/adr/ADR-133.md",
    "docs/adr/ADR-134.md",
    "docs/adr/ADR-194.md",
    "docs/adr/ADR-271.md",
    "docs/architecture/ARQ-03-grpc.md",
    "docs/architecture/ARQ-08-documents.md",
    "docs/features/FEATURE-28.md",
    "docs/data-model/13-metadados.md",
    "docs/data-model/14-geracoes.md",
    "docs/contracts/03-paginacao.md",
    "docs/contracts/34-revisao-documental.md",
    "docs/ux/16-comprovantes.md",
    "docs/contracts/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "contracts",
    "security"
  ],
  "tarefas": {
    "TASK-0215": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "PB-15"
  ],
  "requisitos": {
    "FR-001": "Exibir os dados mínimos permitidos e buscar o trecho quando o usuário selecionar a opção de prévia.",
    "FR-002": "Verificar o limite da decisão PB-15."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Busca, trechos e abertura de documentos no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Carregar o trecho somente quando o usuário solicitar a prévia na busca manual. Separar a lista, a leitura do trecho e a abertura do original. A lista pode indicar tipo, versão e página quando disponíveis. Aplicar a ocultação da interface também a nomes, miniaturas, trechos e anúncios acessíveis. Não pré-carregar texto em segundo plano."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Revogar acesso antes de abrir a citação.",
      "esperado": "Trecho protegido não retorna."
    }
  }
}
```

## Objetivo e limites

Verificar Busca, trechos e abertura de documentos conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Carregar o trecho somente quando o usuário solicitar a prévia na busca manual. Separar a lista, a leitura do trecho e a abertura do original. A lista pode indicar tipo, versão e página quando disponíveis. Aplicar a ocultação da interface também a nomes, miniaturas, trechos e anúncios acessíveis. Não pré-carregar texto em segundo plano.

Chamadas de Documents conforme a ARQ-03. Campos obrigatórios salvo indicação contrária. Derivar a identidade da sessão e conferir o workspace, o cadastro e a versão no servidor.

**Amostra de mensagens da referência**

- SearchDocuments · 1 · workspace_id string UUID, 2 · query string, 3 · type_ids repeated string UUID, 4 · page PageRequest opcional, 5 · version_id string UUID opcional · Retornar 1 · hits repeated DocumentHit e 2 · page PageInfo. Aplicar a PB-03 apenas aos resultados autorizados.
- DocumentHit · 1 · document_id e 2 · version_id strings UUID, 3 · type_id string UUID opcional, 4 · page_number int32 positivo opcional, 5 · excerpt_ref string opcional, 6 · provisional bool · Referência opaca quando houver trecho. Omitir conteúdo extraído e referências físicas de armazenamento.
- GetDocumentExcerpt · 1 · workspace_id, 2 · document_id e 3 · version_id strings UUID, 4 · excerpt_ref string · Devolver 1 · text string e 2 · pages repeated int32. Limitar o texto ao trecho autorizado e identificar as páginas conhecidas.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0215** — Conferir contracts/proto, adaptador gRPC do domínio e clientes gerados com o mapa de cobertura. Testar o pedido válido, presença dos campos, erro e retomada na mesma versão.

- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [15-consulta-documental](../../contracts/15-consulta-documental.md) · [ADR-114](../../adr/ADR-114.md) · [ADR-131](../../adr/ADR-131.md) · [ADR-133](../../adr/ADR-133.md) · [ADR-134](../../adr/ADR-134.md) · [ADR-194](../../adr/ADR-194.md) · [ADR-271](../../adr/ADR-271.md) · [ARQ-03-grpc](../../architecture/ARQ-03-grpc.md) · [ARQ-08-documents](../../architecture/ARQ-08-documents.md) · [FEATURE-28](../../features/FEATURE-28.md) · [13-metadados](../../data-model/13-metadados.md) · [14-geracoes](../../data-model/14-geracoes.md) · [03-paginacao](../../contracts/03-paginacao.md) · [34-revisao-documental](../../contracts/34-revisao-documental.md) · [16-comprovantes](../../ux/16-comprovantes.md) · [REVIEW](../../contracts/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
