# SPEC-216 — PB-16 · Entrega de respostas do assistente

```yaml
{
  "id": "SPEC-216",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/contracts/16-respostas.md",
    "docs/adr/ADR-046.md",
    "docs/adr/ADR-066.md",
    "docs/adr/ADR-067.md",
    "docs/adr/ADR-069.md",
    "docs/adr/ADR-070.md",
    "docs/adr/ADR-079.md",
    "docs/adr/ADR-088.md",
    "docs/adr/ADR-089.md",
    "docs/adr/ADR-275.md",
    "docs/architecture/ARQ-03-grpc.md",
    "docs/architecture/ARQ-06-ai.md",
    "docs/features/FEATURE-22.md",
    "docs/contracts/15-consulta-documental.md",
    "docs/contracts/35-propostas.md",
    "docs/ux/17-esclarecimentos.md",
    "docs/contracts/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "contracts",
    "security"
  ],
  "tarefas": {
    "TASK-0216": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "PB-16"
  ],
  "requisitos": {
    "FR-001": "Liberar cada parte independente após conferir seu conteúdo e as fontes necessárias.",
    "FR-002": "Verificar o limite da decisão PB-16."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Entrega de respostas do assistente no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Exibir primeiro os resultados independentes já verificados. Uma conclusão que dependa de outras partes aguarda a conferência do conjunto. Se houver dúvida sobre a independência dos blocos, aguardar a resposta completa. Nunca enviar texto bruto do provedor diretamente ao cliente."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Invalidar um bloco da resposta.",
      "esperado": "Nenhum conteúdo não validado é liberado."
    }
  }
}
```

## Objetivo e limites

Verificar Entrega de respostas do assistente conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Exibir primeiro os resultados independentes já verificados. Uma conclusão que dependa de outras partes aguarda a conferência do conjunto. Se houver dúvida sobre a independência dos blocos, aguardar a resposta completa. Nunca enviar texto bruto do provedor diretamente ao cliente.

A FEATURE 22 usa Assist com fluxo do servidor. Usar mensagens comuns ao chat e à configuração inicial opcional. Os campos são obrigatórios salvo indicação contrária.

**Amostra de mensagens da referência**

- AssistRequest · 1 · workspace_id string UUID, 2 · intent_key string, 3 · purpose enum, 4 · input string, 5 · conversation_id string UUID opcional · Derivar o usuário da sessão. Validar finalidade, conteúdo, escopo e limites antes de iniciar a execução.
- AssistEvent · 1 · interaction_id string UUID, 2 · sequence int64 positivo, 3 · kind enum, 4 · block ValidatedBlock, 5 · proposal ProposalRef, 6 · status SafeStatus ou 7 · clarification ItemClarification · Escolher um único conteúdo compatível com o evento. Ordenar por interação e sequência. Não revelar instruções internas, argumentos privados ou raciocínio do modelo.
- ValidatedBlock · 1 · text string, 2 · sources repeated SourceRef · Emitir RESPONSE_DELTA apenas para uma unidade de sentido validada. Incluir ressalvas e fontes correspondentes no mesmo bloco.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0216** — Conferir contracts/proto, adaptador gRPC do domínio e clientes gerados com o mapa de cobertura. Testar o pedido válido, presença dos campos, erro e retomada na mesma versão.

- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [16-respostas](../../contracts/16-respostas.md) · [ADR-046](../../adr/ADR-046.md) · [ADR-066](../../adr/ADR-066.md) · [ADR-067](../../adr/ADR-067.md) · [ADR-069](../../adr/ADR-069.md) · [ADR-070](../../adr/ADR-070.md) · [ADR-079](../../adr/ADR-079.md) · [ADR-088](../../adr/ADR-088.md) · [ADR-089](../../adr/ADR-089.md) · [ADR-275](../../adr/ADR-275.md) · [ARQ-03-grpc](../../architecture/ARQ-03-grpc.md) · [ARQ-06-ai](../../architecture/ARQ-06-ai.md) · [FEATURE-22](../../features/FEATURE-22.md) · [15-consulta-documental](../../contracts/15-consulta-documental.md) · [35-propostas](../../contracts/35-propostas.md) · [17-esclarecimentos](../../ux/17-esclarecimentos.md) · [REVIEW](../../contracts/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
