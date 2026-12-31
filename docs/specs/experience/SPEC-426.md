# SPEC-426 — UX-26 · Limites para consultas adicionais de cotações

```yaml
{
  "id": "SPEC-426",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/26-consultas-cotacoes.md",
    "docs/adr/ADR-087.md",
    "docs/features/FEATURE-29.md",
    "docs/features/FEATURE-31.md",
    "docs/features/FEATURE-32.md",
    "docs/data-model/18-filas.md",
    "docs/data-model/20-configuracoes.md",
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
    "TASK-0426": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-26"
  ],
  "requisitos": {
    "FR-001": "O administrador geral define um teto para consultas extras dentro da cota da fonte e reserva capacidade para a coleta programada.",
    "FR-002": "Verificar o limite da decisão UX-26."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Limites para consultas adicionais de cotações no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Sem teto adicional configurado, permitir a conferência com informações já disponíveis. Encaminhar casos inconclusivos ao administrador geral. A coleta programada mantém sua política."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Atingir o limite de consultas.",
      "esperado": "Explicar a restrição sem alterar saldo ou cota de inferência."
    }
  }
}
```

## Objetivo e limites

Verificar Limites para consultas adicionais de cotações conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Sem teto adicional configurado, permitir a conferência com informações já disponíveis. Encaminhar casos inconclusivos ao administrador geral. A coleta programada mantém sua política.

Em Administração, exibir fonte, período de renovação, unidade de cobrança, limite geral, consumo, reservas, teto adicional e saldo efetivo. Mostrar a vigência antes de confirmar. Versionar a política conforme a MD-20 e auditar a mudança. Reduzir o teto preserva consumo e reservas anteriores.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0426** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [26-consultas-cotacoes](../../ux/26-consultas-cotacoes.md) · [ADR-087](../../adr/ADR-087.md) · [FEATURE-29](../../features/FEATURE-29.md) · [FEATURE-31](../../features/FEATURE-31.md) · [FEATURE-32](../../features/FEATURE-32.md) · [18-filas](../../data-model/18-filas.md) · [20-configuracoes](../../data-model/20-configuracoes.md) · [31-cotacoes](../../contracts/31-cotacoes.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
