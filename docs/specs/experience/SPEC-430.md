# SPEC-430 — UX-30 · Disponibilidade do assistente e cotas de IA

```yaml
{
  "id": "SPEC-430",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/30-cotas-ia.md",
    "docs/adr/ADR-063.md",
    "docs/data-model/16-consumo-ia.md",
    "docs/data-model/20-configuracoes.md",
    "docs/ux/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "security"
  ],
  "tarefas": {
    "TASK-0430": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-30"
  ],
  "requisitos": {
    "FR-001": "Limitar o consumo conjunto das automações opcionais a uma parte da cota. Pedidos diretos podem usar todo o saldo disponível.",
    "FR-002": "Verificar o limite da decisão UX-30."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Disponibilidade do assistente e cotas de IA no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "O administrador geral define o teto das automações dentro das cotas existentes. A decisão não aumenta orçamento ou garante atendimento se outro limite for atingido. Medir o uso antes de fixar valores conforme a L15."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Consumir a margem das automações.",
      "esperado": "Preservar a parcela reservada ao uso pessoal."
    }
  }
}
```

## Objetivo e limites

Verificar Disponibilidade do assistente e cotas de IA conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

O administrador geral define o teto das automações dentro das cotas existentes. A decisão não aumenta orçamento ou garante atendimento se outro limite for atingido. Medir o uso antes de fixar valores conforme a L15.

Classificar a origem no servidor pela intenção autorizada. Uma ação direta mantém a origem ao passar por um worker ou retomar uma tarefa. Uma execução agendada continua automática mesmo se a rotina tiver sido criada pelo usuário. Rejeitar classificação fornecida pelo modelo ou cliente como prova de prioridade.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0430** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [30-cotas-ia](../../ux/30-cotas-ia.md) · [ADR-063](../../adr/ADR-063.md) · [16-consumo-ia](../../data-model/16-consumo-ia.md) · [20-configuracoes](../../data-model/20-configuracoes.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
