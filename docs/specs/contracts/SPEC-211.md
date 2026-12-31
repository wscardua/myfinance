# SPEC-211 — PB-11 · Movimentações de criptoativos em etapas

```yaml
{
  "id": "SPEC-211",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/contracts/11-movimentacoes.md",
    "docs/adr/ADR-024.md",
    "docs/adr/ADR-046.md",
    "docs/adr/ADR-052.md",
    "docs/adr/ADR-053.md",
    "docs/features/FEATURE-32.md",
    "docs/data-model/07-criptoativos.md",
    "docs/contracts/01-gravacoes.md",
    "docs/contracts/08-conciliacao.md",
    "docs/contracts/38-abertura-cripto.md",
    "docs/ux/15-transferencia-cripto.md",
    "docs/contracts/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "contracts",
    "security"
  ],
  "tarefas": {
    "TASK-0211": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "PB-11"
  ],
  "requisitos": {
    "FR-001": "O cliente identifica a operação, a versão esperada e o novo crédito, taxa, liquidação ou restituição.",
    "FR-002": "Verificar o limite da decisão PB-11."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Movimentações de criptoativos em etapas no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Aceitar uma única chamada quando todos os efeitos forem conhecidos juntos. Quando houver novas confirmações, acrescentar apenas os fatos comprovados à mesma operação. Registrar correções pela reversão vinculada. Nenhum método envia ordens, movimenta ativos externos ou recebe chaves privadas."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Repetir envio da mesma movimentação.",
      "esperado": "Posição e taxa não são duplicadas."
    }
  }
}
```

## Objetivo e limites

Verificar Movimentações de criptoativos em etapas conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Aceitar uma única chamada quando todos os efeitos forem conhecidos juntos. Quando houver novas confirmações, acrescentar apenas os fatos comprovados à mesma operação. Registrar correções pela reversão vinculada. Nenhum método envia ordens, movimenta ativos externos ou recebe chaves privadas.

Usar chamadas unárias de Financial com WriteContext e OperationReceipt. Os números são locais a cada mensagem. Campos obrigatórios salvo indicação contrária.

**Amostra de mensagens da referência**

- CryptoLeg · 1 · wallet_id string UUID, 2 · quantity AssetQuantity, 3 · effective_date CivilDate, 4 · occurred_at Timestamp opcional, 5 · source_ref string opcional · Quantidade positiva na escala do ativo. O método e a posição do campo definem o sentido.
- CashLeg · 1 · account_id string UUID, 2 · gross Money, 3 · settled Money, 4 · effective_date CivilDate, 5 · movement_id string UUID opcional · Conservar o bruto e o valor efetivamente liquidado. Vincular movimento já registrado sem repetir o caixa.
- CryptoFee · 1 · kind enum, 2 · treatment enum, 3 · asset_charge CryptoLeg ou 4 · cash_charge CashLeg · Exigir uma única cobrança por taxa. Distinguir corretora, rede e outras cobranças comprovadas. Identificar inclusão no débito, retenção no crédito ou cobrança adicional.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0211** — Conferir contracts/proto, adaptador gRPC do domínio e clientes gerados com o mapa de cobertura. Testar o pedido válido, presença dos campos, erro e retomada na mesma versão.

- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [11-movimentacoes](../../contracts/11-movimentacoes.md) · [ADR-024](../../adr/ADR-024.md) · [ADR-046](../../adr/ADR-046.md) · [ADR-052](../../adr/ADR-052.md) · [ADR-053](../../adr/ADR-053.md) · [FEATURE-32](../../features/FEATURE-32.md) · [07-criptoativos](../../data-model/07-criptoativos.md) · [01-gravacoes](../../contracts/01-gravacoes.md) · [08-conciliacao](../../contracts/08-conciliacao.md) · [38-abertura-cripto](../../contracts/38-abertura-cripto.md) · [15-transferencia-cripto](../../ux/15-transferencia-cripto.md) · [REVIEW](../../contracts/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
