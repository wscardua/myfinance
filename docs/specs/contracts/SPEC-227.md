# SPEC-227 — PB-27 · Alterações programadas em recorrências

```yaml
{
  "id": "SPEC-227",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/contracts/27-recorrencias.md",
    "docs/adr/ADR-026.md",
    "docs/features/FEATURE-07.md",
    "docs/contracts/01-gravacoes.md",
    "docs/ux/10-recorrencias.md",
    "docs/ux/35-criacao-recorrencias.md",
    "docs/contracts/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "contracts",
    "security"
  ],
  "tarefas": {
    "TASK-0227": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "PB-27"
  ],
  "requisitos": {
    "FR-001": "Aplicar a nova regra até a posição anterior à próxima versão programada. Manter as versões seguintes.",
    "FR-002": "Verificar o limite da decisão PB-27."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Alterações programadas em recorrências no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Uma mensalidade de R$ 100 tem reajuste para R$ 130 em julho. Ao definir R$ 115 a partir de abril, mostrar “R$ 115 de abril a junho, R$ 130 a partir de julho”. Sem versão posterior, respeitar o término da série, se houver. Uma alteração individual continua sendo uma exceção."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Editar série com alteração futura já agendada.",
      "esperado": "Próxima mudança é preservada."
    }
  }
}
```

## Objetivo e limites

Verificar Alterações programadas em recorrências conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Uma mensalidade de R$ 100 tem reajuste para R$ 130 em julho. Ao definir R$ 115 a partir de abril, mostrar “R$ 115 de abril a junho, R$ 130 a partir de julho”. Sem versão posterior, respeitar o término da série, se houver. Uma alteração individual continua sendo uma exceção.

Chamadas unárias de Financial para o desktop autenticado. Aplicar os tipos comuns. Campos obrigatórios salvo indicação contrária. O recorte inicial cobre mudanças de valor fixo na moeda da série.

**Amostra de mensagens da referência**

- PreviewRecurringScheduleChange · 1 · workspace_id e 2 · series_id strings UUID, 3 · precondition EditPrecondition, 4 · action enum, 5 · start_position int64 positiva, 6 · resume_position int64 opcional · PAUSE inclui o início e exclui a posição de retorno, obrigatória, posterior e válida na série. END exige ausência de retorno. Recusar ação indefinida.
- ScheduleChangePreview · 1 · preview_id string UUID, 2 · action enum, 3 · start_position int64, 4 · resume_position int64 opcional, 5 · next_due CivilDate opcional, 6 · affected_count int64 opcional, 7 · warnings repeated string, 8 · expires_at Timestamp, 9 · can_confirm bool · Exibir o intervalo, a primeira previsão elegível, os compromissos preservados e os conflitos autorizados. Omitir contagem sem limite finito e data sem próxima previsão. Bloquear conflitos não resolvidos.
- ConfirmRecurringScheduleChange · 1 · context WriteContext, 2 · preview_id string UUID · Exigir prévia do mesmo método, titular, espaço e série. Revalidar permissões, versão, dependências e validade. Retornar 1 · series_id string UUID e 2 · version int64 positiva.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0227** — Conferir contracts/proto, adaptador gRPC do domínio e clientes gerados com o mapa de cobertura. Testar o pedido válido, presença dos campos, erro e retomada na mesma versão.

- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [27-recorrencias](../../contracts/27-recorrencias.md) · [ADR-026](../../adr/ADR-026.md) · [FEATURE-07](../../features/FEATURE-07.md) · [01-gravacoes](../../contracts/01-gravacoes.md) · [10-recorrencias](../../ux/10-recorrencias.md) · [35-criacao-recorrencias](../../ux/35-criacao-recorrencias.md) · [REVIEW](../../contracts/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
