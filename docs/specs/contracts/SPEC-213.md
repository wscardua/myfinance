# SPEC-213 — PB-13 · Fluxo de caixa e comparação de cenários

```yaml
{
  "id": "SPEC-213",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/contracts/13-projecoes.md",
    "docs/adr/ADR-019.md",
    "docs/adr/ADR-242.md",
    "docs/adr/ADR-243.md",
    "docs/adr/ADR-244.md",
    "docs/adr/ADR-359.md",
    "docs/features/FEATURE-13.md",
    "docs/data-model/11-simulacoes.md",
    "docs/contracts/01-gravacoes.md",
    "docs/contracts/27-recorrencias.md",
    "docs/contracts/30-parcelamentos.md",
    "docs/ux/11-simulacao.md",
    "docs/ux/34-primeira-fatura.md",
    "docs/ux/35-criacao-recorrencias.md",
    "docs/ux/42-simulacoes-salvas.md",
    "docs/contracts/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "contracts",
    "security"
  ],
  "tarefas": {
    "TASK-0213": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "PB-13"
  ],
  "requisitos": {
    "FR-001": "Entregar o provável com o realizado e consultar os demais quando selecionados, mantendo a mesma base.",
    "FR-002": "Verificar o limite da decisão PB-13."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Fluxo de caixa e comparação de cenários no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Entregar o realizado e o provável na abertura. Calcular o otimista e o pessimista sob demanda. Fixar na primeira consulta o período, a moeda, os filtros, o corte de conhecimento, as fontes autorizadas e a versão do método. Ao acrescentar um cenário, manter os mesmos fatos de partida. Se a base ficar indisponível, solicitar a atualização conjunta dos cenários selecionados antes de comparar."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Abrir previsão sem pedir alternativas.",
      "esperado": "Realizado e provável não incluem hipótese como fato."
    }
  }
}
```

## Objetivo e limites

Verificar Fluxo de caixa e comparação de cenários conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Entregar o realizado e o provável na abertura. Calcular o otimista e o pessimista sob demanda. Fixar na primeira consulta o período, a moeda, os filtros, o corte de conhecimento, as fontes autorizadas e a versão do método. Ao acrescentar um cenário, manter os mesmos fatos de partida. Se a base ficar indisponível, solicitar a atualização conjunta dos cenários selecionados antes de comparar.

Chamadas unárias de Planning. Usar os tipos comuns e revalidar sessão, workspace e recursos a cada leitura. Campos obrigatórios salvo indicação contrária.

**Amostra de mensagens da referência**

- GetCashFlow · 1 · workspace_id string UUID, 2 · start e 3 · end CivilDate, 4 · currency string, 5 · account_ids repeated string UUID, 6 · scenarios repeated enum · Período inclusivo no fuso financeiro do workspace. Exigir contas autorizadas e cenários distintos. Incluir o provável na abertura.
- CashFlowResult · 1 · projection_id string UUID, 2 · known_at Timestamp, 3 · actual repeated BalancePoint, 4 · forecasts repeated ScenarioSeries · Identificar uma base comum. Entregar o histórico realizado uma única vez.
- GetAdditionalScenario · 1 · workspace_id e 2 · projection_id strings UUID, 3 · scenario enum · Retornar ScenarioSeries para a mesma base. Ignorar respostas de seleções anteriores.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0213** — Conferir contracts/proto, adaptador gRPC do domínio e clientes gerados com o mapa de cobertura. Testar o pedido válido, presença dos campos, erro e retomada na mesma versão.

- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [13-projecoes](../../contracts/13-projecoes.md) · [ADR-019](../../adr/ADR-019.md) · [ADR-242](../../adr/ADR-242.md) · [ADR-243](../../adr/ADR-243.md) · [ADR-244](../../adr/ADR-244.md) · [ADR-359](../../adr/ADR-359.md) · [FEATURE-13](../../features/FEATURE-13.md) · [11-simulacoes](../../data-model/11-simulacoes.md) · [01-gravacoes](../../contracts/01-gravacoes.md) · [27-recorrencias](../../contracts/27-recorrencias.md) · [30-parcelamentos](../../contracts/30-parcelamentos.md) · [11-simulacao](../../ux/11-simulacao.md) · [34-primeira-fatura](../../ux/34-primeira-fatura.md) · [35-criacao-recorrencias](../../ux/35-criacao-recorrencias.md) · [42-simulacoes-salvas](../../ux/42-simulacoes-salvas.md) · [REVIEW](../../contracts/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
