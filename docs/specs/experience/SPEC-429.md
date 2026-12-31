# SPEC-429 — UX-29 · Retenção dos registros de auditoria

```yaml
{
  "id": "SPEC-429",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/29-auditoria.md",
    "docs/adr/ADR-216.md",
    "docs/adr/ADR-218.md",
    "docs/adr/ADR-227.md",
    "docs/data-model/19-auditoria.md",
    "docs/ux/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "security"
  ],
  "tarefas": {
    "TASK-0429": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-29"
  ],
  "requisitos": {
    "FR-001": "Retenção para auditoria de tentativas negadas, acessos sensíveis e alterações críticas de 90, 180 e 365 dias respectivamente. Conferir finalidade e custo antes da ativação.",
    "FR-002": "Verificar o limite da decisão UX-29."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Retenção dos registros de auditoria no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Classificar cada evento pela ação e pelo resultado. Uma alteração negada entra em tentativas negadas. A leitura autorizada de um trecho de feedback registra apenas a consulta. O prazo do trecho continua independente. Não registrar documentos, mensagens, credenciais, saldos ou valores de transações."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Investigar mudança de permissão oito meses depois.",
      "esperado": "Metadados permitidos da alteração continuam disponíveis no prazo de 365 dias. Não expor conteúdo financeiro."
    }
  }
}
```

## Objetivo e limites

Verificar Retenção dos registros de auditoria conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Permite investigar, por exemplo, uma alteração de permissões identificada oito meses depois. A opção A reduz o volume armazenado e o período de exposição dos metadados pessoais. Validar finalidade, volume, custo e requisitos aplicáveis antes de ativar a política. Nenhuma opção autoriza ampliar infraestrutura.

Classificar cada evento pela ação e pelo resultado. Uma alteração negada entra em tentativas negadas. A leitura autorizada de um trecho de feedback registra apenas a consulta. O prazo do trecho continua independente. Não registrar documentos, mensagens, credenciais, saldos ou valores de transações.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0429** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [29-auditoria](../../ux/29-auditoria.md) · [ADR-216](../../adr/ADR-216.md) · [ADR-218](../../adr/ADR-218.md) · [ADR-227](../../adr/ADR-227.md) · [19-auditoria](../../data-model/19-auditoria.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
