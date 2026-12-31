# SPEC-201 — PB-01 · Consulta de gravações após perda de conexão

```yaml
{
  "id": "SPEC-201",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/contracts/01-gravacoes.md",
    "docs/adr/ADR-044.md",
    "docs/adr/ADR-251.md",
    "docs/adr/ADR-252.md",
    "docs/adr/ADR-253.md",
    "docs/adr/ADR-256.md",
    "docs/data-model/01-chaves.md",
    "docs/data-model/04-lancamentos.md",
    "docs/data-model/05-contas.md",
    "docs/contracts/06-operacoes.md",
    "docs/contracts/17-configuracao.md",
    "docs/contracts/23-cadastros.md",
    "docs/contracts/35-propostas.md",
    "docs/contracts/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [
    "REL-004",
    "REL-010"
  ],
  "extensoes": [
    "contracts",
    "security"
  ],
  "tarefas": {
    "TASK-0201": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "PB-01"
  ],
  "requisitos": {
    "FR-001": "Cada serviço que aceita gravações recuperáveis expõe a mesma consulta de leitura.",
    "FR-002": "Verificar o limite da decisão PB-01."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Consulta de gravações após perda de conexão no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Começar pelo salvamento de uma despesa. O desktop identifica o serviço pela operação original. A consulta usa uma chamada unária e não exige armazenar o formulário para reenvio."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Consultar intenção sem confirmação.",
      "esperado": "UNKNOWN não autoriza nova escrita."
    }
  }
}
```

## Objetivo e limites

Verificar Consulta de gravações após perda de conexão conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Começar pelo salvamento de uma despesa. O desktop identifica o serviço pela operação original. A consulta usa uma chamada unária e não exige armazenar o formulário para reenvio.

Exemplo de RPC em TransactionsService, com nome provisório GetWriteOutcome. Tipos comuns em finance.common.v1. Os números são locais a cada mensagem.

**Amostra de mensagens da referência**

- GetWriteOutcomeRequest · 1 · workspace_id · string obrigatória · UUID do workspace de origem, mesmo se a tela atual mudou.
- GetWriteOutcomeRequest · 2 · operation · string obrigatória · Identificador estável de operação aceito pelo serviço. Recusar valores desconhecidos.
- GetWriteOutcomeRequest · 3 · idempotency_key · string obrigatória · Mesma chave do envio original. O identificador de rastreamento da consulta é independente.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0201** — Conferir contracts/proto, adaptador gRPC do domínio e clientes gerados com o mapa de cobertura. Testar o pedido válido, presença dos campos, erro e retomada na mesma versão.

- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [01-gravacoes](../../contracts/01-gravacoes.md) · [ADR-044](../../adr/ADR-044.md) · [ADR-251](../../adr/ADR-251.md) · [ADR-252](../../adr/ADR-252.md) · [ADR-253](../../adr/ADR-253.md) · [ADR-256](../../adr/ADR-256.md) · [01-chaves](../../data-model/01-chaves.md) · [04-lancamentos](../../data-model/04-lancamentos.md) · [05-contas](../../data-model/05-contas.md) · [06-operacoes](../../contracts/06-operacoes.md) · [17-configuracao](../../contracts/17-configuracao.md) · [23-cadastros](../../contracts/23-cadastros.md) · [35-propostas](../../contracts/35-propostas.md) · [REVIEW](../../contracts/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
