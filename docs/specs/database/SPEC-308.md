# SPEC-308 — MD-08 · Cotações públicas e privadas

```yaml
{
  "id": "SPEC-308",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/data-model/08-cotacoes.md",
    "docs/adr/ADR-031.md",
    "docs/adr/ADR-036.md",
    "docs/adr/ADR-049.md",
    "docs/adr/ADR-054.md",
    "docs/adr/ADR-087.md",
    "docs/contracts/10-carteira.md",
    "docs/contracts/31-cotacoes.md",
    "docs/ux/36-cotacoes-manuais.md",
    "docs/ux/37-cadastro-cripto.md",
    "docs/ux/45-moeda-referencia.md",
    "docs/data-model/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "database",
    "security"
  ],
  "tarefas": {
    "TASK-0308": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "MD-08"
  ],
  "requisitos": {
    "FR-001": "Registrar uma vez cada versão pública compartilhável e manter históricos privados separados por workspace. Classificar pelo direito de compartilhamento, independentemente do método de coleta. Uma referência automática de uso exclusivo fica no workspace autorizado. Uma entrada manual local nunca substitui a observação pública nem altera outro espaço.",
    "FR-002": "Verificar o limite da decisão MD-08."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Cotações públicas e privadas no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Financial mantém as tabelas abaixo. Usar id UUID como chave primária, referências compostas no espaço e precisão decimal para preços e taxas."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Corrigir observação de preço.",
      "esperado": "Versão anterior permanece rastreável."
    }
  }
}
```

## Objetivo e limites

Verificar Cotações públicas e privadas conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Registrar uma vez cada versão pública compartilhável e manter históricos privados separados por workspace. Classificar pelo direito de compartilhamento, independentemente do método de coleta. Uma referência automática de uso exclusivo fica no workspace autorizado. Uma entrada manual local nunca substitui a observação pública nem altera outro espaço.

Financial mantém as tabelas abaixo. Usar id UUID como chave primária, referências compostas no espaço e precisão decimal para preços e taxas.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0308** — Verificar backend/migrations, modelos SQLAlchemy e repositórios do proprietário. Comparar restrições e índices no catálogo PostgreSQL antes e após a migração.

- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [08-cotacoes](../../data-model/08-cotacoes.md) · [ADR-031](../../adr/ADR-031.md) · [ADR-036](../../adr/ADR-036.md) · [ADR-049](../../adr/ADR-049.md) · [ADR-054](../../adr/ADR-054.md) · [ADR-087](../../adr/ADR-087.md) · [10-carteira](../../contracts/10-carteira.md) · [31-cotacoes](../../contracts/31-cotacoes.md) · [36-cotacoes-manuais](../../ux/36-cotacoes-manuais.md) · [37-cadastro-cripto](../../ux/37-cadastro-cripto.md) · [45-moeda-referencia](../../ux/45-moeda-referencia.md) · [REVIEW](../../data-model/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
