# SPEC-105 — FEATURE-05 · CATEGORIAS E SUBCATEGORIAS

```yaml
{
  "id": "SPEC-105",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "V0.2",
  "fontes": [
    "docs/features/FEATURE-05.md",
    "docs/contracts/COVERAGE.md",
    "docs/features/REVIEW.md",
    "docs/adr/ADR-023.md",
    "docs/features/FEATURE-21.md",
    "docs/contracts/23-cadastros.md",
    "docs/contracts/24-mesclagem.md",
    "docs/contracts/25-arquivamento.md",
    "docs/contracts/26-classificacao.md",
    "docs/ux/38-cadastros.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "financial",
    "database",
    "security"
  ],
  "tarefas": {
    "TASK-0105": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "FEATURE-05"
  ],
  "requisitos": {
    "FR-001": "Manter a classificação separada do efeito financeiro.",
    "FR-002": "Respeitar os limites de leitura e execução da funcionalidade."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Classificar lote com categoria incompatível.",
      "esperado": "Itens não aptos permanecem iguais e a seleção válida exige confirmação."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Repetir o fluxo com a sessão encerrada antes da ação.",
      "esperado": "Sem nova leitura privada, alteração confirmada ou efeito derivado autorizado pela sessão anterior."
    }
  }
}
```

## Objetivo e limites

Delimitar categorias e subcategorias no catálogo. A entrega cobre o recorte do backlog vinculado.

## Fluxo e invariantes

Manter a classificação separada do efeito financeiro. Classificar lote com categoria incompatível. Itens não aptos permanecem iguais e a seleção válida exige confirmação.

**Especificações complementares** · [SPEC-223](../contracts/SPEC-223.md) · [SPEC-224](../contracts/SPEC-224.md) · [SPEC-225](../contracts/SPEC-225.md) · [SPEC-226](../contracts/SPEC-226.md) · [SPEC-438](../experience/SPEC-438.md)

### Pontos do catálogo para revisão

Conferir na fonte o alcance de cada item antes de detalhar novas operações.

- Estrutura inicial sugerida.
- Categorias personalizadas.
- Hierarquia de subcategorias.
- Separação de receitas e despesas.
- Ícones e cores.
- Mesclagem de categorias.
- Arquivamento.
- Sugestão de novas categorias pela IA.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0105** — Conferir backend/src/finance/modules/financial e as superfícies autorizadas. Usar a matriz de cobertura para selecionar as PB, MD e UX do caso. Isolar operações com especificação incompleta antes de programar.

- **financial** — Financial usa decimal exato e moeda explícita. Compare o saldo com as partidas por moeda e data de efeito. Reenvio da intenção não duplica efeitos. Preserve liquidações e separe projeções.
- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [FEATURE-05](../../features/FEATURE-05.md) · [COVERAGE](../../contracts/COVERAGE.md) · [REVIEW](../../features/REVIEW.md) · [ADR-023](../../adr/ADR-023.md) · [FEATURE-21](../../features/FEATURE-21.md) · [23-cadastros](../../contracts/23-cadastros.md) · [24-mesclagem](../../contracts/24-mesclagem.md) · [25-arquivamento](../../contracts/25-arquivamento.md) · [26-classificacao](../../contracts/26-classificacao.md) · [38-cadastros](../../ux/38-cadastros.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
