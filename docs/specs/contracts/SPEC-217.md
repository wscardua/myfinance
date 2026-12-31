# SPEC-217 — PB-17 · Revisão da configuração inicial

```yaml
{
  "id": "SPEC-217",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/contracts/17-configuracao.md",
    "docs/adr/ADR-046.md",
    "docs/adr/ADR-070.md",
    "docs/adr/ADR-088.md",
    "docs/adr/ADR-228.md",
    "docs/adr/ADR-377.md",
    "docs/adr/ADR-378.md",
    "docs/adr/ADR-381.md",
    "docs/adr/ADR-384.md",
    "docs/adr/ADR-385.md",
    "docs/architecture/ARQ-04-data.md",
    "docs/data-model/05-contas.md",
    "docs/contracts/02-conflitos.md",
    "docs/contracts/04-compatibilidade.md",
    "docs/contracts/16-respostas.md",
    "docs/contracts/31-cotacoes.md",
    "docs/ux/04-objetivos.md",
    "docs/ux/05-saldo-inicial.md",
    "docs/ux/45-moeda-referencia.md",
    "docs/contracts/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "contracts",
    "security"
  ],
  "tarefas": {
    "TASK-0217": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "PB-17"
  ],
  "requisitos": {
    "FR-001": "Reabrir a revisão das propostas alteradas e daquelas que dependem delas. Preservar escolhas ainda válidas.",
    "FR-002": "Verificar o limite da decisão PB-17."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Revisão da configuração inicial no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Rever a proposta alterada e todas as dependências afetadas, inclusive indiretas. Preservar escolhas de revisão somente quando os dados, efeitos, permissões e dependências permanecerem válidos. Se o servidor não puder delimitar o impacto, exigir revisão completa das pendências. Toda aplicação exige confirmação explícita das versões atuais. Nenhuma escolha anterior autoriza uma gravação automática."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Trocar conta após revisão de abertura.",
      "esperado": "Saldo dependente volta à revisão."
    }
  }
}
```

## Objetivo e limites

Verificar Revisão da configuração inicial conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Rever a proposta alterada e todas as dependências afetadas, inclusive indiretas. Preservar escolhas de revisão somente quando os dados, efeitos, permissões e dependências permanecerem válidos. Se o servidor não puder delimitar o impacto, exigir revisão completa das pendências. Toda aplicação exige confirmação explícita das versões atuais. Nenhuma escolha anterior autoriza uma gravação automática.

Ao continuar, validar a seleção no servidor e salvar o rascunho na ARQ-04. “Configurar depois” permite sair sem gravar uma seleção vazia. Recalcular o roteiro com um item por step_id, preservar etapas independentes e indicar a próxima etapa pertinente, se houver. Não aplicar mudanças financeiras nem gerar memórias a partir do rascunho.

**Amostra de mensagens da referência**

- GetSetupReview · 1 · workspace_id string UUID · Retornar 1 · revision int64 positiva, 2 · items repeated SetupItem, 3 · next_step_id string opcional, 4 · objectives SetupObjectives opcional. Consultar os domínios para identificar mudanças já aplicadas.
- SetupItem · 1 · step_id string, 2 · state enum, 3 · proposal ProposalRef opcional da PB-16, 4 · needs_review bool, 5 · changed_fields repeated string · Separar progresso de preenchimento e situação da proposta. Comparar somente os campos alterados com a versão imediatamente anterior.
- SetupObjectives · 1 · objectives repeated enum · Para step_id objectives, exigir uma ou mais escolhas distintas do catálogo vigente. Recusar valores desconhecidos.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0217** — Conferir contracts/proto, adaptador gRPC do domínio e clientes gerados com o mapa de cobertura. Testar o pedido válido, presença dos campos, erro e retomada na mesma versão.

- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [17-configuracao](../../contracts/17-configuracao.md) · [ADR-046](../../adr/ADR-046.md) · [ADR-070](../../adr/ADR-070.md) · [ADR-088](../../adr/ADR-088.md) · [ADR-228](../../adr/ADR-228.md) · [ADR-377](../../adr/ADR-377.md) · [ADR-378](../../adr/ADR-378.md) · [ADR-381](../../adr/ADR-381.md) · [ADR-384](../../adr/ADR-384.md) · [ADR-385](../../adr/ADR-385.md) · [ARQ-04-data](../../architecture/ARQ-04-data.md) · [05-contas](../../data-model/05-contas.md) · [02-conflitos](../../contracts/02-conflitos.md) · [04-compatibilidade](../../contracts/04-compatibilidade.md) · [16-respostas](../../contracts/16-respostas.md) · [31-cotacoes](../../contracts/31-cotacoes.md) · [04-objetivos](../../ux/04-objetivos.md) · [05-saldo-inicial](../../ux/05-saldo-inicial.md) · [45-moeda-referencia](../../ux/45-moeda-referencia.md) · [REVIEW](../../contracts/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
