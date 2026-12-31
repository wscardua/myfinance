# SPEC-421 — UX-21 · Preferências de alertas e resumos

```yaml
{
  "id": "SPEC-421",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/21-alertas.md",
    "docs/adr/ADR-277.md",
    "docs/features/FEATURE-24.md",
    "docs/contracts/37-alertas.md",
    "docs/ux/32-alertas-planejamento.md",
    "docs/ux/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "security"
  ],
  "tarefas": {
    "TASK-0421": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-21"
  ],
  "requisitos": {
    "FR-001": "Identificar o local de aplicação de cada alerta antes de mudar a preferência.",
    "FR-002": "Verificar o limite da decisão UX-21."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Preferências de alertas e resumos no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "No exemplo, o usuário mantém o aviso de risco e o resumo semanal no aplicativo, mas deixa as notificações do sistema desativadas neste computador. A figura ilustra uma configuração possível."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Alternar preferências entre espaços.",
      "esperado": "Identificar onde cada configuração se aplica."
    }
  }
}
```

## Objetivo e limites

Verificar Preferências de alertas e resumos conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

No exemplo, o usuário mantém o aviso de risco e o resumo semanal no aplicativo, mas deixa as notificações do sistema desativadas neste computador. A figura ilustra uma configuração possível.

Para o espaço, consultar e gravar em Automation as preferências do usuário autenticado com versão esperada e chave de intenção. Oferecer resumo desativado, semanal ou mensal. Manter alertas urgentes independentes. Aplicar a RN-04.01 ao risco de saldo negativo, com pré-alerta opcional desativado inicialmente.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0421** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [21-alertas](../../ux/21-alertas.md) · [ADR-277](../../adr/ADR-277.md) · [FEATURE-24](../../features/FEATURE-24.md) · [37-alertas](../../contracts/37-alertas.md) · [32-alertas-planejamento](../../ux/32-alertas-planejamento.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
