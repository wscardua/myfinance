# SPEC-781 — Regionalização e entradas ambíguas

```yaml
{
  "id": "SPEC-781",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-281.md",
    "docs/architecture/ARQ-11-clients.md",
    "docs/adr/ADR-282.md",
    "docs/adr/ADR-283.md",
    "docs/adr/ADR-284.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "desktop"
  ],
  "tarefas": {
    "TASK-0781": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-281",
    "ADR-282",
    "ADR-283",
    "ADR-284"
  ],
  "requisitos": {
    "FR-001": "ADR-281 · Na V1.0, disponibilizar as interfaces do desktop e do portal administrativo somente em português brasileiro (pt-BR). Centralizar os textos da interface, as mensagens de erro e os rótulos de acessibilidade em um catálogo de traduções. Usar os códigos de negócio e mensagens seguras para apresentar erros. Outros idiomas ficam para versões futuras.",
    "FR-002": "ADR-282 · No desktop e no portal administrativo, usar o formato brasileiro por padrão. Permitir ao usuário escolher explicitamente entre Brasil e Estados Unidos. Mostrar exemplos de data e número antes da alteração. A interface permanece em português brasileiro nas duas opções.",
    "FR-003": "ADR-283 · Em campos numéricos individuais do desktop e do portal administrativo, avaliar o texto digitado ou colado segundo as convenções do Brasil e dos Estados Unidos. Comparar os valores decimais exatos antes de formatá-los. A preferência regional orienta a apresentação das alternativas.",
    "FR-004": "ADR-284 · Nos campos individuais de data do desktop e do portal administrativo, avaliar as datas digitadas ou coladas segundo as convenções do Brasil e dos Estados Unidos. Quando as duas leituras forem válidas e distintas, exibir ambas com o mês por extenso em português, sem pré-seleção. Bloquear o salvamento até o usuário escolher uma data ou corrigir a entrada."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Internacionalização do desktop e do portal administrativo.",
      "esperado": "Conferir textos, erros e rótulos acessíveis em pt-BR nos dois clientes, sem chaves de tradução expostas."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Formato regional selecionável na V1.0.",
      "esperado": "Conferir o padrão brasileiro, os exemplos antes da escolha e a manutenção dos textos em português ao alternar os formatos nos dois clientes."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Escolha explícita para números com separadores ambíguos.",
      "esperado": "Digitar e colar 1.234 e 1,234 em um campo de BTC nos dois formatos regionais. Conferir as duas quantidades exatas, a ausência de pré-seleção e o bloqueio até a escolha."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Escolha explícita para datas ambíguas digitadas ou coladas.",
      "esperado": "Repetir os exemplos nos dois formatos regionais e conferir a ausência de pré-seleção e o bloqueio após cancelar uma escolha pendente."
    }
  },
  "arquiteturas": [
    "ARQ-11.46",
    "ARQ-11.47",
    "ARQ-11.48",
    "ARQ-11.49"
  ]
}
```

## Objetivo e limites

Verificar as decisões de regionalização e entradas ambíguas. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-281 · Verificar que o mesmo valor de USD 1234.56 aparece como US$ 1.234,56 no formato brasileiro, sem conversão para reais. Comparar o registro liquidado antes e depois da apresentação.
- ADR-281 · Conferir uma data civil na virada de mês e uma quantidade de 0,00000001 BTC com escala oito. Verificar a preservação do dia e o acesso à fração completa.
- ADR-282 · Alternar de Brasil para Estados Unidos e voltar. Comparar os exemplos acima, incluindo a quantidade integral de BTC e a mesma data civil.
- ADR-282 · Comparar os registros financeiros e os dados exportados em CSV e JSON antes e depois da troca. Verificar que a preferência não altera a precisão, a moeda, o histórico ou o dia de efeito financeiro.
- ADR-283 · Comparar 1234 e 1.234,56 com uma entrada inválida como 1..2. Conferir que somente a entrada inválida exige correção.
- ADR-283 · Alterar o texto após a escolha e verificar que a escolha anterior não resolve uma nova ambiguidade. Conferir a rejeição de frações incompatíveis pelo servidor.
- ADR-284 · Aceitar 29/02/2024 e rejeitar 29/02/2026 no cliente e no servidor.
- ADR-284 · Selecionar 3 de abril no calendário, alterar a região de exibição e conferir que o vencimento permanece em 3 de abril em dispositivos com fusos diferentes.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0781** — Revisar apps/desktop, apps/admin e packages/ui. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **desktop** — Renderer sem credencial. Expor a ação tipada pelo preload, conferir origem e argumentos no main e descartar respostas de sessão anterior.

Fontes · [ADR-281](../../adr/ADR-281.md) · [ARQ-11-clients](../../architecture/ARQ-11-clients.md) · [ADR-282](../../adr/ADR-282.md) · [ADR-283](../../adr/ADR-283.md) · [ADR-284](../../adr/ADR-284.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
