# SPEC-414 — UX-14 · Consulta de criptoativos em várias carteiras

```yaml
{
  "id": "SPEC-414",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/14-criptoativos.md",
    "docs/adr/ADR-049.md",
    "docs/features/FEATURE-32.md",
    "docs/contracts/10-carteira.md",
    "docs/ux/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "security"
  ],
  "tarefas": {
    "TASK-0414": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-14"
  ],
  "requisitos": {
    "FR-001": "Mostrar cada posição consolidada e expandir para consultar a distribuição por carteira.",
    "FR-002": "Verificar o limite da decisão UX-14."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Consulta de criptoativos em várias carteiras no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "No exemplo fictício, a posição de 0,0500 BTC reúne 0,0300 BTC na corretora e 0,0200 BTC na carteira pessoal. As linhas de detalhe explicam a posição e não entram novamente no total. O orgfin4u acompanha o patrimônio sem custodiar ativos."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Expandir ativo em duas carteiras.",
      "esperado": "Consolidação não duplica quantidades."
    }
  }
}
```

## Objetivo e limites

Verificar Consulta de criptoativos em várias carteiras conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

No exemplo fictício, a posição de 0,0500 BTC reúne 0,0300 BTC na corretora e 0,0200 BTC na carteira pessoal. As linhas de detalhe explicam a posição e não entram novamente no total. O orgfin4u acompanha o patrimônio sem custodiar ativos.

Usar a PB-10 para o resumo e as posições. Usar GetValuationBreakdown em Financial por espaço, avaliação, agrupamento, ativo ou carteira e página. Manter a seleção explícita e o mesmo corte ao alternar. Revalidar todo o escopo a cada consulta.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0414** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [14-criptoativos](../../ux/14-criptoativos.md) · [ADR-049](../../adr/ADR-049.md) · [FEATURE-32](../../features/FEATURE-32.md) · [10-carteira](../../contracts/10-carteira.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
