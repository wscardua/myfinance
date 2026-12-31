# SPEC-221 — PB-21 · Indicadores e privacidade do feedback de IA

```yaml
{
  "id": "SPEC-221",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/contracts/21-feedback.md",
    "docs/adr/ADR-058.md",
    "docs/adr/ADR-090.md",
    "docs/adr/ADR-224.md",
    "docs/adr/ADR-225.md",
    "docs/adr/ADR-226.md",
    "docs/adr/ADR-227.md",
    "docs/adr/ADR-233.md",
    "docs/adr/ADR-234.md",
    "docs/ux/20-feedback-ia.md",
    "docs/ux/24-privacidade-feedback.md",
    "docs/contracts/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "contracts",
    "security"
  ],
  "tarefas": {
    "TASK-0221": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "PB-21"
  ],
  "requisitos": {
    "FR-001": "Oferecer conjuntos de indicadores por período, funcionalidade ou versão, com combinações previamente avaliadas.",
    "FR-002": "Verificar o limite da decisão PB-21."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Indicadores e privacidade do feedback de IA no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Usar relatórios predefinidos. Começar com visão geral por período, qualidade por funcionalidade e comparação de versões de modelos e prompts. Usar períodos fechados e dimensões previstas por relatório. Omitir grupos pequenos ou identificáveis, inclusive totais ou comparações que permitam deduzir o grupo oculto. Se a proteção não puder ser verificada, não publicar o recorte. A UX-24 exige ao menos 20 pessoas distintas com votos vigentes por grupo e período fechado, inclusive por motivo divulgado. Mesmo atingido o mínimo, omitir resultados identificáveis por concentração ou comparação com divulgações anteriores."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Consultar relatório como administrador comum.",
      "esperado": "Feedback restrito permanece inacessível."
    }
  }
}
```

## Objetivo e limites

Verificar Indicadores e privacidade do feedback de IA conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Usar relatórios predefinidos. Começar com visão geral por período, qualidade por funcionalidade e comparação de versões de modelos e prompts. Usar períodos fechados e dimensões previstas por relatório. Omitir grupos pequenos ou identificáveis, inclusive totais ou comparações que permitam deduzir o grupo oculto. Se a proteção não puder ser verificada, não publicar o recorte. A UX-24 exige ao menos 20 pessoas distintas com votos vigentes por grupo e período fechado, inclusive por motivo divulgado. Mesmo atingido o mínimo, omitir resultados identificáveis por concentração ou comparação com divulgações anteriores.

Chamadas unárias. A identidade e o papel vêm da sessão. Campos obrigatórios salvo indicação contrária. Separar a avaliação do usuário no assistente, os indicadores administrativos e a leitura de um trecho compartilhado. Preservar a independência dos protocolos de atendimento.

**Amostra de mensagens da referência**

- SetResponseVote · 1 · workspace_id e 2 · response_id strings UUID, 3 · vote enum, 4 · intent_key string, 5 · expected_version int64 condicional, 6 · reason string opcional, 7 · comment string opcional · Revalidar acesso à resposta. Aceitar positivo, negativo ou retirada. Exigir versão ao alterar. Motivo e comentário são opcionais após voto negativo. Retornar a versão confirmada.
- ShareFeedbackExcerpt · 1 · response_id string UUID, 2 · vote_version int64, 3 · reviewed_excerpt string, 4 · intent_key string · Conferir autoria, autorização explícita, versão e trecho selecionado. Informar prazo antes do envio. Retornar a referência do compartilhamento e o vencimento.
- RevokeFeedbackShare · 1 · share_id string UUID, 2 · intent_key string · Bloquear novas leituras e iniciar a eliminação, preservando o voto. Retirar o voto também revoga o compartilhamento.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0221** — Conferir contracts/proto, adaptador gRPC do domínio e clientes gerados com o mapa de cobertura. Testar o pedido válido, presença dos campos, erro e retomada na mesma versão.

- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [21-feedback](../../contracts/21-feedback.md) · [ADR-058](../../adr/ADR-058.md) · [ADR-090](../../adr/ADR-090.md) · [ADR-224](../../adr/ADR-224.md) · [ADR-225](../../adr/ADR-225.md) · [ADR-226](../../adr/ADR-226.md) · [ADR-227](../../adr/ADR-227.md) · [ADR-233](../../adr/ADR-233.md) · [ADR-234](../../adr/ADR-234.md) · [20-feedback-ia](../../ux/20-feedback-ia.md) · [24-privacidade-feedback](../../ux/24-privacidade-feedback.md) · [REVIEW](../../contracts/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
