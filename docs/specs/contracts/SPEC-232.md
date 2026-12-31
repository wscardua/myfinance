# SPEC-232 — PB-32 · Revisão de rateios em orçamentos e projetos

```yaml
{
  "id": "SPEC-232",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/contracts/32-rateios.md",
    "docs/adr/ADR-023.md",
    "docs/adr/ADR-045.md",
    "docs/features/FEATURE-12.md",
    "docs/data-model/12-planejamento.md",
    "docs/contracts/01-gravacoes.md",
    "docs/contracts/06-operacoes.md",
    "docs/ux/12-orcamento.md",
    "docs/ux/44-orcamentos-recorrentes.md",
    "docs/contracts/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "contracts",
    "security"
  ],
  "tarefas": {
    "TASK-0232": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "PB-32"
  ],
  "requisitos": {
    "FR-001": "Apresentar um rateio proporcional editável e exigir confirmação.",
    "FR-002": "Verificar o limite da decisão PB-32."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Revisão de rateios em orçamentos e projetos no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Uma despesa de R$ 600 foi distribuída entre dois itens de um projeto em R$ 400 e R$ 200. Após a correção para R$ 450, sugerir R$ 300 e R$ 150. Se a redução de R$ 150 couber apenas ao primeiro item, permitir R$ 250 e R$ 200. O usuário também pode deixar parte do valor sem atribuição."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Editar rateio até exceder o total.",
      "esperado": "Nenhum rateio desequilibrado é efetivado."
    }
  }
}
```

## Objetivo e limites

Verificar Revisão de rateios em orçamentos e projetos conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Uma despesa de R$ 600 foi distribuída entre dois itens de um projeto em R$ 400 e R$ 200. Após a correção para R$ 450, sugerir R$ 300 e R$ 150. Se a redução de R$ 150 couber apenas ao primeiro item, permitir R$ 250 e R$ 200. O usuário também pode deixar parte do valor sem atribuição.

Preservar a correção financeira independentemente da revisão do plano. Suspender o rateio incompatível, preservar o histórico e sinalizar os indicadores afetados conforme o ADR-023. Contar a despesa corrigida uma única vez no consolidado autorizado.

**Amostra de mensagens da referência**

- PreviewBudgetReallocation · 1 · workspace_id, 2 · budget_id, 3 · period_id, 4 · source_item_id e 5 · target_item_id strings UUID, 6 · plan_version int64 positiva, 7 · amount Money · Exigir itens distintos do mesmo período, acesso de edição e valor positivo na moeda do orçamento limitado à margem disponível na origem.
- BudgetReallocationPreview · 1 · preview_id string UUID, 2 · source e 3 · target BudgetLimitChange, 4 · expires_at Timestamp, 5 · warnings repeated string, 6 · can_confirm bool · Mostrar ambas as categorias, gastos a classificar e dados incompletos. Bloquear se não for possível apurar a margem com segurança.
- BudgetLimitChange · 1 · item_id string UUID, 2 · base, 3 · carried, 4 · recognized, 5 · before_limit, 6 · after_limit, 7 · remaining, 8 · carry_before e 9 · carry_after Money · Mostrar eventual excesso restante com sinal. Informar transporte estimado antes e depois apenas quando o acúmulo estiver ativo.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0232** — Conferir contracts/proto, adaptador gRPC do domínio e clientes gerados com o mapa de cobertura. Testar o pedido válido, presença dos campos, erro e retomada na mesma versão.

- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [32-rateios](../../contracts/32-rateios.md) · [ADR-023](../../adr/ADR-023.md) · [ADR-045](../../adr/ADR-045.md) · [FEATURE-12](../../features/FEATURE-12.md) · [12-planejamento](../../data-model/12-planejamento.md) · [01-gravacoes](../../contracts/01-gravacoes.md) · [06-operacoes](../../contracts/06-operacoes.md) · [12-orcamento](../../ux/12-orcamento.md) · [44-orcamentos-recorrentes](../../ux/44-orcamentos-recorrentes.md) · [REVIEW](../../contracts/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
