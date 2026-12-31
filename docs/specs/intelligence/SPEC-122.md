# SPEC-122 — FEATURE-22 · ASSISTENTE FINANCEIRO PESSOAL

```yaml
{
  "id": "SPEC-122",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "V0.7",
  "fontes": [
    "docs/features/FEATURE-22.md",
    "docs/contracts/COVERAGE.md",
    "docs/features/REVIEW.md",
    "docs/adr/ADR-044.md",
    "docs/adr/ADR-046.md",
    "docs/adr/ADR-056.md",
    "docs/adr/ADR-064.md",
    "docs/adr/ADR-065.md",
    "docs/adr/ADR-066.md",
    "docs/adr/ADR-077.md",
    "docs/adr/ADR-078.md",
    "docs/adr/ADR-079.md",
    "docs/adr/ADR-080.md",
    "docs/adr/ADR-081.md",
    "docs/adr/ADR-082.md",
    "docs/adr/ADR-083.md",
    "docs/adr/ADR-084.md",
    "docs/adr/ADR-085.md",
    "docs/adr/ADR-086.md",
    "docs/adr/ADR-088.md",
    "docs/adr/ADR-089.md",
    "docs/adr/ADR-090.md",
    "docs/adr/ADR-094.md",
    "docs/adr/ADR-095.md",
    "docs/adr/ADR-098.md",
    "docs/adr/ADR-099.md",
    "docs/adr/ADR-100.md",
    "docs/adr/ADR-102.md",
    "docs/adr/ADR-103.md",
    "docs/adr/ADR-104.md",
    "docs/adr/ADR-154.md",
    "docs/adr/ADR-155.md",
    "docs/adr/ADR-224.md",
    "docs/adr/ADR-225.md",
    "docs/adr/ADR-226.md",
    "docs/adr/ADR-227.md",
    "docs/adr/ADR-228.md",
    "docs/adr/ADR-229.md",
    "docs/adr/ADR-230.md",
    "docs/adr/ADR-231.md",
    "docs/adr/ADR-232.md",
    "docs/adr/ADR-233.md",
    "docs/adr/ADR-234.md",
    "docs/adr/ADR-274.md",
    "docs/adr/ADR-275.md",
    "docs/adr/ADR-371.md",
    "docs/adr/ADR-373.md",
    "docs/adr/ADR-374.md",
    "docs/adr/ADR-376.md",
    "docs/adr/ADR-377.md",
    "docs/adr/ADR-378.md",
    "docs/adr/ADR-379.md",
    "docs/adr/ADR-380.md",
    "docs/adr/ADR-381.md",
    "docs/adr/ADR-382.md",
    "docs/adr/ADR-383.md",
    "docs/adr/ADR-384.md",
    "docs/adr/ADR-385.md",
    "docs/features/FEATURE-24.md",
    "docs/features/FEATURE-27.md",
    "docs/features/FEATURE-30.md",
    "docs/contracts/16-respostas.md",
    "docs/contracts/17-configuracao.md",
    "docs/contracts/18-ferramentas.md",
    "docs/contracts/21-feedback.md",
    "docs/contracts/35-propostas.md",
    "docs/contracts/36-aprendizado.md",
    "docs/ux/04-objetivos.md",
    "docs/ux/17-esclarecimentos.md",
    "docs/ux/18-personalizacao.md",
    "docs/ux/40-memorias.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ai",
    "security"
  ],
  "tarefas": {
    "TASK-0122": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "FEATURE-22"
  ],
  "requisitos": {
    "FR-001": "Pedir esclarecimento quando houver ambiguidade.",
    "FR-002": "Respeitar os limites de leitura e execução da funcionalidade."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Solicitar despesa com duas contas possíveis.",
      "esperado": "Escolha e prévia antecedem qualquer lançamento."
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

Delimitar assistente financeiro pessoal no catálogo. A entrega cobre o recorte do backlog vinculado.

## Fluxo e invariantes

Pedir esclarecimento quando houver ambiguidade. Solicitar despesa com duas contas possíveis. Escolha e prévia antecedem qualquer lançamento.

**Especificações complementares** · [SPEC-216](../contracts/SPEC-216.md) · [SPEC-217](../contracts/SPEC-217.md) · [SPEC-218](../contracts/SPEC-218.md) · [SPEC-221](../contracts/SPEC-221.md) · [SPEC-235](../contracts/SPEC-235.md) · [SPEC-236](../contracts/SPEC-236.md) · [SPEC-404](../experience/SPEC-404.md) · [SPEC-417](../experience/SPEC-417.md) · [SPEC-418](../experience/SPEC-418.md) · [SPEC-440](../experience/SPEC-440.md)

### Pontos do catálogo para revisão

Conferir na fonte o alcance de cada item antes de detalhar novas operações.

- Consultas financeiras.
- Auxílio ao planejamento.
- Comparação de alternativas.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0122** — Conferir backend/src/finance/modules/intelligence e as superfícies autorizadas. Usar a matriz de cobertura para selecionar as PB, MD e UX do caso. Isolar operações com especificação incompleta antes de programar.

- **ai** — Usar fontes e perfis autorizados e respeitar cotas. Validar saídas no servidor. Sem provedor, manter o caminho manual. Uma proposta financeira só produz efeito após confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [FEATURE-22](../../features/FEATURE-22.md) · [COVERAGE](../../contracts/COVERAGE.md) · [REVIEW](../../features/REVIEW.md) · [ADR-044](../../adr/ADR-044.md) · [ADR-046](../../adr/ADR-046.md) · [ADR-056](../../adr/ADR-056.md) · [ADR-064](../../adr/ADR-064.md) · [ADR-065](../../adr/ADR-065.md) · [ADR-066](../../adr/ADR-066.md) · [ADR-077](../../adr/ADR-077.md) · [ADR-078](../../adr/ADR-078.md) · [ADR-079](../../adr/ADR-079.md) · [ADR-080](../../adr/ADR-080.md) · [ADR-081](../../adr/ADR-081.md) · [ADR-082](../../adr/ADR-082.md) · [ADR-083](../../adr/ADR-083.md) · [ADR-084](../../adr/ADR-084.md) · [ADR-085](../../adr/ADR-085.md) · [ADR-086](../../adr/ADR-086.md) · [ADR-088](../../adr/ADR-088.md) · [ADR-089](../../adr/ADR-089.md) · [ADR-090](../../adr/ADR-090.md) · [ADR-094](../../adr/ADR-094.md) · [ADR-095](../../adr/ADR-095.md) · [ADR-098](../../adr/ADR-098.md) · [ADR-099](../../adr/ADR-099.md) · [ADR-100](../../adr/ADR-100.md) · [ADR-102](../../adr/ADR-102.md) · [ADR-103](../../adr/ADR-103.md) · [ADR-104](../../adr/ADR-104.md) · [ADR-154](../../adr/ADR-154.md) · [ADR-155](../../adr/ADR-155.md) · [ADR-224](../../adr/ADR-224.md) · [ADR-225](../../adr/ADR-225.md) · [ADR-226](../../adr/ADR-226.md) · [ADR-227](../../adr/ADR-227.md) · [ADR-228](../../adr/ADR-228.md) · [ADR-229](../../adr/ADR-229.md) · [ADR-230](../../adr/ADR-230.md) · [ADR-231](../../adr/ADR-231.md) · [ADR-232](../../adr/ADR-232.md) · [ADR-233](../../adr/ADR-233.md) · [ADR-234](../../adr/ADR-234.md) · [ADR-274](../../adr/ADR-274.md) · [ADR-275](../../adr/ADR-275.md) · [ADR-371](../../adr/ADR-371.md) · [ADR-373](../../adr/ADR-373.md) · [ADR-374](../../adr/ADR-374.md) · [ADR-376](../../adr/ADR-376.md) · [ADR-377](../../adr/ADR-377.md) · [ADR-378](../../adr/ADR-378.md) · [ADR-379](../../adr/ADR-379.md) · [ADR-380](../../adr/ADR-380.md) · [ADR-381](../../adr/ADR-381.md) · [ADR-382](../../adr/ADR-382.md) · [ADR-383](../../adr/ADR-383.md) · [ADR-384](../../adr/ADR-384.md) · [ADR-385](../../adr/ADR-385.md) · [FEATURE-24](../../features/FEATURE-24.md) · [FEATURE-27](../../features/FEATURE-27.md) · [FEATURE-30](../../features/FEATURE-30.md) · [16-respostas](../../contracts/16-respostas.md) · [17-configuracao](../../contracts/17-configuracao.md) · [18-ferramentas](../../contracts/18-ferramentas.md) · [21-feedback](../../contracts/21-feedback.md) · [35-propostas](../../contracts/35-propostas.md) · [36-aprendizado](../../contracts/36-aprendizado.md) · [04-objetivos](../../ux/04-objetivos.md) · [17-esclarecimentos](../../ux/17-esclarecimentos.md) · [18-personalizacao](../../ux/18-personalizacao.md) · [40-memorias](../../ux/40-memorias.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
