# SPEC-212 — PB-12 · Antecipação de parcelas do cartão

```yaml
{
  "id": "SPEC-212",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/contracts/12-antecipacao.md",
    "docs/adr/ADR-027.md",
    "docs/adr/ADR-042.md",
    "docs/features/FEATURE-09.md",
    "docs/features/FEATURE-16.md",
    "docs/data-model/10-faturas.md",
    "docs/data-model/11-simulacoes.md",
    "docs/contracts/01-gravacoes.md",
    "docs/contracts/02-conflitos.md",
    "docs/contracts/09-liquidacoes.md",
    "docs/contracts/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "contracts",
    "security"
  ],
  "tarefas": {
    "TASK-0212": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "PB-12"
  ],
  "requisitos": {
    "FR-001": "Permitir trazer a seleção e o desconto simulado para uma nova conferência.",
    "FR-002": "Verificar o limite da decisão PB-12."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Antecipação de parcelas do cartão no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Oferecer “Usar como rascunho” e manter o registro manual independente. Identificar o desconto como hipótese até o usuário conferir as condições efetivas do emissor. A simulação permanece intacta. Abrir o formulário não altera faturas, limites, caixa ou cronograma e não envia pedidos ao emissor."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Trazer desconto simulado como rascunho.",
      "esperado": "Nenhuma parcela é liquidada sem confirmação."
    }
  }
}
```

## Objetivo e limites

Verificar Antecipação de parcelas do cartão conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Oferecer “Usar como rascunho” e manter o registro manual independente. Identificar o desconto como hipótese até o usuário conferir as condições efetivas do emissor. A simulação permanece intacta. Abrir o formulário não altera faturas, limites, caixa ou cronograma e não envia pedidos ao emissor.

Chamadas unárias com os tipos comuns. Campos obrigatórios salvo indicação contrária. Planning compara os cenários e consulta Financial para calcular os efeitos nas parcelas e faturas. Financial valida e registra a antecipação.

**Amostra de mensagens da referência**

- SimulateInstallmentAdvance · 1 · workspace_id string UUID, 2 · selection AdvanceSelection, 3 · discount Money · Comparar a base e a hipótese. Salvar somente por solicitação conforme a MD-11.
- AdvanceSelection · 1 · credit_account_id string UUID, 2 · installment_ids repeated string UUID, 3 · target_cycle string · Exigir ao menos uma parcela da conta indicada, sem repetição. Identificar o ciclo de destino.
- AdvanceComparison · 1 · original Money, 2 · discount Money, 3 · net Money, 4 · savings Money, 5 · savings_percent string decimal, 6 · impacts repeated AdvanceImpact · Mostrar economia nominal e efeitos previstos nas faturas e no fluxo de caixa.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0212** — Conferir contracts/proto, adaptador gRPC do domínio e clientes gerados com o mapa de cobertura. Testar o pedido válido, presença dos campos, erro e retomada na mesma versão.

- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [12-antecipacao](../../contracts/12-antecipacao.md) · [ADR-027](../../adr/ADR-027.md) · [ADR-042](../../adr/ADR-042.md) · [FEATURE-09](../../features/FEATURE-09.md) · [FEATURE-16](../../features/FEATURE-16.md) · [10-faturas](../../data-model/10-faturas.md) · [11-simulacoes](../../data-model/11-simulacoes.md) · [01-gravacoes](../../contracts/01-gravacoes.md) · [02-conflitos](../../contracts/02-conflitos.md) · [09-liquidacoes](../../contracts/09-liquidacoes.md) · [REVIEW](../../contracts/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
