# SPEC-001 — Inicialização local do backend

```yaml
{
  "id": "SPEC-001",
  "versao": "0.2.0",
  "estado": "revisao",
  "entrega": "V0.1",
  "fontes": [
    "docs/architecture/ARQ-01-solution.md",
    "docs/architecture/ARQ-02-backend.md",
    "docs/adr/ADR-001.md",
    "docs/adr/ADR-002.md",
    "docs/development/INDEX.md",
    "docs/architecture/REVIEW.md",
    "ci/README.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "operations"
  ],
  "tarefas": {
    "TASK-0001": "planejada"
  },
  "pendencias": [],
  "decisoes": [],
  "requisitos": {
    "FR-001": "Iniciar o servidor modular local sem provedor de IA nem credenciais externas.",
    "NFR-001": "Encerrar o servidor liberando os recursos locais.",
    "FR-003": "Recusar conflito de porta.",
    "FR-004": "Desfazer início parcial.",
    "FR-005": "Restringir a exposição local."
  },
  "cenarios": {
    "CT-001": {
      "rev": 2,
      "cobre": [
        "FR-001"
      ],
      "acao": "Em ambiente limpo, negar tráfego externo e iniciar o comando proposto.",
      "esperado": "Código ainda em execução, READY uma vez, conexão local aceita na porta indicada e nenhuma tentativa externa."
    },
    "CT-002": {
      "rev": 2,
      "cobre": [
        "NFR-001"
      ],
      "acao": "Após READY, testar SIGINT e SIGTERM em processos independentes. Reabrir a porta indicada.",
      "esperado": "Cada filho termina com 0, sem tarefas órfãs, e o novo processo consegue escutar."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Reservar uma porta e solicitá-la explicitamente.",
      "esperado": "Falha sem READY. O processo que já possuía a porta continua disponível."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Injetar falha no próximo passo após o bind e antes de READY. Repetir na mesma porta sem a falha.",
      "esperado": "Primeira execução termina em erro sem sinal de prontidão. A segunda inicia normalmente."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Solicitar 0.0.0.0 e depois uma porta fora de 0 a 65535.",
      "esperado": "Ambas as configurações falham antes do bind, sem imprimir variáveis privadas."
    }
  }
}
```

## Objetivo e limites

Iniciar o monólito modular Python com uv em loopback. A interface abaixo é uma proposta local reversível. Exclui autenticação, dados persistentes, clientes e RPCs de negócio.

## Fluxo e invariantes

Em backend, executar `uv sync --locked` e `uv run --locked python -m finance.processes.server --host 127.0.0.1 --port 0`. Validar a configuração antes do bind. A porta 0 solicita uma porta livre. Após o início efetivo do listener, escrever em stdout uma única linha `READY 127.0.0.1 <porta>` com a porta resolvida e flush. Em erro, fechar em ordem inversa, emitir motivo seguro em stderr e sair com código não zero.

Ao receber SIGINT ou SIGTERM, parar de aceitar trabalho, aguardar o encerramento das tarefas próprias, fechar o listener e liberar recursos mesmo após inicialização parcial. Proposta de limite local de 10 s por espera no teste. No timeout, falhar e eliminar o processo filho.

## Aceite e dados sintéticos

Não simular o processo, os sinais ou o socket. Usar um diretório temporário por caso e coletar stdout e stderr separadamente.

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0001** — Criar backend/pyproject.toml, uv.lock, src/finance/processes/server.py, composição em bootstrap e testes de processo em backend/tests. Executar Ruff, Pyright e Pytest. Integrar com SPEC-004 no mesmo incremento, sem aprovar a CI enquanto faltar o teste real de migração.

- **operations** — Usar apenas ambiente local, sem publicar. Registrar saída, falhas e recuperação sem segredos ou conteúdo privado. Encerrar os processos criados pelo ensaio.

Fontes · [ARQ-01-solution](../../architecture/ARQ-01-solution.md) · [ARQ-02-backend](../../architecture/ARQ-02-backend.md) · [ADR-001](../../adr/ADR-001.md) · [ADR-002](../../adr/ADR-002.md) · [INDEX](../../development/INDEX.md) · [REVIEW](../../architecture/REVIEW.md) · [README](../../../ci/README.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.2.0 · 31/12/2026 · Proposta para revisão. CT-001 e CT-002 passam à revisão 2 com sinais observáveis. Acrescentados ensaios de falha. Mantida a TASK-0001.

0.1.0 · 31/12/2026 · Piloto documental. Refinar o contrato do processo. Preservar o escopo local e revisar CT-001 e CT-002 ao detalhar a observação.
