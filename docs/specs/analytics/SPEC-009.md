# SPEC-009 — Saldo nativo e resultado do período

```yaml
{
  "id": "SPEC-009",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "V0.1",
  "fontes": [
    "docs/features/FEATURE-01.md",
    "docs/features/FEATURE-02.md",
    "docs/contracts/22-dashboard.md",
    "docs/contracts/23-cadastros.md",
    "docs/data-model/05-contas.md",
    "docs/data-model/17-indicadores.md",
    "docs/ux/03-dashboard.md",
    "docs/development/INDEX.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/V01.md",
    "docs/contracts/COVERAGE.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [
    "REL-005",
    "REL-006"
  ],
  "extensoes": [
    "financial",
    "contracts",
    "security",
    "ux",
    "desktop"
  ],
  "tarefas": {
    "TASK-0009": "bloqueada"
  },
  "pendencias": [
    "Conferir mensagens tipadas das seções de resultado e recuperação do corte entre os serviços."
  ],
  "decisoes": [],
  "requisitos": {
    "FR-001": "Reconciliar sem contar abertura como receita.",
    "FR-002": "Distinguir falha e zero.",
    "FR-003": "Filtrar antes de agregar."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Reabrir dezembro com a abertura de 1.200 e a única despesa de 50 BRL.",
      "esperado": "Saldo nativo e reconstruído de 1.150,00. Resultado −50,00 e receita zero."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Comparar conta sem fatos com seção indisponível.",
      "esperado": "Zero apenas na leitura confirmada. A seção com falha omite o dado e sinaliza indisponibilidade."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Repetir com outra pessoa sem acesso e reutilizar o contexto anterior.",
      "esperado": "Sem saldo, totais derivados ou detalhe da conta privada."
    }
  }
}
```

## Objetivo e limites

Reconciliar a leitura de Financial com o período informado por Analytics.

## Fluxo e invariantes

GetAccountBalance recebe workspace_id 1, account_id 2 e currency_code 3. Retorna balance, balance_version, known_at e has_opening. GetDashboard usa workspace 1, início 2, fim 3, moeda 4, contas 5, seções 6, contexto 7 e corte opcional 8. Vincular o contexto ao usuário e aos filtros.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

**Contratos, dados e experiência** · [SPEC-222](../contracts/SPEC-222.md) · [SPEC-223](../contracts/SPEC-223.md) · [SPEC-305](../database/SPEC-305.md) · [SPEC-317](../database/SPEC-317.md) · [SPEC-403](../experience/SPEC-403.md)

## Impacto e execução

Depende de [SPEC-008](../financial/SPEC-008.md).

**TASK-0009** — Após SPEC-008, comparar o livro com os blocos do desktop no mesmo corte. Descartar contexto expirado antes de renovar a consulta.

- **financial** — Financial usa decimal exato e moeda explícita. Compare o saldo com as partidas por moeda e data de efeito. Reenvio da intenção não duplica efeitos. Preserve liquidações e separe projeções.
- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.
- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **desktop** — Renderer sem credencial. Expor a ação tipada pelo preload, conferir origem e argumentos no main e descartar respostas de sessão anterior.

Fontes · [FEATURE-01](../../features/FEATURE-01.md) · [FEATURE-02](../../features/FEATURE-02.md) · [22-dashboard](../../contracts/22-dashboard.md) · [23-cadastros](../../contracts/23-cadastros.md) · [05-contas](../../data-model/05-contas.md) · [17-indicadores](../../data-model/17-indicadores.md) · [03-dashboard](../../ux/03-dashboard.md) · [INDEX](../../development/INDEX.md) · [REVIEW](../../architecture/REVIEW.md) · [V01](../../roadmap/V01.md) · [COVERAGE](../../contracts/COVERAGE.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
