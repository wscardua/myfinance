# SPEC-436 — UX-36 · Substituição de cotações manuais

```yaml
{
  "id": "SPEC-436",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/36-cotacoes-manuais.md",
    "docs/adr/ADR-019.md",
    "docs/adr/ADR-036.md",
    "docs/adr/ADR-054.md",
    "docs/features/FEATURE-29.md",
    "docs/features/FEATURE-32.md",
    "docs/data-model/08-cotacoes.md",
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
    "TASK-0436": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-36"
  ],
  "requisitos": {
    "FR-001": "Mostrar a vigência atual e a proposta lado a lado. Após confirmação, substituir apenas o trecho coincidente e preservar os demais períodos em uma única gravação.",
    "FR-002": "Verificar o limite da decisão UX-36."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Substituição de cotações manuais no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "A substituição depende de confirmação explícita do usuário autorizado. Não escolher silenciosamente a entrada mais recente. Se o conflito não puder ser delimitado com segurança, manter a referência vigente e pedir revisão."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Cancelar troca de cotação.",
      "esperado": "Manter a vigência anterior."
    }
  }
}
```

## Objetivo e limites

Verificar Substituição de cotações manuais conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

A substituição depende de confirmação explícita do usuário autorizado. Não escolher silenciosamente a entrada mais recente. Se o conflito não puder ser delimitado com segurança, manter a referência vigente e pedir revisão.

Exibir instrumento, rede aplicável, moeda, unidade, fonte, finalidade, instante de referência e vigência. Usar início inclusivo e fim exclusivo. Distinguir vigência de atualidade. Preservar o instante original de cada preço, inclusive nas partes mantidas.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0436** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [36-cotacoes-manuais](../../ux/36-cotacoes-manuais.md) · [ADR-019](../../adr/ADR-019.md) · [ADR-036](../../adr/ADR-036.md) · [ADR-054](../../adr/ADR-054.md) · [FEATURE-29](../../features/FEATURE-29.md) · [FEATURE-32](../../features/FEATURE-32.md) · [08-cotacoes](../../data-model/08-cotacoes.md) · [31-cotacoes](../../contracts/31-cotacoes.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
