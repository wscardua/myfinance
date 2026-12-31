# SPEC-442 — UX-42 · Simulações salvas após perda de acesso

```yaml
{
  "id": "SPEC-442",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/42-simulacoes-salvas.md",
    "docs/adr/ADR-258.md",
    "docs/features/FEATURE-16.md",
    "docs/data-model/11-simulacoes.md",
    "docs/contracts/13-projecoes.md",
    "docs/ux/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "security"
  ],
  "tarefas": {
    "TASK-0442": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-42"
  ],
  "requisitos": {
    "FR-001": "Oferecer “Criar nova simulação” com as hipóteses independentes que continuam autorizadas. O usuário revisa as fontes e solicita o cálculo.",
    "FR-002": "Verificar o limite da decisão UX-42."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Simulações salvas após perda de acesso no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Exigir que a simulação e o espaço ainda estejam acessíveis. Se não for possível comprovar a independência de uma hipótese, omiti-la. Manter a criação em branco disponível."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Reabrir simulação após revogação.",
      "esperado": "Não reutilizar dados sem acesso."
    }
  }
}
```

## Objetivo e limites

Verificar Simulações salvas após perda de acesso conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Exigir que a simulação e o espaço ainda estejam acessíveis. Se não for possível comprovar a independência de uma hipótese, omiti-la. Manter a criação em branco disponível.

Revalidar permissões no servidor ao abrir, copiar, calcular e salvar. Remover dados restritos da tela e da memória local. Se o acesso à própria simulação tiver sido revogado, não oferecer cópia nem revelar sua existência.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0442** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [42-simulacoes-salvas](../../ux/42-simulacoes-salvas.md) · [ADR-258](../../adr/ADR-258.md) · [FEATURE-16](../../features/FEATURE-16.md) · [11-simulacoes](../../data-model/11-simulacoes.md) · [13-projecoes](../../contracts/13-projecoes.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
