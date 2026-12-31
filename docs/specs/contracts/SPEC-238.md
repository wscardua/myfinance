# SPEC-238 — PB-38 · Histórico anterior ao saldo inicial de criptoativos

```yaml
{
  "id": "SPEC-238",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/contracts/38-abertura-cripto.md",
    "docs/adr/ADR-024.md",
    "docs/adr/ADR-055.md",
    "docs/features/FEATURE-32.md",
    "docs/data-model/07-criptoativos.md",
    "docs/contracts/01-gravacoes.md",
    "docs/contracts/11-movimentacoes.md",
    "docs/contracts/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "contracts",
    "security"
  ],
  "tarefas": {
    "TASK-0238": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "PB-38"
  ],
  "requisitos": {
    "FR-001": "Perguntar se a compra já integra a posição inicial e, se confirmado, calcular a abertura residual e mostrar o resultado antes de gravar.",
    "FR-002": "Verificar o limite da decisão PB-38."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Histórico anterior ao saldo inicial de criptoativos no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Uma carteira começou com 0,50 BTC. O usuário registra uma compra anterior de 0,20 BTC líquidos já incluída na abertura. Mostrar a compra de 0,20 BTC e a abertura residual de 0,30 BTC. Sem outros movimentos, a posição continua em 0,50 BTC. Se a compra foi omitida da abertura, mostrar o aumento para 0,70 BTC. Se houver dúvida, manter a operação sem gravação até esclarecer."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Informar compra já incluída na abertura.",
      "esperado": "Não somar a quantidade duas vezes."
    }
  }
}
```

## Objetivo e limites

Verificar Histórico anterior ao saldo inicial de criptoativos conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Uma carteira começou com 0,50 BTC. O usuário registra uma compra anterior de 0,20 BTC líquidos já incluída na abertura. Mostrar a compra de 0,20 BTC e a abertura residual de 0,30 BTC. Sem outros movimentos, a posição continua em 0,50 BTC. Se a compra foi omitida da abertura, mostrar o aumento para 0,70 BTC. Se houver dúvida, manter a operação sem gravação até esclarecer.

Chamadas unárias de Financial para o desktop autenticado. Usar os tipos comuns. Campos obrigatórios salvo indicação contrária. Este recorte cobre uma compra anterior ao corte, na mesma carteira e no mesmo ativo confirmado.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0238** — Conferir contracts/proto, adaptador gRPC do domínio e clientes gerados com o mapa de cobertura. Testar o pedido válido, presença dos campos, erro e retomada na mesma versão.

- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [38-abertura-cripto](../../contracts/38-abertura-cripto.md) · [ADR-024](../../adr/ADR-024.md) · [ADR-055](../../adr/ADR-055.md) · [FEATURE-32](../../features/FEATURE-32.md) · [07-criptoativos](../../data-model/07-criptoativos.md) · [01-gravacoes](../../contracts/01-gravacoes.md) · [11-movimentacoes](../../contracts/11-movimentacoes.md) · [REVIEW](../../contracts/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
