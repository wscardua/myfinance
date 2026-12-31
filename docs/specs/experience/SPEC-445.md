# SPEC-445 — UX-45 · Alteração da moeda de referência

```yaml
{
  "id": "SPEC-445",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/45-moeda-referencia.md",
    "docs/adr/ADR-035.md",
    "docs/adr/ADR-036.md",
    "docs/data-model/08-cotacoes.md",
    "docs/contracts/17-configuracao.md",
    "docs/contracts/31-cotacoes.md",
    "docs/ux/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "security"
  ],
  "tarefas": {
    "TASK-0445": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-45"
  ],
  "requisitos": {
    "FR-001": "Mostrar a cobertura, as posições sem conversão e o subtotal antes de confirmar.",
    "FR-002": "Verificar o limite da decisão UX-45."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Alteração da moeda de referência no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Aplicar o tratamento de lacunas do ADR-036 também à prévia. Permitir consultar a moeda sem alterar o padrão ou informar uma cotação quando autorizado."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Mudar moeda com posição sem preço.",
      "esperado": "Mostrar cobertura e ausência antes da confirmação."
    }
  }
}
```

## Objetivo e limites

Verificar Alteração da moeda de referência conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Aplicar o tratamento de lacunas do ADR-036 também à prévia. Permitir consultar a moeda sem alterar o padrão ou informar uma cotação quando autorizado.

Distinguir a consulta pessoal da mudança para todo o espaço. Mostrar referência atual, nova moeda habilitada, data e alcance da prévia. Calcular no servidor apenas com recursos autorizados, sem revelar lacunas de terceiros.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0445** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [45-moeda-referencia](../../ux/45-moeda-referencia.md) · [ADR-035](../../adr/ADR-035.md) · [ADR-036](../../adr/ADR-036.md) · [08-cotacoes](../../data-model/08-cotacoes.md) · [17-configuracao](../../contracts/17-configuracao.md) · [31-cotacoes](../../contracts/31-cotacoes.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
