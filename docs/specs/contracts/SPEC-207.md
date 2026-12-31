# SPEC-207 — PB-07 · Confirmação de importações por lote

```yaml
{
  "id": "SPEC-207",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/contracts/07-importacoes.md",
    "docs/adr/ADR-160.md",
    "docs/adr/ADR-289.md",
    "docs/adr/ADR-290.md",
    "docs/adr/ADR-291.md",
    "docs/adr/ADR-292.md",
    "docs/features/FEATURE-17.md",
    "docs/contracts/01-gravacoes.md",
    "docs/contracts/03-paginacao.md",
    "docs/contracts/06-operacoes.md",
    "docs/ux/05-saldo-inicial.md",
    "docs/ux/06-revisao-importacao.md",
    "docs/contracts/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "contracts",
    "security"
  ],
  "tarefas": {
    "TASK-0207": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "PB-07"
  ],
  "requisitos": {
    "FR-001": "O cliente envia a referência da prévia, o escopo e a quantidade confirmada. O servidor mantém a composição exata.",
    "FR-002": "Verificar o limite da decisão PB-07."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Confirmação de importações por lote no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Vincular a confirmação ao conjunto exato de linhas, suas revisões, dependências e configuração de interpretação. Uma substituição de linha exige nova revisão mesmo quando a quantidade permanece igual. A prévia não produz lançamentos."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Alterar o arquivo após a prévia.",
      "esperado": "Não aplicar a revisão obsoleta."
    }
  }
}
```

## Objetivo e limites

Verificar Confirmação de importações por lote conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Vincular a confirmação ao conjunto exato de linhas, suas revisões, dependências e configuração de interpretação. Uma substituição de linha exige nova revisão mesmo quando a quantidade permanece igual. A prévia não produz lançamentos.

Chamadas unárias de ImportsService. O servidor deriva o usuário da sessão e revalida workspace, lote, contas e demais recursos. Campos obrigatórios salvo indicação contrária.

**Amostra de mensagens da referência**

- GetImportPreview · 1 · workspace_id e 2 · batch_id strings UUID, 3 · page PageRequest opcional, 4 · preview_version int64 obrigatório após a primeira página, 5 · primary_reason string opcional · Devolver ImportPreview. Usar a PB-03 sem misturar versões entre páginas.
- ImportPreview · 1 · version int64 positivo, 2 · eligible, 3 · inconsistent e 4 · blocked int64 não negativos, 5 · rows repeated ImportRow, 6 · page PageInfo, 7 · groups repeated ImportIssueGroup · Contagens exclusivas do escopo pendente. Mostrar separadamente os registros já efetivados no histórico do lote.
- ImportIssueGroup · 1 · primary_reason string, 2 · count int64 positivo · Um grupo por código principal presente na prévia.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0207** — Conferir contracts/proto, adaptador gRPC do domínio e clientes gerados com o mapa de cobertura. Testar o pedido válido, presença dos campos, erro e retomada na mesma versão.

- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [07-importacoes](../../contracts/07-importacoes.md) · [ADR-160](../../adr/ADR-160.md) · [ADR-289](../../adr/ADR-289.md) · [ADR-290](../../adr/ADR-290.md) · [ADR-291](../../adr/ADR-291.md) · [ADR-292](../../adr/ADR-292.md) · [FEATURE-17](../../features/FEATURE-17.md) · [01-gravacoes](../../contracts/01-gravacoes.md) · [03-paginacao](../../contracts/03-paginacao.md) · [06-operacoes](../../contracts/06-operacoes.md) · [05-saldo-inicial](../../ux/05-saldo-inicial.md) · [06-revisao-importacao](../../ux/06-revisao-importacao.md) · [REVIEW](../../contracts/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
