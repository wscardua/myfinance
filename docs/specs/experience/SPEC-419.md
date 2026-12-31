# SPEC-419 — UX-19 · Lista de suporte do administrador geral

```yaml
{
  "id": "SPEC-419",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/19-suporte.md",
    "docs/adr/ADR-326.md",
    "docs/adr/ADR-334.md",
    "docs/adr/ADR-345.md",
    "docs/features/FEATURE-31.md",
    "docs/contracts/20-solicitacoes.md",
    "docs/ux/01-area-de-trabalho.md",
    "docs/ux/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "security"
  ],
  "tarefas": {
    "TASK-0419": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-19"
  ],
  "requisitos": {
    "FR-001": "Exibir chamados abertos, em atendimento ou aguardando suporte. Manter a aba “Todos” com contagem.",
    "FR-002": "Verificar o limite da decisão UX-19."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Lista de suporte do administrador geral no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Na ilustração, o administrador pode responder imediatamente aos dois chamados pendentes no painel da UX-01. A aba é um filtro sobre as seis situações. Não cria uma nova situação ou etapa de atendimento."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Alternar Minha ação e Todos.",
      "esperado": "Listar três situações na primeira visão e seis na segunda."
    }
  }
}
```

## Objetivo e limites

Verificar Lista de suporte do administrador geral conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Na ilustração, o administrador pode responder imediatamente aos dois chamados pendentes no painel da UX-01. A aba é um filtro sobre as seis situações. Não cria uma nova situação ou etapa de atendimento.

Na PB-20, usar ListSupportTickets com filtro de ação ou todos e página. Derivar o administrador da sessão. Retornar contagens autorizadas por situação, protocolo, situação, impacto informado, prioridade e espera pela primeira resposta quando aplicável. Manter sugestões e feedback da IA separados.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0419** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [19-suporte](../../ux/19-suporte.md) · [ADR-326](../../adr/ADR-326.md) · [ADR-334](../../adr/ADR-334.md) · [ADR-345](../../adr/ADR-345.md) · [FEATURE-31](../../features/FEATURE-31.md) · [20-solicitacoes](../../contracts/20-solicitacoes.md) · [01-area-de-trabalho](../../ux/01-area-de-trabalho.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
