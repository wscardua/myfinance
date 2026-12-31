# SPEC-306 — MD-06 · Precisão decimal na persistência

```yaml
{
  "id": "SPEC-306",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/data-model/06-precisao.md",
    "docs/adr/ADR-037.md",
    "docs/adr/ADR-051.md",
    "docs/architecture/ARQ-05-financial.md",
    "docs/data-model/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "database",
    "security"
  ],
  "tarefas": {
    "TASK-0306": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "MD-06"
  ],
  "requisitos": {
    "FR-001": "Usar NUMERIC sem escala fixa na coluna. Validar no motor financeiro e no PostgreSQL com limites explícitos por moeda, ativo e finalidade. Excluir float e double dos cálculos financeiros. Recusar valores fora da política antes de contabilizar. Em importações, preservar a evidência e encaminhar a divergência para revisão. Não substituir valores inválidos por zero.",
    "FR-002": "Verificar o limite da decisão MD-06."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Precisão decimal na persistência no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Associar o fato à versão da política aplicada. Validar no banco a finitude, o limite de magnitude e a igualdade do valor com sua representação na escala permitida. Zeros finais excedentes não alteram o valor. Impedir que a gravação escolha uma escala incompatível com a unidade. Uma alteração de política não reescreve o histórico."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Gravar decimal além da escala permitida.",
      "esperado": "Não há arredondamento silencioso."
    }
  }
}
```

## Objetivo e limites

Verificar Precisão decimal na persistência conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Usar NUMERIC sem escala fixa na coluna. Validar no motor financeiro e no PostgreSQL com limites explícitos por moeda, ativo e finalidade. Excluir float e double dos cálculos financeiros. Recusar valores fora da política antes de contabilizar. Em importações, preservar a evidência e encaminhar a divergência para revisão. Não substituir valores inválidos por zero.

Associar o fato à versão da política aplicada. Validar no banco a finitude, o limite de magnitude e a igualdade do valor com sua representação na escala permitida. Zeros finais excedentes não alteram o valor. Impedir que a gravação escolha uma escala incompatível com a unidade. Uma alteração de política não reescreve o histórico.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0306** — Verificar backend/migrations, modelos SQLAlchemy e repositórios do proprietário. Comparar restrições e índices no catálogo PostgreSQL antes e após a migração.

- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [06-precisao](../../data-model/06-precisao.md) · [ADR-037](../../adr/ADR-037.md) · [ADR-051](../../adr/ADR-051.md) · [ARQ-05-financial](../../architecture/ARQ-05-financial.md) · [REVIEW](../../data-model/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
