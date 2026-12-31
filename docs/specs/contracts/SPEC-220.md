# SPEC-220 — PB-20 · Protocolos de suporte e sugestões

```yaml
{
  "id": "SPEC-220",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/contracts/20-solicitacoes.md",
    "docs/adr/ADR-234.md",
    "docs/adr/ADR-235.md",
    "docs/adr/ADR-310.md",
    "docs/adr/ADR-319.md",
    "docs/adr/ADR-325.md",
    "docs/adr/ADR-326.md",
    "docs/adr/ADR-327.md",
    "docs/adr/ADR-329.md",
    "docs/adr/ADR-334.md",
    "docs/adr/ADR-345.md",
    "docs/contracts/01-gravacoes.md",
    "docs/contracts/03-paginacao.md",
    "docs/ux/01-area-de-trabalho.md",
    "docs/ux/19-suporte.md",
    "docs/contracts/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [
    "REL-011",
    "REL-012",
    "REL-013",
    "REL-014",
    "REL-015",
    "REL-016"
  ],
  "extensoes": [
    "contracts",
    "security"
  ],
  "tarefas": {
    "TASK-0220": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "PB-20"
  ],
  "requisitos": {
    "FR-001": "Compartilhar protocolo, autoria, tipo e datas. Manter os detalhes e ações próprios de cada canal.",
    "FR-002": "Verificar o limite da decisão PB-20."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Protocolos de suporte e sugestões no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Compartilhar protocolo, autoria, tipo e datas. Manter uma lista pessoal e duas filas administrativas. No suporte, o administrador geral abre o chamado e responde diretamente. Na fila de sugestões, registra a avaliação e comunica a evolução ao autor. Nenhum dos canais concede acesso ao workspace ou ao painel de feedback."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Consultar chamado de outro autor sem função administrativa.",
      "esperado": "Nem texto nem notas são revelados."
    }
  }
}
```

## Objetivo e limites

Verificar Protocolos de suporte e sugestões conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Compartilhar protocolo, autoria, tipo e datas. Manter uma lista pessoal e duas filas administrativas. No suporte, o administrador geral abre o chamado e responde diretamente. Na fila de sugestões, registra a avaliação e comunica a evolução ao autor. Nenhum dos canais concede acesso ao workspace ou ao painel de feedback.

Chamadas unárias em Administration. Derivar o usuário da sessão. Permitir suporte sem workspace ativo. Não anexar automaticamente documentos, conversas, avaliações ou dados financeiros. Campos obrigatórios salvo indicação contrária.

**Amostra de mensagens da referência**

- OpenSupportTicket · 1 · intent_key string, 2 · subject string, 3 · description string, 4 · category e 5 · impact enums opcionais · Criar um chamado e retornar o protocolo.
- SubmitSuggestion · 1 · intent_key string, 2 · title string, 3 · description string · Criar uma sugestão com protocolo próprio.
- ListMyRequests · 1 · query string opcional, 2 · kind enum opcional, 3 · states repeated string, 4 · period intervalo opcional, 5 · date_basis enum opcional, 6 · unread_only bool, 7 · page PageRequest opcional · Retornar 1 · items repeated RequestSummary e 2 · page PageInfo. Aplicar os filtros autorizados e a paginação estável.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0220** — Conferir contracts/proto, adaptador gRPC do domínio e clientes gerados com o mapa de cobertura. Testar o pedido válido, presença dos campos, erro e retomada na mesma versão.

- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [20-solicitacoes](../../contracts/20-solicitacoes.md) · [ADR-234](../../adr/ADR-234.md) · [ADR-235](../../adr/ADR-235.md) · [ADR-310](../../adr/ADR-310.md) · [ADR-319](../../adr/ADR-319.md) · [ADR-325](../../adr/ADR-325.md) · [ADR-326](../../adr/ADR-326.md) · [ADR-327](../../adr/ADR-327.md) · [ADR-329](../../adr/ADR-329.md) · [ADR-334](../../adr/ADR-334.md) · [ADR-345](../../adr/ADR-345.md) · [01-gravacoes](../../contracts/01-gravacoes.md) · [03-paginacao](../../contracts/03-paginacao.md) · [01-area-de-trabalho](../../ux/01-area-de-trabalho.md) · [19-suporte](../../ux/19-suporte.md) · [REVIEW](../../contracts/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
