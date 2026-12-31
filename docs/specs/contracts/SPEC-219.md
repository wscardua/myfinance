# SPEC-219 — PB-19 · Recuperação de tarefas e notificações

```yaml
{
  "id": "SPEC-219",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/contracts/19-reconexao.md",
    "docs/adr/ADR-146.md",
    "docs/adr/ADR-154.md",
    "docs/adr/ADR-194.md",
    "docs/adr/ADR-259.md",
    "docs/adr/ADR-277.md",
    "docs/adr/ADR-308.md",
    "docs/adr/ADR-309.md",
    "docs/adr/ADR-316.md",
    "docs/architecture/ARQ-03-grpc.md",
    "docs/architecture/ARQ-09-events.md",
    "docs/data-model/18-filas.md",
    "docs/contracts/01-gravacoes.md",
    "docs/contracts/03-paginacao.md",
    "docs/contracts/37-alertas.md",
    "docs/contracts/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "contracts",
    "security"
  ],
  "tarefas": {
    "TASK-0219": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "PB-19"
  ],
  "requisitos": {
    "FR-001": "Mostrar o estado atual das tarefas e recuperar individualmente notificações e pendências relevantes.",
    "FR-002": "Verificar o limite da decisão PB-19."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Recuperação de tarefas e notificações no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Recuperar o estado atual das tarefas e as notificações relevantes individualmente. Ao reconectar, revalidar a sessão e os recursos, atualizar a consulta ativa e recuperar pendências autorizadas. A recuperação é somente leitura. Nunca iniciar, cancelar ou repetir tarefas por causa da reconexão. Verificar gravações incertas pela PB-01."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Reconectar com evento antigo.",
      "esperado": "Estado vigente prevalece sem duplicar a gravação."
    }
  }
}
```

## Objetivo e limites

Verificar Recuperação de tarefas e notificações conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Recuperar o estado atual das tarefas e as notificações relevantes individualmente. Ao reconectar, revalidar a sessão e os recursos, atualizar a consulta ativa e recuperar pendências autorizadas. A recuperação é somente leitura. Nunca iniciar, cancelar ou repetir tarefas por causa da reconexão. Verificar gravações incertas pela PB-01.

Chamadas de Automation. Usar os tipos comuns. Campos obrigatórios salvo indicação contrária. Derivar usuário e sessão no servidor.

**Amostra de mensagens da referência**

- GetJob e WatchJob · 1 · workspace_id e 2 · job_id strings UUID · Para tarefas do workspace, devolver JobState atual. WatchJob mantém o fluxo do servidor e envia revisões posteriores sem lacuna entre leitura e assinatura.
- JobState · 1 · job_id string UUID, 2 · revision int64 positiva, 3 · state enum, 4 · progress_code string, 5 · pending_action_id string UUID opcional · Identificar revisão humana pendente. Distinguir pedido de cancelamento de parada confirmada conforme o ADR-154.
- WatchNotifications · 1 · scope enum, 2 · workspace_id string UUID condicional, 3 · resume_cursor string opcional · Separar avisos pessoais dos avisos do workspace. Exigir o identificador somente para o segundo escopo. Emitir NotificationEvent por fluxo do servidor.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0219** — Conferir contracts/proto, adaptador gRPC do domínio e clientes gerados com o mapa de cobertura. Testar o pedido válido, presença dos campos, erro e retomada na mesma versão.

- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [19-reconexao](../../contracts/19-reconexao.md) · [ADR-146](../../adr/ADR-146.md) · [ADR-154](../../adr/ADR-154.md) · [ADR-194](../../adr/ADR-194.md) · [ADR-259](../../adr/ADR-259.md) · [ADR-277](../../adr/ADR-277.md) · [ADR-308](../../adr/ADR-308.md) · [ADR-309](../../adr/ADR-309.md) · [ADR-316](../../adr/ADR-316.md) · [ARQ-03-grpc](../../architecture/ARQ-03-grpc.md) · [ARQ-09-events](../../architecture/ARQ-09-events.md) · [18-filas](../../data-model/18-filas.md) · [01-gravacoes](../../contracts/01-gravacoes.md) · [03-paginacao](../../contracts/03-paginacao.md) · [37-alertas](../../contracts/37-alertas.md) · [REVIEW](../../contracts/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
