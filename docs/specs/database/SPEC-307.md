# SPEC-307 — MD-07 · Posições de criptoativos por carteira

```yaml
{
  "id": "SPEC-307",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/data-model/07-criptoativos.md",
    "docs/adr/ADR-024.md",
    "docs/adr/ADR-044.md",
    "docs/adr/ADR-049.md",
    "docs/adr/ADR-050.md",
    "docs/adr/ADR-051.md",
    "docs/adr/ADR-053.md",
    "docs/adr/ADR-055.md",
    "docs/architecture/ARQ-05-financial.md",
    "docs/features/FEATURE-32.md",
    "docs/data-model/01-chaves.md",
    "docs/data-model/06-precisao.md",
    "docs/data-model/08-cotacoes.md",
    "docs/contracts/10-carteira.md",
    "docs/contracts/11-movimentacoes.md",
    "docs/contracts/25-arquivamento.md",
    "docs/contracts/38-abertura-cripto.md",
    "docs/ux/14-criptoativos.md",
    "docs/ux/37-cadastro-cripto.md",
    "docs/data-model/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "database",
    "security"
  ],
  "tarefas": {
    "TASK-0307": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "MD-07"
  ],
  "requisitos": {
    "FR-001": "Atualizar a quantidade atual por workspace, carteira e ativo na mesma transação das partidas auxiliares. Seguir o padrão dos saldos monetários com estruturas próprias para quantidades. Consultar o histórico pelas partidas até o corte solicitado. Preservar a identidade e a escala da operação original. Conferir posições reconstruídas e materializadas sob o mesmo corte conforme a revisão da ARQ-05.",
    "FR-002": "Verificar o limite da decisão MD-07."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Posições de criptoativos por carteira no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Financial mantém as tabelas no schema financial. Todas exigem workspace_id UUID e seguem a MD-01. Entidades com identidade própria têm id UUID como chave primária. Referências incluem o workspace. Aplicar a MD-06 a quantidades e taxas."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Interromper transferência em trânsito.",
      "esperado": "Quantidade é contada uma só vez."
    }
  }
}
```

## Objetivo e limites

Verificar Posições de criptoativos por carteira conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Atualizar a quantidade atual por workspace, carteira e ativo na mesma transação das partidas auxiliares. Seguir o padrão dos saldos monetários com estruturas próprias para quantidades. Consultar o histórico pelas partidas até o corte solicitado. Preservar a identidade e a escala da operação original. Conferir posições reconstruídas e materializadas sob o mesmo corte conforme a revisão da ARQ-05.

Financial mantém as tabelas no schema financial. Todas exigem workspace_id UUID e seguem a MD-01. Entidades com identidade própria têm id UUID como chave primária. Referências incluem o workspace. Aplicar a MD-06 a quantidades e taxas.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0307** — Verificar backend/migrations, modelos SQLAlchemy e repositórios do proprietário. Comparar restrições e índices no catálogo PostgreSQL antes e após a migração.

- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [07-criptoativos](../../data-model/07-criptoativos.md) · [ADR-024](../../adr/ADR-024.md) · [ADR-044](../../adr/ADR-044.md) · [ADR-049](../../adr/ADR-049.md) · [ADR-050](../../adr/ADR-050.md) · [ADR-051](../../adr/ADR-051.md) · [ADR-053](../../adr/ADR-053.md) · [ADR-055](../../adr/ADR-055.md) · [ARQ-05-financial](../../architecture/ARQ-05-financial.md) · [FEATURE-32](../../features/FEATURE-32.md) · [01-chaves](../../data-model/01-chaves.md) · [06-precisao](../../data-model/06-precisao.md) · [08-cotacoes](../../data-model/08-cotacoes.md) · [10-carteira](../../contracts/10-carteira.md) · [11-movimentacoes](../../contracts/11-movimentacoes.md) · [25-arquivamento](../../contracts/25-arquivamento.md) · [38-abertura-cripto](../../contracts/38-abertura-cripto.md) · [14-criptoativos](../../ux/14-criptoativos.md) · [37-cadastro-cripto](../../ux/37-cadastro-cripto.md) · [REVIEW](../../data-model/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
