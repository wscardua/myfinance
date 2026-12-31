# SPEC-010 — Suporte direto e sugestões

```yaml
{
  "id": "SPEC-010",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "V0.1",
  "fontes": [
    "docs/features/FEATURE-30.md",
    "docs/features/FEATURE-31.md",
    "docs/ux/19-suporte.md",
    "docs/ux/01-area-de-trabalho.md",
    "docs/contracts/20-solicitacoes.md",
    "docs/data-model/19-auditoria.md",
    "docs/adr/ADR-345.md",
    "docs/adr/ADR-234.md",
    "docs/development/INDEX.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/V01.md",
    "docs/contracts/COVERAGE.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [
    "REL-011",
    "REL-012",
    "REL-013",
    "REL-014",
    "REL-015",
    "REL-016"
  ],
  "extensoes": [
    "security",
    "contracts",
    "ux",
    "database"
  ],
  "tarefas": {
    "TASK-0010": "bloqueada"
  },
  "pendencias": [
    "Fechar contratos de notas e auditoria administrativa, limites de texto e matriz de ações por situação."
  ],
  "decisoes": [],
  "requisitos": {
    "FR-001": "Atender sem atribuição.",
    "FR-002": "Manter canais separados.",
    "FR-003": "Revogar acesso.",
    "FR-004": "Proteger correções."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Abrir chamado, responder pelo portal, perder a resposta e consultar a chave.",
      "esperado": "Uma mensagem visível ao autor no mesmo protocolo, sem revisor intermediário."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Enviar sugestão e adicionar nota privada a chamado do mesmo autor.",
      "esperado": "Lista pessoal separa tipos. Nota não aparece ao autor e não há feedback de IA nos canais."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Repetir a leitura direta com administrador comum e geral revogado.",
      "esperado": "Sem dados do chamado, das notas ou do workspace."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Sinalizar uma nota com correção vinculada e liberar outra sinalização improcedente com justificativa.",
      "esperado": "A primeira permanece protegida e a auditoria não copia o dado sensível."
    }
  }
}
```

## Objetivo e limites

Autor acompanha seus protocolos no desktop. Só o administrador geral atua no portal.

## Fluxo e invariantes

OpenSupportTicket recebe chave, assunto, descrição e categoria e impacto opcionais. SubmitSuggestion cria outro tipo de protocolo. ListMyRequests limita ao autor. ListSupportTickets abre MY_ACTION. ReplyToTicket usa protocol 1, intent_key 2, text 3. GetReplyOutcome usa protocolo e chave.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

**Contratos, dados e experiência** · [SPEC-220](../contracts/SPEC-220.md) · [SPEC-319](../database/SPEC-319.md) · [SPEC-401](../experience/SPEC-401.md) · [SPEC-419](../experience/SPEC-419.md)

## Impacto e execução

Depende de [SPEC-005](../identity/SPEC-005.md).

**TASK-0010** — Separar autorização, projeções, notas e mensagens públicas no módulo Administration. Após SPEC-005, conferir auditoria pelo protocolo, sem texto sensível ou credenciais.

- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.
- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.

Fontes · [FEATURE-30](../../features/FEATURE-30.md) · [FEATURE-31](../../features/FEATURE-31.md) · [19-suporte](../../ux/19-suporte.md) · [01-area-de-trabalho](../../ux/01-area-de-trabalho.md) · [20-solicitacoes](../../contracts/20-solicitacoes.md) · [19-auditoria](../../data-model/19-auditoria.md) · [ADR-345](../../adr/ADR-345.md) · [ADR-234](../../adr/ADR-234.md) · [INDEX](../../development/INDEX.md) · [REVIEW](../../architecture/REVIEW.md) · [V01](../../roadmap/V01.md) · [COVERAGE](../../contracts/COVERAGE.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
