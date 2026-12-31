# SPEC-876 — Rascunhos e fusos de exibição

```yaml
{
  "id": "SPEC-876",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-376.md",
    "docs/architecture/ARQ-11-clients.md",
    "docs/adr/ADR-377.md",
    "docs/adr/ADR-378.md",
    "docs/adr/ADR-379.md",
    "docs/adr/ADR-380.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "desktop"
  ],
  "tarefas": {
    "TASK-0876": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-376",
    "ADR-377",
    "ADR-378",
    "ADR-379",
    "ADR-380"
  ],
  "requisitos": {
    "FR-001": "ADR-376 · Ao voltar a uma etapa opcional pulada pelo menu ou pelas configurações do espaço pessoal, verificar no servidor a sessão, a titularidade do rascunho da configuração inicial e o acesso ao workspace e ao recurso. Conferir a etapa e os cadastros atuais pelo contrato do domínio responsável para evitar duplicações. Só informar a existência do rascunho ao titular autorizado se ele continuar válido e aplicável à etapa.",
    "FR-002": "ADR-377 · Manter no máximo um rascunho ativo por usuário, workspace e etapa opcional da configuração inicial. A escolha “Começar do zero” preserva o rascunho anterior. Ao salvar um novo rascunho em seu lugar, tanto pelo assistente quanto pelo formulário manual, avisar que a versão anterior deixará de estar disponível para retomada.",
    "FR-003": "ADR-378 · Na retomada de uma etapa opcional, oferecer ao titular autorizado a ação secundária “Descartar rascunho”, tanto no assistente quanto no formulário manual. Permitir o descarte sem salvar outro rascunho. Identificar a etapa e explicar que os dados daquele rascunho deixarão de estar disponíveis para retomada.",
    "FR-004": "ADR-379 · Ao oferecer a retomada de uma etapa opcional, mostrar ao titular autorizado a data e a hora do último salvamento confirmado pelo servidor para o rascunho apresentado. Aplicar a regra no assistente e no formulário manual da configuração inicial. Revalidar o acesso ao espaço e ao recurso antes de revelar a existência ou o horário do rascunho. O aviso identifica a etapa sem expor valores financeiros.",
    "FR-005": "ADR-380 · No aviso de retomada de uma etapa opcional, apresentar a data e a hora do último salvamento confirmado pelo servidor no fuso configurado no espaço financeiro. Identificar o fuso ao lado do horário. Aplicar a mesma regra no assistente e no formulário manual da configuração inicial."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Escolha entre retomar o rascunho e começar do zero.",
      "esperado": "Abrir uma meta em branco, cancelar e retomar pelo outro caminho de acesso. Conferir que os valores originais permanecem disponíveis sem criar uma meta."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Substituição confirmada do rascunho de etapa opcional.",
      "esperado": "Cancelar a substituição e retomar os dados originais. Confirmar depois e verificar que apenas o novo rascunho está disponível."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Descarte manual de rascunho de etapa opcional.",
      "esperado": "Cancelar o descarte de uma meta e retomar os dados originais. Depois, confirmar e conferir que a etapa permite começar de novo e que o orçamento em rascunho e as metas cadastradas permanecem intactos."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Data e hora do último salvamento do rascunho.",
      "esperado": "Salvar em um dispositivo e consultar em outro com o relógio desajustado. Conferir que ambos representam o mesmo instante confirmado pelo servidor."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Fuso de exibição do último salvamento do rascunho.",
      "esperado": "Consultar o mesmo rascunho em dispositivos com fusos diferentes. Com o fuso do espaço definido e o mesmo formato regional, conferir que a data, a hora e o fuso exibidos coincidem."
    }
  },
  "arquiteturas": [
    "ARQ-11.141",
    "ARQ-11.142",
    "ARQ-11.143",
    "ARQ-11.144",
    "ARQ-11.145"
  ]
}
```

## Objetivo e limites

Verificar as decisões de rascunhos e fusos de exibição. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-376 · Revogar o acesso entre a oferta e a retomada. Verificar que o servidor impede a leitura e que a oferta desaparece na consulta seguinte.
- ADR-376 · Concluir a meta em outro dispositivo antes da retomada. Conferir que o sistema reconhece o cadastro e evita duplicação.
- ADR-377 · Confirmar em dois dispositivos com a mesma versão inicial. A segunda gravação deve falhar sem apagar a primeira.
- ADR-377 · Revogar o acesso antes da confirmação e verificar que o servidor recusa a troca sem expor os dados atuais.
- ADR-378 · Alterar o rascunho em outro dispositivo antes de confirmar. Verificar que a versão mais recente continua disponível.
- ADR-378 · Revogar o acesso antes da confirmação. Verificar que o servidor recusa a operação sem expor o conteúdo.
- ADR-378 · Repetir uma solicitação já concluída após criar outro rascunho na mesma etapa. Verificar que o novo rascunho permanece disponível.
- ADR-379 · Editar sem salvar e cancelar. Verificar que o aviso mantém o horário anterior.
- ADR-379 · Salvar duas versões no mesmo minuto e tentar descartar a primeira. Conferir que o servidor protege a segunda e que a oferta é atualizada após revalidar o acesso.
- ADR-380 · Consultar um salvamento próximo da meia-noite em um espaço sem fuso. Conferir o rótulo “horário local”. Configurar um fuso em que o instante caia no dia anterior e verificar a mudança da data apresentada sem novo salvamento nem alteração de vencimentos.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0876** — Revisar apps/desktop, apps/admin e packages/ui. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **desktop** — Renderer sem credencial. Expor a ação tipada pelo preload, conferir origem e argumentos no main e descartar respostas de sessão anterior.

Fontes · [ADR-376](../../adr/ADR-376.md) · [ARQ-11-clients](../../architecture/ARQ-11-clients.md) · [ADR-377](../../adr/ADR-377.md) · [ADR-378](../../adr/ADR-378.md) · [ADR-379](../../adr/ADR-379.md) · [ADR-380](../../adr/ADR-380.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
