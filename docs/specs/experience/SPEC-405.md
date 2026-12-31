# SPEC-405 — UX-05 · Saldo inicial da primeira conta

```yaml
{
  "id": "SPEC-405",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/05-saldo-inicial.md",
    "docs/adr/ADR-042.md",
    "docs/features/FEATURE-02.md",
    "docs/data-model/05-contas.md",
    "docs/contracts/07-importacoes.md",
    "docs/contracts/17-configuracao.md",
    "docs/contracts/38-abertura-cripto.md",
    "docs/ux/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "security"
  ],
  "tarefas": {
    "TASK-0405": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-05"
  ],
  "requisitos": {
    "FR-001": "Mostrar o início do controle e oferecer ajuste para incluir histórico anterior.",
    "FR-002": "Verificar o limite da decisão UX-05."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Saldo inicial da primeira conta no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "No exemplo ilustrado, os R$ 1.200,00 são o saldo de abertura de dezembro e ficam fora das receitas. Uma compra de R$ 50 em 1º de dezembro reduz o saldo para R$ 1.150,00. Uma compra de novembro já considerada na abertura não deve ser descontada novamente."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Mudar o início do controle.",
      "esperado": "Solicitar saldo correspondente à nova data."
    }
  }
}
```

## Objetivo e limites

Verificar Saldo inicial da primeira conta conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

No exemplo ilustrado, os R$ 1.200,00 são o saldo de abertura de dezembro e ficam fora das receitas. Uma compra de R$ 50 em 1º de dezembro reduz o saldo para R$ 1.150,00. Uma compra de novembro já considerada na abertura não deve ser descontada novamente.

Para incluir novembro, voltar ao campo de data e solicitar o saldo correspondente ao novo início. Preservar o rascunho anterior até a substituição confirmada. Não projetar um saldo histórico a partir do saldo atual.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0405** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [05-saldo-inicial](../../ux/05-saldo-inicial.md) · [ADR-042](../../adr/ADR-042.md) · [FEATURE-02](../../features/FEATURE-02.md) · [05-contas](../../data-model/05-contas.md) · [07-importacoes](../../contracts/07-importacoes.md) · [17-configuracao](../../contracts/17-configuracao.md) · [38-abertura-cripto](../../contracts/38-abertura-cripto.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
