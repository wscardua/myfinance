# SPEC-404 — UX-04 · Escolha de objetivos na configuração inicial

```yaml
{
  "id": "SPEC-404",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/04-objetivos.md",
    "docs/adr/ADR-088.md",
    "docs/adr/ADR-228.md",
    "docs/adr/ADR-371.md",
    "docs/adr/ADR-373.md",
    "docs/contracts/17-configuracao.md",
    "docs/ux/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "security"
  ],
  "tarefas": {
    "TASK-0404": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-04"
  ],
  "requisitos": {
    "FR-001": "Escolher um ou mais objetivos em uma lista e oferecer ajuda do assistente na mesma tela.",
    "FR-002": "Verificar o limite da decisão UX-04."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Escolha de objetivos na configuração inicial no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Começar sem opções pré-marcadas. A figura mostra o momento após o usuário escolher gastos e criptomoedas. Oferecer um roteiro com etapas comuns uma única vez e incluir a carteira somente como etapa sugerida. A escolha não cria lançamentos, contas ou carteiras."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Prosseguir sem objetivos.",
      "esperado": "Não salvar seleção vazia por engano."
    }
  }
}
```

## Objetivo e limites

Verificar Escolha de objetivos na configuração inicial conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Começar sem opções pré-marcadas. A figura mostra o momento após o usuário escolher gastos e criptomoedas. Oferecer um roteiro com etapas comuns uma única vez e incluir a carteira somente como etapa sugerida. A escolha não cria lançamentos, contas ou carteiras.

“Continuar” exige ao menos um objetivo. Sem seleção, orientar “Escolha um objetivo ou configure depois”. “Configurar depois” abre o dashboard e respeita a retomada opcional.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0404** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [04-objetivos](../../ux/04-objetivos.md) · [ADR-088](../../adr/ADR-088.md) · [ADR-228](../../adr/ADR-228.md) · [ADR-371](../../adr/ADR-371.md) · [ADR-373](../../adr/ADR-373.md) · [17-configuracao](../../contracts/17-configuracao.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
