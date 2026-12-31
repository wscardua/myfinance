# SPEC-203 — PB-03 · Paginação e estabilidade das listas

```yaml
{
  "id": "SPEC-203",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/contracts/03-paginacao.md",
    "docs/adr/ADR-320.md",
    "docs/adr/ADR-321.md",
    "docs/adr/ADR-322.md",
    "docs/architecture/ARQ-03-grpc.md",
    "docs/contracts/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "contracts",
    "security"
  ],
  "tarefas": {
    "TASK-0203": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "PB-03"
  ],
  "requisitos": {
    "FR-001": "Preservar a sequência quando mudanças puderem deslocar itens e a tela exigir estabilidade. Nas demais listas, continuar a partir da última chave de ordenação.",
    "FR-002": "Verificar o limite da decisão PB-03."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Paginação e estabilidade das listas no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Preservar a sequência apenas nas listas que exigem estabilidade diante de alterações. Usar mensagens comuns em finance.common.v1. O serviço define a garantia da lista. O cursor é opaco e não concede acesso. Cada chamada unária revalida a sessão, o escopo e os recursos conforme a REV-04."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Reusar cursor com outros filtros.",
      "esperado": "Não misturar os conjuntos."
    }
  }
}
```

## Objetivo e limites

Verificar Paginação e estabilidade das listas conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Preservar a sequência apenas nas listas que exigem estabilidade diante de alterações. Usar mensagens comuns em finance.common.v1. O serviço define a garantia da lista. O cursor é opaco e não concede acesso. Cada chamada unária revalida a sessão, o escopo e os recursos conforme a REV-04.

Vincular o cursor ao usuário, escopo, operação, filtros, ordenação e tamanho efetivo da página. Rejeitar parâmetros incompatíveis com INVALID_ARGUMENT. Para cursor expirado, devolver FAILED_PRECONDITION com CURSOR_EXPIRED e permitir reinício. Não registrar filtros privados nem o cursor em logs.

**Amostra de mensagens da referência**

- PageRequest · 1 · page_size · int32 opcional positivo. Aplicar o padrão da operação quando ausente e rejeitar valores acima do limite documentado.
- PageRequest · 2 · cursor · string opcional. Omitir na primeira consulta.
- PageInfo · 1 · next_cursor · string opcional. Omitir ao esgotar a sequência autorizada.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0203** — Conferir contracts/proto, adaptador gRPC do domínio e clientes gerados com o mapa de cobertura. Testar o pedido válido, presença dos campos, erro e retomada na mesma versão.

- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [03-paginacao](../../contracts/03-paginacao.md) · [ADR-320](../../adr/ADR-320.md) · [ADR-321](../../adr/ADR-321.md) · [ADR-322](../../adr/ADR-322.md) · [ARQ-03-grpc](../../architecture/ARQ-03-grpc.md) · [REVIEW](../../contracts/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
