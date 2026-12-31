# SPEC-439 — UX-39 · Revisão de lembretes após mudança documental

```yaml
{
  "id": "SPEC-439",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/39-lembretes-documentais.md",
    "docs/adr/ADR-123.md",
    "docs/adr/ADR-133.md",
    "docs/contracts/34-revisao-documental.md",
    "docs/contracts/37-alertas.md",
    "docs/ux/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "security"
  ],
  "tarefas": {
    "TASK-0439": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-39"
  ],
  "requisitos": {
    "FR-001": "Suspender o aviso com data questionada e emitir um aviso privado para revisar o evento assim que a divergência for identificada.",
    "FR-002": "Verificar o limite da decisão UX-39."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Revisão de lembretes após mudança documental no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Reunir as fontes autorizadas na mesma revisão e oferecer “Manter data”, “Alterar data” e “Cancelar lembrete”. Mostrar a antecedência e a próxima entrega antes de confirmar. Nenhuma sugestão altera a agenda automaticamente."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Questionar a data do lembrete.",
      "esperado": "Suspender o aviso afetado até revisão."
    }
  }
}
```

## Objetivo e limites

Verificar Revisão de lembretes após mudança documental conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Reunir as fontes autorizadas na mesma revisão e oferecer “Manter data”, “Alterar data” e “Cancelar lembrete”. Mostrar a antecedência e a próxima entrega antes de confirmar. Nenhuma sugestão altera a agenda automaticamente.

Documents verifica a relação entre o evento e as fontes conforme os perfis documentais. Uma nova versão ou mudança da referência de busca não comprova alteração de vigência. Exigir evidência vinculada ao mesmo evento. Tratar leituras incertas como pendência de conferência.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0439** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [39-lembretes-documentais](../../ux/39-lembretes-documentais.md) · [ADR-123](../../adr/ADR-123.md) · [ADR-133](../../adr/ADR-133.md) · [34-revisao-documental](../../contracts/34-revisao-documental.md) · [37-alertas](../../contracts/37-alertas.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
