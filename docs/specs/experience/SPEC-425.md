# SPEC-425 — UX-25 · Paleta compartilhada nos temas claro e escuro

```yaml
{
  "id": "SPEC-425",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/25-paleta.md",
    "docs/adr/ADR-237.md",
    "docs/adr/ADR-238.md",
    "docs/adr/ADR-240.md",
    "docs/adr/ADR-241.md",
    "docs/adr/ADR-242.md",
    "docs/ux/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "security"
  ],
  "tarefas": {
    "TASK-0425": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-25"
  ],
  "requisitos": {
    "FR-001": "Adotar a paleta azul-marinho para os dois clientes. Manter os tons ajustáveis conforme os testes de legibilidade. Fonte da comparação.",
    "FR-002": "Verificar o limite da decisão UX-25."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Paleta compartilhada nos temas claro e escuro no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Manter sinal e moeda nos saldos. No fluxo de caixa, usar linha contínua para o realizado e tracejada para o provável. Para os cenários opcionais, usar traço e ponto para o otimista e pontos para o pessimista. Preservar legenda, marcador de referência, moeda, escala e tabela acessível. A figura compara cores e não especifica o gráfico."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Trocar para tema escuro.",
      "esperado": "Estado continua identificável sem depender só da cor."
    }
  }
}
```

## Objetivo e limites

Verificar Paleta compartilhada nos temas claro e escuro conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Adotar a paleta azul-marinho para os dois clientes. Manter os tons ajustáveis conforme os testes de legibilidade. Fonte da comparação.

Manter sinal e moeda nos saldos. No fluxo de caixa, usar linha contínua para o realizado e tracejada para o provável. Para os cenários opcionais, usar traço e ponto para o otimista e pontos para o pessimista. Preservar legenda, marcador de referência, moeda, escala e tabela acessível. A figura compara cores e não especifica o gráfico.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0425** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [25-paleta](../../ux/25-paleta.md) · [ADR-237](../../adr/ADR-237.md) · [ADR-238](../../adr/ADR-238.md) · [ADR-240](../../adr/ADR-240.md) · [ADR-241](../../adr/ADR-241.md) · [ADR-242](../../adr/ADR-242.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
