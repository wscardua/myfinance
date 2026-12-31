# SPEC-229 — PB-29 · Fechamento de conta com pendências

```yaml
{
  "id": "SPEC-229",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/contracts/29-fechamento.md",
    "docs/adr/ADR-042.md",
    "docs/data-model/05-contas.md",
    "docs/contracts/01-gravacoes.md",
    "docs/contracts/28-transferencias.md",
    "docs/contracts/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "contracts",
    "security"
  ],
  "tarefas": {
    "TASK-0229": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "PB-29"
  ],
  "requisitos": {
    "FR-001": "Bloquear pendências que possam mudar o saldo do período ou cujo impacto seja incerto. Mostrar avisos sobre as demais antes da confirmação.",
    "FR-002": "Verificar o limite da decisão PB-29."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Fechamento de conta com pendências no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Um crédito ainda sem saída confirmada na PB-28 bloqueia o fechamento da conta de destino se entrar no período. Um comprovante ainda por anexar a um movimento já conferido gera aviso quando o vínculo for apenas documental. Manter o aviso visível até a resolução. Uma previsão isolada ou a ausência de extrato de uma transferência já confirmada não constitui, por si só, divergência financeira."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Tentar fechar com pendência que altera saldo.",
      "esperado": "Período continua aberto."
    }
  }
}
```

## Objetivo e limites

Verificar Fechamento de conta com pendências conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Um crédito ainda sem saída confirmada na PB-28 bloqueia o fechamento da conta de destino se entrar no período. Um comprovante ainda por anexar a um movimento já conferido gera aviso quando o vínculo for apenas documental. Manter o aviso visível até a resolução. Uma previsão isolada ou a ausência de extrato de uma transferência já confirmada não constitui, por si só, divergência financeira.

Chamadas unárias de Financial para o desktop autenticado. Aplicar os tipos comuns. Campos obrigatórios salvo indicação contrária.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0229** — Conferir contracts/proto, adaptador gRPC do domínio e clientes gerados com o mapa de cobertura. Testar o pedido válido, presença dos campos, erro e retomada na mesma versão.

- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [29-fechamento](../../contracts/29-fechamento.md) · [ADR-042](../../adr/ADR-042.md) · [05-contas](../../data-model/05-contas.md) · [01-gravacoes](../../contracts/01-gravacoes.md) · [28-transferencias](../../contracts/28-transferencias.md) · [REVIEW](../../contracts/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
