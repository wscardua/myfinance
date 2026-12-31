# SPEC-239 — PB-39 · Ativação conjunta de rotas de IA e cotas

```yaml
{
  "id": "SPEC-239",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/contracts/39-ativacao.md",
    "docs/adr/ADR-060.md",
    "docs/adr/ADR-388.md",
    "docs/data-model/16-consumo-ia.md",
    "docs/data-model/20-configuracoes.md",
    "docs/ux/30-cotas-ia.md",
    "docs/contracts/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "contracts",
    "security"
  ],
  "tarefas": {
    "TASK-0239": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "PB-39"
  ],
  "requisitos": {
    "FR-001": "Revisar a rota e as cotas relacionadas e ativar todas as versões selecionadas na mesma transação.",
    "FR-002": "Verificar o limite da decisão PB-39."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Ativação conjunta de rotas de IA e cotas no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Se o administrador geral mudar o modelo usado em uma tarefa e ajustar seus limites de consumo, mostrar as versões atuais e propostas, o ambiente e o impacto sobre a disponibilidade. Se uma versão perder a aprovação, preservar o conjunto vigente. Manter edições independentes disponíveis separadamente."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Invalidar cota durante a revisão da rota.",
      "esperado": "Nenhuma ativação parcial."
    }
  }
}
```

## Objetivo e limites

Verificar Ativação conjunta de rotas de IA e cotas conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Se o administrador geral mudar o modelo usado em uma tarefa e ajustar seus limites de consumo, mostrar as versões atuais e propostas, o ambiente e o impacto sobre a disponibilidade. Se uma versão perder a aprovação, preservar o conjunto vigente. Manter edições independentes disponíveis separadamente.

A suspensão emergencial de uma rota continua imediata e independente. A publicação não aprova modelos, contrata serviços ou amplia o orçamento por conta própria. Respeitar a governança de custos. Uma nova política preserva o consumo e as reservas do período. Se o teto for inferior ao comprometido, bloquear novas reservas e mostrar essa consequência antes da confirmação.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0239** — Conferir contracts/proto, adaptador gRPC do domínio e clientes gerados com o mapa de cobertura. Testar o pedido válido, presença dos campos, erro e retomada na mesma versão.

- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [39-ativacao](../../contracts/39-ativacao.md) · [ADR-060](../../adr/ADR-060.md) · [ADR-388](../../adr/ADR-388.md) · [16-consumo-ia](../../data-model/16-consumo-ia.md) · [20-configuracoes](../../data-model/20-configuracoes.md) · [30-cotas-ia](../../ux/30-cotas-ia.md) · [REVIEW](../../contracts/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
