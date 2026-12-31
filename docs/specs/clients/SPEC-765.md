# SPEC-765 — Privacidade de consultas e formulários

```yaml
{
  "id": "SPEC-765",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-265.md",
    "docs/architecture/ARQ-11-clients.md",
    "docs/adr/ADR-266.md",
    "docs/adr/ADR-267.md",
    "docs/adr/ADR-268.md",
    "docs/adr/ADR-269.md",
    "docs/adr/ADR-270.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "desktop"
  ],
  "tarefas": {
    "TASK-0765": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-265",
    "ADR-266",
    "ADR-267",
    "ADR-268",
    "ADR-269",
    "ADR-270"
  ],
  "requisitos": {
    "FR-001": "ADR-265 · Disponibilizar no cabeçalho do desktop um botão com ícone de olho, acessível por teclado, identificado pela ação “Ocultar valores” ou “Mostrar valores”. Manter a ocultação ao navegar entre todas as telas de consulta estruturada, inclusive ao abrir detalhes ou atualizar uma consulta.",
    "FR-002": "ADR-266 · A cada abertura do desktop, iniciar com os valores financeiros ocultos nas consultas estruturadas, independentemente da última escolha. Aplicar a ocultação antes do carregamento da primeira tela para evitar que o dashboard ou outra consulta exiba ou anuncie montantes, mesmo por um instante.",
    "FR-003": "ADR-267 · Em cada troca de workspace no desktop, iniciar as consultas estruturadas do destino com os valores ocultos, inclusive ao retornar a um espaço já visitado ou permanecer na mesma seção. Aplicar a ocultação antes da primeira exibição ou anúncio acessível do destino, inclusive durante o carregamento do dashboard.",
    "FR-004": "ADR-268 · Com a ocultação global ativa, abrir o formulário financeiro do desktop com os campos monetários estruturados ocultos. Leitores de tela devem anunciar “Valor oculto”. Permitir editar campos não monetários autorizados, como a categoria de uma despesa, sem revelar os montantes.",
    "FR-005": "ADR-269 · Com o modo de privacidade ativo no desktop, ocultar integralmente as descrições e observações dos lançamentos em consultas e formulários. Usar uma indicação neutra, sem reproduzir trechos do conteúdo em prévias, dicas por foco ou ponteiro, rótulos ou anúncios de leitores de tela.",
    "FR-006": "ADR-270 · Ao listar anexos de um lançamento, validar no servidor o acesso ao workspace e a cada documento, independentemente da conta vinculada. Aplicar a REV-04 e a ARQ-08 à lista e à contagem. Numerar somente os anexos autorizados, sem lacunas que revelem a existência de outros arquivos."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Ocultação de valores nas consultas do desktop.",
      "esperado": "Ativar a ocultação pelo teclado e navegar do dashboard para lançamentos e criptoativos. Verificar a continuidade da ocultação durante carregamentos e atualizações."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Valores ocultos a cada abertura do desktop.",
      "esperado": "Fechar com valores visíveis e reabrir com carregamento lento. Conferir a ocultação desde a primeira exibição e o primeiro anúncio acessível."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Valores ocultos a cada troca de workspace.",
      "esperado": "Com os valores visíveis no espaço empresarial, trocar para o pessoal e retornar. Em ambos os destinos, conferir a ocultação desde a primeira exibição visual e acessível."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Exibição de valores restrita ao formulário financeiro.",
      "esperado": "Corrigir apenas a categoria sem alterar o montante. Conferir que o valor permanece oculto na tela e para leitores de tela."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Ocultação individual de descrições e observações.",
      "esperado": "Exibir dois lançamentos com descrições e observações. Revelar uma descrição por teclado e conferir que somente ela fica disponível na tela e para o leitor de tela."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Verificar Privacidade na lista de anexos de lançamentos.",
      "esperado": "Vincular três documentos e autorizar apenas o primeiro e o terceiro. Conferir a contagem de dois e os rótulos “Anexo 1” e “Anexo 2”."
    }
  },
  "arquiteturas": [
    "ARQ-11.30",
    "ARQ-11.31",
    "ARQ-11.32",
    "ARQ-11.33",
    "ARQ-11.34",
    "ARQ-11.35"
  ]
}
```

## Objetivo e limites

Verificar as decisões de privacidade de consultas e formulários. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-265 · Conferir que gráficos, detalhes por foco ou ponteiro, tabelas e leitores de tela não revelam montantes.
- ADR-265 · Revogar o acesso a uma conta durante a ocultação. Conferir que “Mostrar valores” respeita as permissões atuais.
- ADR-266 · Acionar “Mostrar valores” pelo teclado, navegar para outra consulta e reconectar na mesma sessão. Conferir a manutenção da escolha.
- ADR-266 · Repetir a reconexão com valores ocultos. Verificar que nenhuma atualização os revela.
- ADR-267 · Cancelar a troca com os valores visíveis e repetir com os valores ocultos. Conferir que a escolha da origem permanece em cada caso.
- ADR-267 · Reconectar no mesmo espaço e depois concluir uma troca. Conferir que apenas a troca restabelece a ocultação e que respostas da origem não aparecem no destino.
- ADR-268 · Revelar valores por teclado e verificar que a lista ao fundo e outro formulário permanecem protegidos. Fechar e reabrir o formulário e conferir a ocultação.
- ADR-268 · Alterar o valor e ocultá-lo antes de confirmar. Verificar que a alteração monetária exige revisão com o valor disponível ao usuário antes da confirmação.
- ADR-269 · Revelar os valores estruturados de um formulário e verificar que as observações continuam ocultas. Fazer a verificação inversa com uma observação que contenha um valor por extenso.
- ADR-269 · Sair da consulta ou fechar o formulário e retornar com a privacidade ativa. Conferir que o texto permanece oculto inclusive ao receber foco.
- ADR-270 · Revelar um nome pelo teclado. Conferir que o documento permanece fechado e que dicas e leitores de tela não expõem os demais nomes ou prévias.
- ADR-270 · Reordenar a lista, revogar o acesso ao documento revelado e conferir que o nome de outro arquivo não aparece em seu lugar. Sair e retornar com a privacidade ativa para verificar a ocultação.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0765** — Revisar apps/desktop, apps/admin e packages/ui. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **desktop** — Renderer sem credencial. Expor a ação tipada pelo preload, conferir origem e argumentos no main e descartar respostas de sessão anterior.

Fontes · [ADR-265](../../adr/ADR-265.md) · [ARQ-11-clients](../../architecture/ARQ-11-clients.md) · [ADR-266](../../adr/ADR-266.md) · [ADR-267](../../adr/ADR-267.md) · [ADR-268](../../adr/ADR-268.md) · [ADR-269](../../adr/ADR-269.md) · [ADR-270](../../adr/ADR-270.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
