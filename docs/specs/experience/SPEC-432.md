# SPEC-432 — UX-32 · Alertas de orçamento, metas e projetos

```yaml
{
  "id": "SPEC-432",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/32-alertas-planejamento.md",
    "docs/features/FEATURE-12.md",
    "docs/features/FEATURE-14.md",
    "docs/features/FEATURE-15.md",
    "docs/features/FEATURE-24.md",
    "docs/contracts/37-alertas.md",
    "docs/ux/21-alertas.md",
    "docs/ux/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "security"
  ],
  "tarefas": {
    "TASK-0432": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-32"
  ],
  "requisitos": {
    "FR-001": "Oferecer aviso antecipado opcional por tipo, inicialmente desligado. Se o desvio se confirmar, atualizar o mesmo alerta com a mudança de situação.",
    "FR-002": "Verificar o limite da decisão UX-32."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Alertas de orçamento, metas e projetos no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Separar “Risco previsto” de “Desvio confirmado” no texto e nos valores. A preferência do usuário vale por espaço. Manter os canais e a privacidade da UX-21. O aviso não altera limites, reservas ou compromissos."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Comparar risco previsto e confirmação.",
      "esperado": "Separar avisos e respectivas causas."
    }
  }
}
```

## Objetivo e limites

Verificar Alertas de orçamento, metas e projetos conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Separar “Risco previsto” de “Desvio confirmado” no texto e nos valores. A preferência do usuário vale por espaço. Manter os canais e a privacidade da UX-21. O aviso não altera limites, reservas ou compromissos.

Planning fornece a comparação autorizada com base nas regras do motor financeiro. Respeitar a moeda, o período e a versão do plano. Não contar compromissos liquidados duas vezes, misturar simulações ou projetar valores ausentes como zero. Se faltar uma projeção válida, continuar verificando os fatos disponíveis. Sem alvo ou limite definido, não inferir um.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0432** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [32-alertas-planejamento](../../ux/32-alertas-planejamento.md) · [FEATURE-12](../../features/FEATURE-12.md) · [FEATURE-14](../../features/FEATURE-14.md) · [FEATURE-15](../../features/FEATURE-15.md) · [FEATURE-24](../../features/FEATURE-24.md) · [37-alertas](../../contracts/37-alertas.md) · [21-alertas](../../ux/21-alertas.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
