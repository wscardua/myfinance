# SPEC-228 — PB-28 · Crédito identificado antes da saída

```yaml
{
  "id": "SPEC-228",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/contracts/28-transferencias.md",
    "docs/adr/ADR-024.md",
    "docs/adr/ADR-025.md",
    "docs/adr/ADR-039.md",
    "docs/adr/ADR-042.md",
    "docs/architecture/ARQ-05-financial.md",
    "docs/data-model/04-lancamentos.md",
    "docs/contracts/01-gravacoes.md",
    "docs/contracts/06-operacoes.md",
    "docs/contracts/08-conciliacao.md",
    "docs/ux/33-devolucoes.md",
    "docs/contracts/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "contracts",
    "security"
  ],
  "tarefas": {
    "TASK-0228": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "PB-28"
  ],
  "requisitos": {
    "FR-001": "Exibir o crédito e a divergência na conciliação. Aguardar confirmação da saída para contabilizar a transferência.",
    "FR-002": "Verificar o limite da decisão PB-28."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Crédito identificado antes da saída no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Se o extrato de destino mostrar R$ 500, manter a linha visível como pendente, sem somá-la à receita ou ao saldo registrado. Permitir ao usuário confirmar a saída manualmente se já tiver os dados da operação. A chegada do extrato de origem não é obrigatória. Se a hipótese de transferência for descartada, devolver a linha à conciliação comum."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Receber crédito com divergência.",
      "esperado": "Manter evidência pendente sem liquidar duas vezes."
    }
  }
}
```

## Objetivo e limites

Verificar Crédito identificado antes da saída conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Se o extrato de destino mostrar R$ 500, manter a linha visível como pendente, sem somá-la à receita ou ao saldo registrado. Permitir ao usuário confirmar a saída manualmente se já tiver os dados da operação. A chegada do extrato de origem não é obrigatória. Se a hipótese de transferência for descartada, devolver a linha à conciliação comum.

Chamadas unárias de Financial para o desktop autenticado. Usar os tipos comuns. Campos obrigatórios salvo indicação contrária.

**Amostra de mensagens da referência**

- PreviewTransferReturn · 1 · workspace_id e 2 · transfer_id strings UUID, 3 · amount Money, 4 · effective_date CivilDate, 5 · evidence_id string UUID e 6 · evidence_version int64 positiva opcionais em conjunto · Validar sem reservar valores nem alterar saldos. Derivar contas da transferência. Se houver extrato, conferir crédito, origem, moeda, data e valor ainda alocável.
- TransferReturnPreview · 1 · version int64 positiva, 2 · source_id e 3 · target_id strings UUID, 4 · principal, 5 · received, 6 · returned, 7 · in_transit, 8 · credit e 9 · remaining Money, 10 · effective_date CivilDate · Exibir os valores anteriores, o crédito proposto e o residual resultante. Separar encargos do principal.
- ConfirmTransferReturn · 1 · context WriteContext, 2 · transfer_id string UUID, 3 · expected_version int64 positiva, 4 · amount Money, 5 · effective_date CivilDate, 6 · credit_confirmed bool verdadeiro, 7 · evidence_id string UUID e 8 · evidence_version int64 positiva opcionais em conjunto · Confirmar explicitamente os dados revisados. Revalidar a prévia no servidor. Retornar 1 · return_id e 2 · transfer_id strings UUID, 3 · version int64 positiva e 4 · remaining Money do instante confirmado.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0228** — Conferir contracts/proto, adaptador gRPC do domínio e clientes gerados com o mapa de cobertura. Testar o pedido válido, presença dos campos, erro e retomada na mesma versão.

- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [28-transferencias](../../contracts/28-transferencias.md) · [ADR-024](../../adr/ADR-024.md) · [ADR-025](../../adr/ADR-025.md) · [ADR-039](../../adr/ADR-039.md) · [ADR-042](../../adr/ADR-042.md) · [ARQ-05-financial](../../architecture/ARQ-05-financial.md) · [04-lancamentos](../../data-model/04-lancamentos.md) · [01-gravacoes](../../contracts/01-gravacoes.md) · [06-operacoes](../../contracts/06-operacoes.md) · [08-conciliacao](../../contracts/08-conciliacao.md) · [33-devolucoes](../../ux/33-devolucoes.md) · [REVIEW](../../contracts/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
