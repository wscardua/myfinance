# SPEC-222 — PB-22 · Disponibilidade dos indicadores do dashboard

```yaml
{
  "id": "SPEC-222",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/contracts/22-dashboard.md",
    "docs/adr/ADR-041.md",
    "docs/adr/ADR-266.md",
    "docs/features/FEATURE-01.md",
    "docs/data-model/09-compromissos.md",
    "docs/data-model/17-indicadores.md",
    "docs/contracts/01-gravacoes.md",
    "docs/contracts/02-conflitos.md",
    "docs/ux/03-dashboard.md",
    "docs/ux/22-saude-financeira.md",
    "docs/contracts/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [
    "REL-006"
  ],
  "extensoes": [
    "contracts",
    "security"
  ],
  "tarefas": {
    "TASK-0222": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "PB-22"
  ],
  "requisitos": {
    "FR-001": "Exibir blocos válidos e independentes. Identificar os indisponíveis e permitir nova consulta seletiva.",
    "FR-002": "Verificar o limite da decisão PB-22."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Disponibilidade dos indicadores do dashboard no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Exibir os blocos válidos e independentes e permitir nova consulta seletiva dos indisponíveis. Uma indisponibilidade isolada nas metas pode preservar saldos e vencimentos. Uma falha na validação da sessão ou do workspace bloqueia todo o painel. Se uma fonte perder autorização, retirar imediatamente os indicadores e totais que dependem dela. Quando for impossível delimitar o impacto, suspender a exibição do conjunto afetado até nova validação."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Indisponibilizar uma seção independente.",
      "esperado": "Manter as demais e omitir valores ausentes."
    }
  }
}
```

## Objetivo e limites

Verificar Disponibilidade dos indicadores do dashboard conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Exibir os blocos válidos e independentes e permitir nova consulta seletiva dos indisponíveis. Uma indisponibilidade isolada nas metas pode preservar saldos e vencimentos. Uma falha na validação da sessão ou do workspace bloqueia todo o painel. Se uma fonte perder autorização, retirar imediatamente os indicadores e totais que dependem dela. Quando for impossível delimitar o impacto, suspender a exibição do conjunto afetado até nova validação.

GetDashboard é uma chamada unária de Analytics. Reutilizar os contratos públicos dos domínios conforme as REV-03 e REV-04. Os campos são obrigatórios salvo indicação contrária.

**Amostra de mensagens da referência**

- DashboardRequest · 1 · workspace_id string UUID, 2 · start e 3 · end CivilDate, 4 · currency string, 5 · account_ids repeated string UUID, 6 · sections repeated enum, 7 · context_id string UUID opcional, 8 · free_balance_cutoff CivilDate opcional · Validar escopo e filtros. Para repetir uma seção, indicar a referência original.
- DashboardResponse · 1 · context_id string UUID, 2 · known_at Timestamp, 3 · sections repeated DashboardSection · Vincular a referência ao usuário, workspace, período, moeda, filtros e corte das fontes.
- DashboardSection · 1 · kind enum, 2 · status enum, 3 · data mensagem tipada opcional, 4 · reason_code string opcional, 5 · as_of Timestamp · Distinguir disponível, parcial e indisponível. Omitir o conteúdo indisponível. Indicar limitações sem revelar recursos privados.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0222** — Conferir contracts/proto, adaptador gRPC do domínio e clientes gerados com o mapa de cobertura. Testar o pedido válido, presença dos campos, erro e retomada na mesma versão.

- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [22-dashboard](../../contracts/22-dashboard.md) · [ADR-041](../../adr/ADR-041.md) · [ADR-266](../../adr/ADR-266.md) · [FEATURE-01](../../features/FEATURE-01.md) · [09-compromissos](../../data-model/09-compromissos.md) · [17-indicadores](../../data-model/17-indicadores.md) · [01-gravacoes](../../contracts/01-gravacoes.md) · [02-conflitos](../../contracts/02-conflitos.md) · [03-dashboard](../../ux/03-dashboard.md) · [22-saude-financeira](../../ux/22-saude-financeira.md) · [REVIEW](../../contracts/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
