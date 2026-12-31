# SPEC-408 — UX-08 · Pagamento ou recebimento abaixo do valor em aberto

```yaml
{
  "id": "SPEC-408",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/08-diferenca.md",
    "docs/adr/ADR-038.md",
    "docs/features/FEATURE-08.md",
    "docs/data-model/09-compromissos.md",
    "docs/contracts/09-liquidacoes.md",
    "docs/ux/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "security"
  ],
  "tarefas": {
    "TASK-0408": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-08"
  ],
  "requisitos": {
    "FR-001": "Informar quanto entrou ou saiu. Se o montante for menor, perguntar o destino da diferença.",
    "FR-002": "Verificar o limite da decisão UX-08."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Pagamento ou recebimento abaixo do valor em aberto no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Começar sem escolha marcada. A ilustração mostra a tela após a escolha do usuário. Nos recebimentos, oferecer “Ainda tenho a receber” e “Concedi desconto”, além de outra composição. Permitir corrigir o valor antes de revisar."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Informar pagamento divergente.",
      "esperado": "Pedir destino da diferença sem pré-seleção."
    }
  }
}
```

## Objetivo e limites

Verificar Pagamento ou recebimento abaixo do valor em aberto conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Começar sem escolha marcada. A ilustração mostra a tela após a escolha do usuário. Nos recebimentos, oferecer “Ainda tenho a receber” e “Concedi desconto”, além de outra composição. Permitir corrigir o valor antes de revisar.

O motor financeiro calcula a diferença na moeda do compromisso. Se o valor mudar, refazer a comparação e limpar a decisão anterior. Exigir destinação explícita antes da confirmação. Manter valores protegidos conforme a preferência de privacidade e permitir seleção pelo teclado e anunciar as opções ao leitor de tela.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0408** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [08-diferenca](../../ux/08-diferenca.md) · [ADR-038](../../adr/ADR-038.md) · [FEATURE-08](../../features/FEATURE-08.md) · [09-compromissos](../../data-model/09-compromissos.md) · [09-liquidacoes](../../contracts/09-liquidacoes.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
