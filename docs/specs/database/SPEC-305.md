# SPEC-305 — MD-05 · Contas financeiras, contas contábeis e saldos

```yaml
{
  "id": "SPEC-305",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/data-model/05-contas.md",
    "docs/adr/ADR-014.md",
    "docs/adr/ADR-016.md",
    "docs/adr/ADR-017.md",
    "docs/adr/ADR-018.md",
    "docs/adr/ADR-019.md",
    "docs/adr/ADR-035.md",
    "docs/adr/ADR-040.md",
    "docs/adr/ADR-044.md",
    "docs/features/FEATURE-02.md",
    "docs/data-model/01-chaves.md",
    "docs/data-model/02-acesso.md",
    "docs/data-model/04-lancamentos.md",
    "docs/data-model/06-precisao.md",
    "docs/contracts/23-cadastros.md",
    "docs/contracts/25-arquivamento.md",
    "docs/contracts/29-fechamento.md",
    "docs/ux/05-saldo-inicial.md",
    "docs/data-model/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "database",
    "security"
  ],
  "tarefas": {
    "TASK-0305": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "MD-05"
  ],
  "requisitos": {
    "FR-001": "Cada conta independente ou subconta tem uma conta contábil de saldo para cada moeda habilitada. Agrupadoras não têm conta contábil própria. Contas técnicas não aparecem na lista de contas nem entram no patrimônio como recursos próprios. A separação preserva um único livro por workspace.",
    "FR-002": "Verificar o limite da decisão MD-05."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Contas financeiras, contas contábeis e saldos no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Financial mantém as três tabelas no schema financial. Aplicar a MD-01 e exigir workspace_id UUID em todas as linhas. Campos obrigatórios exceto quando indicado."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Cadastrar conta sem abertura.",
      "esperado": "Saldo zero e ausência de abertura são distinguíveis."
    }
  }
}
```

## Objetivo e limites

Verificar Contas financeiras, contas contábeis e saldos conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Cada conta independente ou subconta tem uma conta contábil de saldo para cada moeda habilitada. Agrupadoras não têm conta contábil própria. Contas técnicas não aparecem na lista de contas nem entram no patrimônio como recursos próprios. A separação preserva um único livro por workspace.

Financial mantém as três tabelas no schema financial. Aplicar a MD-01 e exigir workspace_id UUID em todas as linhas. Campos obrigatórios exceto quando indicado.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0305** — Verificar backend/migrations, modelos SQLAlchemy e repositórios do proprietário. Comparar restrições e índices no catálogo PostgreSQL antes e após a migração.

- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [05-contas](../../data-model/05-contas.md) · [ADR-014](../../adr/ADR-014.md) · [ADR-016](../../adr/ADR-016.md) · [ADR-017](../../adr/ADR-017.md) · [ADR-018](../../adr/ADR-018.md) · [ADR-019](../../adr/ADR-019.md) · [ADR-035](../../adr/ADR-035.md) · [ADR-040](../../adr/ADR-040.md) · [ADR-044](../../adr/ADR-044.md) · [FEATURE-02](../../features/FEATURE-02.md) · [01-chaves](../../data-model/01-chaves.md) · [02-acesso](../../data-model/02-acesso.md) · [04-lancamentos](../../data-model/04-lancamentos.md) · [06-precisao](../../data-model/06-precisao.md) · [23-cadastros](../../contracts/23-cadastros.md) · [25-arquivamento](../../contracts/25-arquivamento.md) · [29-fechamento](../../contracts/29-fechamento.md) · [05-saldo-inicial](../../ux/05-saldo-inicial.md) · [REVIEW](../../data-model/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
