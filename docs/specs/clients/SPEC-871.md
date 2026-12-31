# SPEC-871 — Retomada da configuração

```yaml
{
  "id": "SPEC-871",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-371.md",
    "docs/architecture/ARQ-11-clients.md",
    "docs/adr/ADR-372.md",
    "docs/adr/ADR-373.md",
    "docs/adr/ADR-374.md",
    "docs/adr/ADR-375.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "desktop"
  ],
  "tarefas": {
    "TASK-0871": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-371",
    "ADR-372",
    "ADR-373",
    "ADR-374",
    "ADR-375"
  ],
  "requisitos": {
    "FR-001": "ADR-371 · Na V1.0, manter “Continuar configuração” nas configurações do espaço pessoal enquanto houver progresso pendente. Oferecer também um lembrete discreto no dashboard, sem bloquear o uso do aplicativo. Mostrar o lembrete apenas ao titular do progresso no espaço pessoal correspondente. Removê-lo automaticamente quando a configuração for concluída. Abrir atalhos para etapas opcionais depois da conclusão não reativa o lembrete. Etapas opcionais puladas não contam como pendências para exibir o lembrete.",
    "FR-002": "ADR-372 · Na V1.0, ao selecionar “Dispensar” no lembrete de configuração inicial, registrar a preferência no servidor por usuário e espaço pessoal, separadamente do progresso privado. Respeitar a dispensa nas próximas sessões e nos demais dispositivos para a mesma configuração pendente.",
    "FR-003": "ADR-373 · Na V1.0, ao escolher “Continuar configuração” pelo dashboard ou pelas configurações do espaço pessoal, abrir a próxima etapa indicada pelo servidor. Na mesma tela, apresentar um resumo compacto adaptado aos objetivos do usuário. Permitir continuar diretamente ou escolher “Revisar escolhas” para consultar e corrigir respostas anteriores.",
    "FR-004": "ADR-374 · Na V1.0, manter cada etapa opcional que o usuário decidiu pular no resumo do progresso com o rótulo “Pulada · opcional” e a ação “Retomar”. Separar essas etapas das pendências tanto no formulário manual quanto no assistente.",
    "FR-005": "ADR-375 · Na V1.0, após concluir a configuração inicial, manter o acesso pelo menu principal e oferecer a seção “Configurações opcionais” em “Configurações → Espaço financeiro”. Oferecer também o acesso pelo resumo de conclusão quando houver etapas opcionais disponíveis. Listar as etapas puladas pelo titular no espaço pessoal. Para cada etapa ainda não configurada e autorizada, oferecer “Configurar” como atalho para a funcionalidade correspondente."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Retomada da configuração inicial pelo dashboard.",
      "esperado": "Interromper a configuração e abrir o dashboard. Conferir que o aplicativo permanece utilizável e que outro usuário ou workspace não recebe o lembrete."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Dispensa do lembrete de configuração entre sessões e dispositivos.",
      "esperado": "Dispensar no notebook, iniciar nova sessão e abrir o mesmo espaço em outro dispositivo. Conferir a ausência do aviso e a disponibilidade de “Continuar configuração”."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Resumo do progresso ao retomar a configuração inicial.",
      "esperado": "Retomar pelos dois caminhos e conferir que o resumo acompanha a próxima etapa sem exigir confirmação intermediária."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Etapas opcionais puladas na configuração inicial.",
      "esperado": "Pular metas e manter outra etapa em andamento. Conferir o rótulo de metas e verificar que apenas a outra etapa continua pendente."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Acesso às etapas opcionais após concluir a configuração.",
      "esperado": "Pular metas e concluir a configuração. Abrir “Configurar” na seção de opcionais e verificar o acesso à área de metas, sem criar registros nem reativar o lembrete."
    }
  },
  "arquiteturas": [
    "ARQ-11.136",
    "ARQ-11.137",
    "ARQ-11.138",
    "ARQ-11.139",
    "ARQ-11.140"
  ]
}
```

## Objetivo e limites

Verificar as decisões de retomada da configuração. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-371 · Dispensar o aviso e retomar pelas configurações sem IA externa. Conferir o progresso preservado e a ausência de alterações financeiras sem confirmação.
- ADR-371 · Concluir a configuração e conferir a remoção automática do lembrete. Reabrir o dashboard e verificar que nenhum cadastro foi duplicado.
- ADR-372 · Retomar pelas configurações com a IA externa indisponível e conferir as escolhas salvas no formulário manual.
- ADR-372 · Repetir a dispensa e conferir que nenhuma etapa foi concluída ou apagada. Verificar a recusa de leitura e alteração por outro usuário.
- ADR-373 · Comparar uma etapa preenchida em rascunho com outra já aplicada. Revisar uma escolha e conferir que nenhum cadastro ou saldo foi criado pela revisão.
- ADR-373 · Retomar manualmente sem IA externa. Confirmar que o titular recupera as escolhas válidas e que outra conta não acessa o resumo.
- ADR-374 · Concluir a configuração com uma etapa opcional pulada. Verificar que nenhum rascunho dessa etapa foi aplicado e que o lembrete desapareceu.
- ADR-374 · Retomar uma etapa pelo formulário manual com a IA externa indisponível. Conferir que a abertura não cria registros financeiros nem duplica cadastros.
- ADR-375 · Cadastrar uma meta pelo menu principal. Voltar às configurações e verificar que a etapa deixou de aparecer como não configurada.
- ADR-375 · Revogar o acesso após abrir a lista. Conferir a recusa ao usar o atalho e a ausência do item na consulta seguinte.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0871** — Revisar apps/desktop, apps/admin e packages/ui. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **desktop** — Renderer sem credencial. Expor a ação tipada pelo preload, conferir origem e argumentos no main e descartar respostas de sessão anterior.

Fontes · [ADR-371](../../adr/ADR-371.md) · [ARQ-11-clients](../../architecture/ARQ-11-clients.md) · [ADR-372](../../adr/ADR-372.md) · [ADR-373](../../adr/ADR-373.md) · [ADR-374](../../adr/ADR-374.md) · [ADR-375](../../adr/ADR-375.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
