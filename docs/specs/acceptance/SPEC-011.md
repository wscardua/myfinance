# SPEC-011 — Aceite integrado da V0.1

```yaml
{
  "id": "SPEC-011",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "V0.1",
  "fontes": [
    "docs/ux/01-area-de-trabalho.md",
    "docs/ux/03-dashboard.md",
    "docs/ux/05-saldo-inicial.md",
    "docs/ux/19-suporte.md",
    "docs/contracts/19-reconexao.md",
    "docs/architecture/ARQ-11-clients.md",
    "docs/adr/ADR-350.md",
    "docs/adr/ADR-351.md",
    "docs/development/INDEX.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/V01.md",
    "docs/contracts/COVERAGE.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [
    "REL-001",
    "REL-002",
    "REL-003",
    "REL-004",
    "REL-005",
    "REL-006",
    "REL-007",
    "REL-008",
    "REL-009",
    "REL-010",
    "REL-011",
    "REL-012",
    "REL-013",
    "REL-014",
    "REL-015",
    "REL-016"
  ],
  "extensoes": [
    "ux",
    "desktop",
    "security",
    "financial"
  ],
  "tarefas": {
    "TASK-0011": "bloqueada"
  },
  "pendencias": [
    "Depende dos testes de operação e do aceite das duas interfaces."
  ],
  "decisoes": [],
  "requisitos": {
    "FR-001": "Completar manualmente.",
    "FR-002": "Manter acessibilidade.",
    "FR-003": "Revalidar entre etapas.",
    "FR-004": "Provar separação de canais."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Cadastrar conta, cancelar e refazer abertura de 1.200 BRL, confirmar despesa de 50 e reabrir após perda de resposta.",
      "esperado": "Uma conta, uma abertura e uma despesa. Saldo 1.150 BRL, receita zero, resultado −50 BRL."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Repetir por teclado com zoom, temas e leitor de tela. Forçar um valor inválido e corrigir.",
      "esperado": "Erro anunciado no campo, foco preservado, confirmação acessível e nenhum anúncio de valor oculto."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Revogar acesso após prévia e tentar confirmar em sessão anterior.",
      "esperado": "Sem escrita nem dados residuais em detalhes e agregados."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Responder no portal e abrir no desktop do autor e de terceiro.",
      "esperado": "Apenas o autor vê a resposta pública. Nenhuma permissão financeira é concedida ao suporte."
    }
  }
}
```

## Objetivo e limites

Verificar SPEC-005 a 010 com clientes e servidor locais reais. Sem IA, publicação ou credenciais externas.

## Fluxo e invariantes

Criar duas identidades comuns em espaços distintos e um administrador separado. Executar o primeiro fluxo na mesma competência. Observar recibos, saldo e interfaces. Repetir com perda de conexão e revogação.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

**Contratos, dados e experiência** · [SPEC-219](../contracts/SPEC-219.md) · [SPEC-401](../experience/SPEC-401.md) · [SPEC-403](../experience/SPEC-403.md) · [SPEC-405](../experience/SPEC-405.md) · [SPEC-419](../experience/SPEC-419.md)

## Impacto e execução

Depende de [SPEC-009](../analytics/SPEC-009.md) e [SPEC-010](../administration/SPEC-010.md).

**TASK-0011** — Usar testes ponta a ponta e relatórios por cenário. Anexar evidências sanitizadas de foco, anúncio e recuperação. Conferir L03, L04, L07, L08, L09 e L14 sem presumir fechamento.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **desktop** — Renderer sem credencial. Expor a ação tipada pelo preload, conferir origem e argumentos no main e descartar respostas de sessão anterior.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.
- **financial** — Financial usa decimal exato e moeda explícita. Compare o saldo com as partidas por moeda e data de efeito. Reenvio da intenção não duplica efeitos. Preserve liquidações e separe projeções.

Fontes · [01-area-de-trabalho](../../ux/01-area-de-trabalho.md) · [03-dashboard](../../ux/03-dashboard.md) · [05-saldo-inicial](../../ux/05-saldo-inicial.md) · [19-suporte](../../ux/19-suporte.md) · [19-reconexao](../../contracts/19-reconexao.md) · [ARQ-11-clients](../../architecture/ARQ-11-clients.md) · [ADR-350](../../adr/ADR-350.md) · [ADR-351](../../adr/ADR-351.md) · [INDEX](../../development/INDEX.md) · [REVIEW](../../architecture/REVIEW.md) · [V01](../../roadmap/V01.md) · [COVERAGE](../../contracts/COVERAGE.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
