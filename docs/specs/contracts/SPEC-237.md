# SPEC-237 — PB-37 · Leitura de alertas financeiros em vários dispositivos

```yaml
{
  "id": "SPEC-237",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/contracts/37-alertas.md",
    "docs/adr/ADR-111.md",
    "docs/adr/ADR-163.md",
    "docs/adr/ADR-276.md",
    "docs/adr/ADR-277.md",
    "docs/contracts/01-gravacoes.md",
    "docs/contracts/19-reconexao.md",
    "docs/contracts/34-revisao-documental.md",
    "docs/contracts/36-aprendizado.md",
    "docs/ux/21-alertas.md",
    "docs/ux/31-alertas-cripto.md",
    "docs/ux/32-alertas-planejamento.md",
    "docs/ux/39-lembretes-documentais.md",
    "docs/ux/41-gastos-incomuns.md",
    "docs/ux/43-encerramento-projetos.md",
    "docs/contracts/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "contracts",
    "security"
  ],
  "tarefas": {
    "TASK-0237": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "PB-37"
  ],
  "requisitos": {
    "FR-001": "Registrar no servidor a leitura pelo destinatário e suprimir avisos ainda não enviados da mesma revisão nos outros dispositivos.",
    "FR-002": "Verificar o limite da decisão PB-37."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Leitura de alertas financeiros em vários dispositivos no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Se o usuário abrir os detalhes de um alerta no notebook, o computador de mesa conectado deve atualizar a lista e dispensar o aviso pendente daquela revisão. Uma notificação já entregue ao sistema operacional pode continuar visível. Ao reconectar, recuperar o estado atual antes de exibir novidades."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Ler alerta em outro cliente e atualizar.",
      "esperado": "Estado de leitura é sincronizado."
    }
  }
}
```

## Objetivo e limites

Verificar Leitura de alertas financeiros em vários dispositivos conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Se o usuário abrir os detalhes de um alerta no notebook, o computador de mesa conectado deve atualizar a lista e dispensar o aviso pendente daquela revisão. Uma notificação já entregue ao sistema operacional pode continuar visível. Ao reconectar, recuperar o estado atual antes de exibir novidades.

Registrar a leitura somente quando o usuário visualizar os detalhes autorizados. Receber um evento, visualizar o aviso genérico ou abrir a lista com valores ocultos mantém a pendência.

**Amostra de mensagens da referência**

- GetFinancialAlertPreferences · 1 · workspace_id string UUID · Automation deriva o usuário da sessão, revalida o espaço e devolve FinancialAlertPreferences.
- FinancialAlertPreferences · 1 · version int64 positiva, 2 · risk_enabled bool, 3 · preventive_enabled bool, 4 · digest enum, 5 · budget_warning bool, 6 · goal_warning bool e 7 · project_warning bool · Informar o estado efetivo. Resumo OFF, WEEKLY ou MONTHLY. Pré-alerta desativado inicialmente.
- UpdateFinancialAlertPreferences · 1 · workspace_id string UUID, 2 · expected_version int64 positiva, 3 · intent_key string, 4 · risk_enabled bool, 5 · preventive_enabled bool, 6 · digest enum, 7 · budget_warning bool, 8 · goal_warning bool e 9 · project_warning bool opcionais · Exigir ao menos uma alteração explícita. Distinguir falso de campo omitido. Retornar a configuração confirmada.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0237** — Conferir contracts/proto, adaptador gRPC do domínio e clientes gerados com o mapa de cobertura. Testar o pedido válido, presença dos campos, erro e retomada na mesma versão.

- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [37-alertas](../../contracts/37-alertas.md) · [ADR-111](../../adr/ADR-111.md) · [ADR-163](../../adr/ADR-163.md) · [ADR-276](../../adr/ADR-276.md) · [ADR-277](../../adr/ADR-277.md) · [01-gravacoes](../../contracts/01-gravacoes.md) · [19-reconexao](../../contracts/19-reconexao.md) · [34-revisao-documental](../../contracts/34-revisao-documental.md) · [36-aprendizado](../../contracts/36-aprendizado.md) · [21-alertas](../../ux/21-alertas.md) · [31-alertas-cripto](../../ux/31-alertas-cripto.md) · [32-alertas-planejamento](../../ux/32-alertas-planejamento.md) · [39-lembretes-documentais](../../ux/39-lembretes-documentais.md) · [41-gastos-incomuns](../../ux/41-gastos-incomuns.md) · [43-encerramento-projetos](../../ux/43-encerramento-projetos.md) · [REVIEW](../../contracts/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
