# SPEC-846 — Portal e indicadores administrativos

```yaml
{
  "id": "SPEC-846",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-346.md",
    "docs/architecture/ARQ-11-clients.md",
    "docs/adr/ADR-347.md",
    "docs/adr/ADR-348.md",
    "docs/adr/ADR-349.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "desktop"
  ],
  "tarefas": {
    "TASK-0846": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-346",
    "ADR-347",
    "ADR-348",
    "ADR-349"
  ],
  "requisitos": {
    "FR-001": "ADR-346 · Na V1.0, usar um menu lateral compacto e recolhível no portal administrativo. Permitir a troca direta entre áreas autorizadas sem voltar ao painel inicial. Manter a navegação sob responsabilidade do portal, conforme o ADR-236.",
    "FR-002": "ADR-347 · Na V1.0, apresentar poucos indicadores de pendências na entrada do portal administrativo. Cada indicador autorizado mostra a categoria e a quantidade ou o aviso de indisponibilidade em caso de falha na contagem. Ao selecioná-lo, abrir diretamente a lista correspondente com o mesmo filtro usado na contagem. O menu lateral continua disponível para consultar as demais áreas.",
    "FR-003": "ADR-348 · Na V1.0, consultar as contagens do painel de pendências ao entrar no portal administrativo e a cada retorno ao painel vindo de outra área. Manter o botão “Atualizar” disponível para consulta manual. Não executar consultas periódicas em segundo plano.",
    "FR-004": "ADR-349 · Na V1.0, tratar separadamente os resultados de cada atualização do painel administrativo. Manter as contagens confirmadas e seus atalhos para as listas filtradas quando outra consulta falhar."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Menu lateral compacto do portal administrativo.",
      "esperado": "Abrir “Suporte” diretamente a partir de “Sugestões” como administrador geral e conferir o acesso à lista de chamados sem etapa intermediária."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Painel administrativo de pendências com acesso direto.",
      "esperado": "Sem mudanças nos dados ou permissões, comparar cada contagem com o total da lista filtrada, incluindo páginas subsequentes."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Atualização das pendências ao entrar e voltar ao painel.",
      "esperado": "Entrar no portal, resolver uma pendência e voltar ao painel. Conferir a nova contagem sem acionar o botão."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Falhas parciais por indicador no painel administrativo.",
      "esperado": "Simular falha apenas na contagem de rotinas com acesso confirmado. Conferir “Indisponível” nesse indicador e abrir as listas de chamados e sugestões pelos atalhos disponíveis."
    }
  },
  "arquiteturas": [
    "ARQ-11.111",
    "ARQ-11.112",
    "ARQ-11.113",
    "ARQ-11.114"
  ]
}
```

## Objetivo e limites

Verificar as decisões de portal e indicadores administrativos. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-346 · Recolher e expandir o menu e conferir que os destinos continuam limitados às permissões vigentes.
- ADR-346 · Verificar que o administrador comum não vê os três destinos exclusivos e que uma solicitação direta ou com permissão revogada é recusada pelo servidor.
- ADR-347 · Verificar que uma conta sem acesso à área não recebe o indicador nem seu total. Revogar o acesso após carregar o painel e conferir a recusa ao abrir a lista.
- ADR-347 · Resolver uma pendência antes da abertura e conferir que a lista não a apresenta como pendente.
- ADR-348 · Manter o painel aberto e verificar a ausência de consultas periódicas. Acionar “Atualizar” e conferir a nova consulta.
- ADR-348 · Simular uma falha e verificar o aviso e a nova tentativa. Comparar com uma consulta bem-sucedida sem pendências.
- ADR-348 · Revogar o acesso a uma área e confirmar que seu indicador desaparece na próxima atualização.
- ADR-349 · Repetir a consulta com “Atualizar” e confirmar que uma contagem válida de zero substitui o aviso.
- ADR-349 · Impedir a validação de acesso a uma área antes da atualização. Conferir que o indicador desaparece, mesmo que estivesse visível anteriormente.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0846** — Revisar apps/desktop, apps/admin e packages/ui. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **desktop** — Renderer sem credencial. Expor a ação tipada pelo preload, conferir origem e argumentos no main e descartar respostas de sessão anterior.

Fontes · [ADR-346](../../adr/ADR-346.md) · [ARQ-11-clients](../../architecture/ARQ-11-clients.md) · [ADR-347](../../adr/ADR-347.md) · [ADR-348](../../adr/ADR-348.md) · [ADR-349](../../adr/ADR-349.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
