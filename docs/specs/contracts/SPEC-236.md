# SPEC-236 — PB-36 · Exclusão de compras do aprendizado em lote

```yaml
{
  "id": "SPEC-236",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/contracts/36-aprendizado.md",
    "docs/adr/ADR-098.md",
    "docs/adr/ADR-099.md",
    "docs/adr/ADR-104.md",
    "docs/adr/ADR-105.md",
    "docs/adr/ADR-106.md",
    "docs/adr/ADR-107.md",
    "docs/adr/ADR-108.md",
    "docs/adr/ADR-109.md",
    "docs/adr/ADR-110.md",
    "docs/data-model/15-memorias.md",
    "docs/contracts/01-gravacoes.md",
    "docs/contracts/03-paginacao.md",
    "docs/ux/18-personalizacao.md",
    "docs/ux/40-memorias.md",
    "docs/contracts/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "contracts",
    "security"
  ],
  "tarefas": {
    "TASK-0236": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "PB-36"
  ],
  "requisitos": {
    "FR-001": "Permitir marcar várias compras e confirmar juntas as exclusões pessoais.",
    "FR-002": "Verificar o limite da decisão PB-36."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Exclusão de compras do aprendizado em lote no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Permitir selecionar despesas de uma viagem para que deixem de influenciar sugestões de hábitos. Manter as despesas em saldos, orçamentos, relatórios e análises solicitadas. A restrição vale apenas para o usuário atual. Não estender a compras futuras, a itens fora da seleção ou a outros membros."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Excluir compra do aprendizado.",
      "esperado": "Compra permanece no livro."
    }
  }
}
```

## Objetivo e limites

Verificar Exclusão de compras do aprendizado em lote conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Permitir selecionar despesas de uma viagem para que deixem de influenciar sugestões de hábitos. Manter as despesas em saldos, orçamentos, relatórios e análises solicitadas. A restrição vale apenas para o usuário atual. Não estender a compras futuras, a itens fora da seleção ou a outros membros.

Manter individual a ação de desfazer, sujeita às suspensões e à autorização de compras compartilhadas. Excluir do aprendizado não altera a compra nem apaga o histórico financeiro.

**Amostra de mensagens da referência**

- GetPersonalizationControls · 1 · workspace_id string UUID · Retornar 1 · suggestions e 2 · learning do tipo ControlState.
- ControlState · 1 · control enum, 2 · enabled bool com presença obrigatória, 3 · version int64 positiva, 4 · changed_at Timestamp opcional · Distinguir PROACTIVE_SUGGESTIONS e PERSONAL_LEARNING. Não inferir um estado a partir do outro.
- SetPersonalizationControl · 1 · workspace_id string UUID, 2 · control enum, 3 · enabled bool com presença obrigatória, 4 · expected_version int64 positiva, 5 · intent_key string · Alterar somente o controle indicado e devolver seu ControlState confirmado. Rejeitar controle indefinido.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0236** — Conferir contracts/proto, adaptador gRPC do domínio e clientes gerados com o mapa de cobertura. Testar o pedido válido, presença dos campos, erro e retomada na mesma versão.

- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [36-aprendizado](../../contracts/36-aprendizado.md) · [ADR-098](../../adr/ADR-098.md) · [ADR-099](../../adr/ADR-099.md) · [ADR-104](../../adr/ADR-104.md) · [ADR-105](../../adr/ADR-105.md) · [ADR-106](../../adr/ADR-106.md) · [ADR-107](../../adr/ADR-107.md) · [ADR-108](../../adr/ADR-108.md) · [ADR-109](../../adr/ADR-109.md) · [ADR-110](../../adr/ADR-110.md) · [15-memorias](../../data-model/15-memorias.md) · [01-gravacoes](../../contracts/01-gravacoes.md) · [03-paginacao](../../contracts/03-paginacao.md) · [18-personalizacao](../../ux/18-personalizacao.md) · [40-memorias](../../ux/40-memorias.md) · [REVIEW](../../contracts/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
