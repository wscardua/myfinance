# SPEC-785 — Modelos de importação e reenvio

```yaml
{
  "id": "SPEC-785",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-285.md",
    "docs/architecture/ARQ-11-clients.md",
    "docs/adr/ADR-286.md",
    "docs/adr/ADR-287.md",
    "docs/adr/ADR-288.md",
    "docs/adr/ADR-289.md",
    "docs/adr/ADR-290.md",
    "docs/adr/ADR-291.md",
    "docs/adr/ADR-292.md",
    "docs/adr/ADR-293.md",
    "docs/adr/ADR-294.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "desktop"
  ],
  "tarefas": {
    "TASK-0785": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-285",
    "ADR-286",
    "ADR-287",
    "ADR-288",
    "ADR-289",
    "ADR-290",
    "ADR-291",
    "ADR-292",
    "ADR-293",
    "ADR-294"
  ],
  "requisitos": {
    "FR-001": "ADR-285 · Na pré-visualização de CSV e XLSX, analisar os dados e sugerir automaticamente uma convenção de origem para o arquivo entre Brasil e Estados Unidos. Permitir ajuste manual por coluna textual de datas ou números. Preservar as células que o XLSX já identifica como datas ou números, sem reinterpretar seu texto de exibição.",
    "FR-002": "ADR-286 · Ao salvar um modelo de importação de CSV ou XLSX, guardar o mapeamento das colunas, o formato regional padrão do arquivo e os ajustes de origem por coluna textual de datas ou números. Salvar apenas configurações. Excluir do modelo as linhas de exemplo e os dados financeiros da prévia.",
    "FR-003": "ADR-287 · Na prévia de importação de CSV ou XLSX, aplicar as correções de mapeamento e formatos regionais somente ao arquivo atual por padrão. Oferecer duas ações ao usuário autorizado.",
    "FR-004": "ADR-288 · Na importação manual de CSV ou XLSX, comparar a estrutura do arquivo com as versões do modelo autorizadas para o usuário e o workspace. Conferir nomes e posições das colunas, tipos de dados e formatos regionais. Uma versão antiga pode ser a única compatível com o arquivo atual.",
    "FR-005": "ADR-289 · Na importação manual de CSV ou XLSX, apresentar na prévia o total do lote e as contagens de registros aptos, inconsistentes e bloqueados por dependência, sem contar uma linha duas vezes. Identificar as linhas pendentes e os motivos. Oferecer três ações antes da efetivação.",
    "FR-006": "ADR-290 · Ao retomar uma importação manual parcial de CSV ou XLSX, permitir ao usuário autorizado corrigir campos inconsistentes no aplicativo ou reenviar um arquivo corrigido. Em ambos os caminhos, trabalhar sobre as pendências do lote original.",
    "FR-007": "ADR-291 · Ao reenviar um CSV ou XLSX corrigido, aproveitar o arquivo recebido para oferecer uma prévia independente das linhas identificadas como novas. Preservar o histórico e o total de linhas do lote original.",
    "FR-008": "ADR-292 · No reenvio de CSV ou XLSX, quando a identidade da linha estiver confirmada e os dados divergirem de um lançamento já efetivado, mostrar lado a lado os campos autorizados do registro atual e do arquivo recebido. Se a correspondência for incerta, resolver a identificação antes de comparar. Excluir o registro identificado do lote de linhas novas.",
    "FR-009": "ADR-293 · Em um novo reenvio de CSV ou XLSX, apresentar a divergência como “Já revisada” no resumo e oferecer “Reabrir revisão” quando o usuário tiver escolhido explicitamente manter o registro atual. Abrir e cancelar uma revisão não equivale a essa escolha.",
    "FR-010": "ADR-294 · Na V1.0, o desktop verifica em segundo plano se há uma nova versão ao iniciar e periodicamente durante o uso. Manter “Verificar atualizações” nas configurações. Limitar a frequência das consultas e das tentativas após falhas, conforme a REV-06. Os intervalos ficam para a especificação."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Formatos regionais por coluna na importação de CSV e XLSX.",
      "esperado": "Importar o exemplo em CSV e XLSX. Alterar o formato de uma coluna e conferir a prévia, a moeda original e a preservação da preferência de exibição."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Reutilização de formatos regionais nos modelos de importação.",
      "esperado": "Salvar um modelo com datas brasileiras e preços no formato dos Estados Unidos. Reutilizá-lo em outro arquivo e conferir que a prévia usa apenas exemplos do arquivo atual."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Correções locais e novas versões de modelos de importação.",
      "esperado": "Corrigir a posição da coluna de preço apenas no lote atual e verificar que o modelo anterior permanece intacto."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Sugestão de versão compatível na importação manual.",
      "esperado": "Importar um arquivo antigo compatível apenas com a primeira versão. Conferir a justificativa na prévia e a ausência de efetivação antes da confirmação."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Importação manual parcial com confirmação explícita.",
      "esperado": "Com 97 registros independentes, duas datas inconsistentes e um valor inválido, confirmar 97 e conferir três pendências. Corrigir as três, concluir e repetir a solicitação. Verificar 100 registros distintos, sem duplicação."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Verificar Correção de linhas pendentes no aplicativo ou por reenvio.",
      "esperado": "Partir de 97 linhas efetivadas e três pendentes. Corrigir e confirmar uma data no aplicativo. Conferir o original, a correção, a autoria e o progresso de 98 linhas efetivadas e duas pendentes."
    },
    "CT-007": {
      "rev": 1,
      "cobre": [
        "FR-007"
      ],
      "acao": "Verificar Lote independente para linhas novas no reenvio.",
      "esperado": "Reproduzir o exemplo e confirmar apenas as correções. Conferir o total original de 100 e a ausência de lançamentos adicionais."
    },
    "CT-008": {
      "rev": 1,
      "cobre": [
        "FR-008"
      ],
      "acao": "Verificar Comparação de divergências em lançamentos já efetivados.",
      "esperado": "Reenviar o exemplo e confirmar o lote de linhas novas. Conferir que a despesa original permanece intacta e fora desse lote."
    },
    "CT-009": {
      "rev": 1,
      "cobre": [
        "FR-009"
      ],
      "acao": "Verificar Reutilização da decisão de manter o registro atual.",
      "esperado": "Manter R$ 150,00 diante de R$ 180,00 e reenviar o arquivo com outra linha corrigida. Conferir a indicação “Já revisada”, a reabertura voluntária e a ausência de efeitos financeiros."
    },
    "CT-010": {
      "rev": 1,
      "cobre": [
        "FR-010"
      ],
      "acao": "Verificar Verificação automática e manual de atualizações do desktop.",
      "esperado": "Conferir as verificações na inicialização, durante o uso e pela ação manual, respeitando os limites definidos na especificação."
    }
  },
  "arquiteturas": [
    "ARQ-11.50",
    "ARQ-11.51",
    "ARQ-11.52",
    "ARQ-11.53",
    "ARQ-11.54",
    "ARQ-11.55",
    "ARQ-11.56",
    "ARQ-11.57",
    "ARQ-11.58",
    "ARQ-11.59"
  ]
}
```

## Objetivo e limites

Verificar as decisões de modelos de importação e reenvio. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-285 · Misturar datas incompatíveis como 27/12/2026 e 12/28/2026 na mesma coluna textual. Conferir a sinalização da linha incompatível e o bloqueio dos registros pendentes no servidor.
- ADR-285 · Usar uma coluna textual contendo apenas 03/04/2026 e conferir a exigência de escolha. Comparar com uma célula de data reconhecida no XLSX para verificar que o dia original permanece intacto.
- ADR-286 · Remover uma coluna mapeada e trocar os separadores dos preços. Conferir a sinalização e o bloqueio dos registros afetados, sem alteração automática do modelo.
- ADR-286 · Reutilizar um modelo com uma rotina ativa e uma proposta pendente. Verificar o isolamento da configuração aceita e a revalidação das permissões.
- ADR-287 · Alterar o formato regional de uma coluna, conferir o comparativo e criar nova versão sem efetivar o lote. Verificar a preservação da versão anterior e a ausência de dados de exemplo na nova versão.
- ADR-287 · Reutilizar a nova versão em outro arquivo e verificar a revalidação. Conferir que a rotina automática continua vinculada à configuração aceita.
- ADR-288 · Usar duas versões compatíveis com a data textual 03/04/2026, com convenções distintas. Conferir que nenhuma fica pré-selecionada.
- ADR-288 · Repetir com uma versão sem autorização e verificar que ela não consta na lista, na contagem ou na justificativa.
- ADR-288 · Usar um arquivo incompatível com todas as versões e verificar a configuração manual sem alterações nas rotinas automáticas.
- ADR-289 · Repetir o exemplo com um dos 97 registros dependente de uma linha inválida. Conferir 96 aptos, três inconsistentes e um bloqueado por dependência.
- ADR-289 · Cancelar na prévia inicial e conferir a ausência de gravações financeiras. Revogar o acesso antes da retomada e verificar o bloqueio dos registros afetados.
- ADR-290 · Reenviar o arquivo completo com as duas correções restantes, inclusive com linhas reordenadas. Confirmar somente as pendências identificadas e repetir o envio. Conferir o total de 100 registros sem duplicações.
- ADR-290 · Simular duas correspondências possíveis e uma dependência ainda inválida. Verificar que nenhuma delas é efetivada sem resolução e confirmação.
- ADR-291 · Confirmar o novo lote e repetir o envio. Conferir dois históricos separados, com 100 e cinco registros, sem duplicação.
- ADR-291 · Reordenar o arquivo e incluir uma linha com duas correspondências possíveis. Conferir que ela permanece em revisão e fora das duas confirmações até a classificação.
- ADR-292 · Manter o registro atual ou abrir e cancelar a revisão. Conferir a ausência de alteração financeira em ambos os caminhos.
- ADR-292 · Revogar a permissão antes da confirmação e conferir o bloqueio. Em um caso autorizado, confirmar a correção e repetir a solicitação. Verificar a preservação do original e uma única cadeia de correção.
- ADR-293 · Alterar separadamente o valor recebido, a interpretação regional ou a versão do lançamento. Conferir nova revisão se a divergência persistir.
- ADR-293 · Repetir com outro usuário autorizado ou outro lote e verificar que a decisão anterior não é reaproveitada. Revogar a permissão e conferir que os dados ficam inacessíveis.
- ADR-294 · Simular uma versão nova durante o preenchimento de uma despesa. Abrir as notas ou adiar a leitura e verificar que o preenchimento permanece intacto, sem download do pacote ou reinício.
- ADR-294 · Simular indisponibilidade da consulta e conferir que o aplicativo não declara estar atualizado. Restabelecer a conexão e repetir a consulta manualmente.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0785** — Revisar apps/desktop, apps/admin e packages/ui. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **desktop** — Renderer sem credencial. Expor a ação tipada pelo preload, conferir origem e argumentos no main e descartar respostas de sessão anterior.

Fontes · [ADR-285](../../adr/ADR-285.md) · [ARQ-11-clients](../../architecture/ARQ-11-clients.md) · [ADR-286](../../adr/ADR-286.md) · [ADR-287](../../adr/ADR-287.md) · [ADR-288](../../adr/ADR-288.md) · [ADR-289](../../adr/ADR-289.md) · [ADR-290](../../adr/ADR-290.md) · [ADR-291](../../adr/ADR-291.md) · [ADR-292](../../adr/ADR-292.md) · [ADR-293](../../adr/ADR-293.md) · [ADR-294](../../adr/ADR-294.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
