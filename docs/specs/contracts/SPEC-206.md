# SPEC-206 — PB-06 · Operações financeiras de escrita

```yaml
{
  "id": "SPEC-206",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/contracts/06-operacoes.md",
    "docs/adr/ADR-013.md",
    "docs/adr/ADR-015.md",
    "docs/adr/ADR-024.md",
    "docs/adr/ADR-039.md",
    "docs/adr/ADR-042.md",
    "docs/adr/ADR-046.md",
    "docs/architecture/ARQ-03-grpc.md",
    "docs/architecture/ARQ-05-financial.md",
    "docs/features/FEATURE-03.md",
    "docs/features/FEATURE-04.md",
    "docs/data-model/04-lancamentos.md",
    "docs/contracts/01-gravacoes.md",
    "docs/contracts/02-conflitos.md",
    "docs/contracts/04-compatibilidade.md",
    "docs/contracts/23-cadastros.md",
    "docs/ux/01-area-de-trabalho.md",
    "docs/ux/38-cadastros.md",
    "docs/contracts/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [
    "REL-003"
  ],
  "extensoes": [
    "contracts",
    "security"
  ],
  "tarefas": {
    "TASK-0206": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "PB-06"
  ],
  "requisitos": {
    "FR-001": "Separar receitas, despesas, transferências e correções, com mensagens comuns para identificação e resultado.",
    "FR-002": "Verificar o limite da decisão PB-06."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Operações financeiras de escrita no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Expor métodos próprios nos serviços existentes de Financial. Compartilhar o tratamento de permissões, idempotência, erros e concorrência. Cada ação pode gerar vários efeitos na mesma transação, inclusive as duas pontas e a tarifa de uma transferência."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Estornar 60 de 100 e tentar mais 50.",
      "esperado": "O residual de 40 impede o segundo estorno."
    }
  }
}
```

## Objetivo e limites

Verificar Operações financeiras de escrita conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Expor métodos próprios nos serviços existentes de Financial. Compartilhar o tratamento de permissões, idempotência, erros e concorrência. Cada ação pode gerar vários efeitos na mesma transação, inclusive as duas pontas e a tarifa de uma transferência.

O recorte cobre receitas e despesas manuais simples realizadas e transferências próprias imediatas na mesma moeda. Preservar as regras de trânsito, câmbio, cartões, rateios e compromissos nos respectivos contratos especializados. Os números de campo são locais a cada mensagem. Campos obrigatórios salvo indicação contrária.

**Amostra de mensagens da referência**

- WriteContext · 1 · workspace_id e 2 · idempotency_key, strings · UUID de origem e chave da intenção. Derivar o usuário da sessão. Validar todos os recursos no mesmo espaço.
- RecordIncome e RecordExpense · Cada pedido contém 1 · context WriteContext, 2 · account_id string UUID, 3 · amount Money, 4 · effective_date CivilDate, 5 · category_id string UUID opcional, 6 · description string opcional · Montante positivo. O método determina o sentido. Validar a moeda e a categoria aplicável conforme as regras do domínio.
- RecordImmediateTransfer · 1 · context WriteContext, 2 · source_id e 3 · target_id strings UUID, 4 · principal Money, 5 · effective_date CivilDate, 6 · additional_fee Money opcional · Contas distintas e autorizadas. Principal positivo. Tarifa adicional positiva, se presente, debitada na origem na mesma moeda. Ambas as pontas confirmadas na mesma data conforme o ADR-039.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0206** — Conferir contracts/proto, adaptador gRPC do domínio e clientes gerados com o mapa de cobertura. Testar o pedido válido, presença dos campos, erro e retomada na mesma versão.

- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [06-operacoes](../../contracts/06-operacoes.md) · [ADR-013](../../adr/ADR-013.md) · [ADR-015](../../adr/ADR-015.md) · [ADR-024](../../adr/ADR-024.md) · [ADR-039](../../adr/ADR-039.md) · [ADR-042](../../adr/ADR-042.md) · [ADR-046](../../adr/ADR-046.md) · [ARQ-03-grpc](../../architecture/ARQ-03-grpc.md) · [ARQ-05-financial](../../architecture/ARQ-05-financial.md) · [FEATURE-03](../../features/FEATURE-03.md) · [FEATURE-04](../../features/FEATURE-04.md) · [04-lancamentos](../../data-model/04-lancamentos.md) · [01-gravacoes](../../contracts/01-gravacoes.md) · [02-conflitos](../../contracts/02-conflitos.md) · [04-compatibilidade](../../contracts/04-compatibilidade.md) · [23-cadastros](../../contracts/23-cadastros.md) · [01-area-de-trabalho](../../ux/01-area-de-trabalho.md) · [38-cadastros](../../ux/38-cadastros.md) · [REVIEW](../../contracts/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
