# SPEC-441 — UX-41 · Alertas de gastos incomuns

```yaml
{
  "id": "SPEC-441",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/41-gastos-incomuns.md",
    "docs/adr/ADR-105.md",
    "docs/adr/ADR-111.md",
    "docs/features/FEATURE-23.md",
    "docs/features/FEATURE-24.md",
    "docs/contracts/37-alertas.md",
    "docs/ux/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "security"
  ],
  "tarefas": {
    "TASK-0441": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-41"
  ],
  "requisitos": {
    "FR-001": "Preservar o limite manual e oferecer comparação com o histórico pessoal da categoria, desativada por padrão.",
    "FR-002": "Verificar o limite da decisão UX-41."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Alertas de gastos incomuns no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Permitir escolher cada critério por usuário e espaço. Se ambos forem atingidos pela mesma compra, emitir um aviso com os dois motivos. Explicar a comparação e permitir desativá-la. Não apresentar uma diferença de valor como indício comprovado de fraude."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Desativar comparação histórica.",
      "esperado": "Preservar o limite manual."
    }
  }
}
```

## Objetivo e limites

Verificar Alertas de gastos incomuns conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Permitir escolher cada critério por usuário e espaço. Se ambos forem atingidos pela mesma compra, emitir um aviso com os dois motivos. Explicar a comparação e permitir desativá-la. Não apresentar uma diferença de valor como indício comprovado de fraude.

Usar despesas efetivamente reconhecidas uma vez por compra. Excluir transferências próprias, previsões, simulações e pagamentos de faturas já representados pelas compras. Não somar moedas diferentes nem repetir o aviso a cada parcela.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0441** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [41-gastos-incomuns](../../ux/41-gastos-incomuns.md) · [ADR-105](../../adr/ADR-105.md) · [ADR-111](../../adr/ADR-111.md) · [FEATURE-23](../../features/FEATURE-23.md) · [FEATURE-24](../../features/FEATURE-24.md) · [37-alertas](../../contracts/37-alertas.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
