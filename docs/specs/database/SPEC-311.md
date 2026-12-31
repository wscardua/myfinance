# SPEC-311 — MD-11 · Histórico de simulações salvas

```yaml
{
  "id": "SPEC-311",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/data-model/11-simulacoes.md",
    "docs/adr/ADR-019.md",
    "docs/adr/ADR-045.md",
    "docs/features/FEATURE-16.md",
    "docs/features/FEATURE-27.md",
    "docs/contracts/12-antecipacao.md",
    "docs/contracts/13-projecoes.md",
    "docs/ux/11-simulacao.md",
    "docs/ux/42-simulacoes-salvas.md",
    "docs/data-model/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "database",
    "security"
  ],
  "tarefas": {
    "TASK-0311": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "MD-11"
  ],
  "requisitos": {
    "FR-001": "Salvar hipóteses, fontes e resultados por versão. Ao reabrir, apresentar o resultado salvo com sua data, respeitando as permissões atuais. Identificar o resultado original pela data de referência e pelo instante em que os dados eram conhecidos. Separar a base observada das hipóteses. Recalcular somente a pedido e preservar a versão anterior ao salvar a atualização. Não executar a operação simulada.",
    "FR-002": "Verificar o limite da decisão MD-11."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Histórico de simulações salvas no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Planning mantém no schema planning os registros abaixo. Aplicar chaves por workspace, precisão decimal e permissões vigentes. Cada entidade possui id UUID e workspace_id UUID obrigatórios."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Salvar cenário alternativo.",
      "esperado": "Nenhuma partida efetiva é criada."
    }
  }
}
```

## Objetivo e limites

Verificar Histórico de simulações salvas conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Salvar hipóteses, fontes e resultados por versão. Ao reabrir, apresentar o resultado salvo com sua data, respeitando as permissões atuais. Identificar o resultado original pela data de referência e pelo instante em que os dados eram conhecidos. Separar a base observada das hipóteses. Recalcular somente a pedido e preservar a versão anterior ao salvar a atualização. Não executar a operação simulada.

Planning mantém no schema planning os registros abaixo. Aplicar chaves por workspace, precisão decimal e permissões vigentes. Cada entidade possui id UUID e workspace_id UUID obrigatórios.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0311** — Verificar backend/migrations, modelos SQLAlchemy e repositórios do proprietário. Comparar restrições e índices no catálogo PostgreSQL antes e após a migração.

- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [11-simulacoes](../../data-model/11-simulacoes.md) · [ADR-019](../../adr/ADR-019.md) · [ADR-045](../../adr/ADR-045.md) · [FEATURE-16](../../features/FEATURE-16.md) · [FEATURE-27](../../features/FEATURE-27.md) · [12-antecipacao](../../contracts/12-antecipacao.md) · [13-projecoes](../../contracts/13-projecoes.md) · [11-simulacao](../../ux/11-simulacao.md) · [42-simulacoes-salvas](../../ux/42-simulacoes-salvas.md) · [REVIEW](../../data-model/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
