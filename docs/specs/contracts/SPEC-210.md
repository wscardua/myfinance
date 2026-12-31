# SPEC-210 — PB-10 · Avaliação da carteira de criptoativos

```yaml
{
  "id": "SPEC-210",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/contracts/10-carteira.md",
    "docs/adr/ADR-019.md",
    "docs/adr/ADR-087.md",
    "docs/adr/ADR-230.md",
    "docs/features/FEATURE-32.md",
    "docs/data-model/07-criptoativos.md",
    "docs/data-model/08-cotacoes.md",
    "docs/contracts/03-paginacao.md",
    "docs/ux/14-criptoativos.md",
    "docs/contracts/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "contracts",
    "security"
  ],
  "tarefas": {
    "TASK-0210": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "PB-10"
  ],
  "requisitos": {
    "FR-001": "Enviar o resumo e a primeira página juntos. Usar a mesma referência de avaliação nas páginas seguintes.",
    "FR-002": "Verificar o limite da decisão PB-10."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Avaliação da carteira de criptoativos no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Devolver o resumo e a primeira página juntos. Vincular as páginas seguintes à mesma avaliação. Fixar a data de avaliação, o corte de conhecimento, o conjunto autorizado de carteiras e as versões de posições, mapeamentos, preços e câmbio. Uma atualização explícita inicia outra avaliação. Uma coleta diária não altera o total de uma consulta já aberta."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Mudar avaliação entre duas páginas.",
      "esperado": "Não combinar posições de avaliações distintas."
    }
  }
}
```

## Objetivo e limites

Verificar Avaliação da carteira de criptoativos conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Devolver o resumo e a primeira página juntos. Vincular as páginas seguintes à mesma avaliação. Fixar a data de avaliação, o corte de conhecimento, o conjunto autorizado de carteiras e as versões de posições, mapeamentos, preços e câmbio. Uma atualização explícita inicia outra avaliação. Uma coleta diária não altera o total de uma consulta já aberta.

Consulta unária GetPortfolioValuation no domínio Financial. Usar os tipos comuns e a paginação estável. Campos obrigatórios salvo indicação contrária.

**Amostra de mensagens da referência**

- PortfolioRequest · 1 · workspace_id string UUID, 2 · wallet_ids repeated string UUID, 3 · as_of Timestamp opcional, 4 · page PageRequest opcional, 5 · valuation_id string UUID condicional · Exigir seleção explícita de uma ou mais carteiras autorizadas. Na continuação, exigir a referência e o cursor da mesma avaliação.
- PortfolioValuation · 1 · valuation_id string UUID, 2 · as_of e 3 · known_at Timestamp, 4 · coverage enum, 5 · valued_amount Money opcional, 6 · positions repeated PositionValue, 7 · page PageInfo · Usar o mesmo resumo do conjunto completo em todas as páginas. Apresentar a moeda do workspace.
- PositionValue · 1 · asset_id string UUID, 2 · quantity e 3 · in_transit AssetQuantity, 4 · native_value e 5 · converted_value Money opcionais, 6 · price e 7 · exchange QuoteReference opcionais, 8 · reasons repeated string · Consolidar por ativo. O total de quantidade inclui o principal em trânsito uma vez. Mostrar o trânsito separado do disponível.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0210** — Conferir contracts/proto, adaptador gRPC do domínio e clientes gerados com o mapa de cobertura. Testar o pedido válido, presença dos campos, erro e retomada na mesma versão.

- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [10-carteira](../../contracts/10-carteira.md) · [ADR-019](../../adr/ADR-019.md) · [ADR-087](../../adr/ADR-087.md) · [ADR-230](../../adr/ADR-230.md) · [FEATURE-32](../../features/FEATURE-32.md) · [07-criptoativos](../../data-model/07-criptoativos.md) · [08-cotacoes](../../data-model/08-cotacoes.md) · [03-paginacao](../../contracts/03-paginacao.md) · [14-criptoativos](../../ux/14-criptoativos.md) · [REVIEW](../../contracts/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
