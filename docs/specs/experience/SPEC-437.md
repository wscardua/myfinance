# SPEC-437 — UX-37 · Cadastro de carteiras, ativos e fontes de preço

```yaml
{
  "id": "SPEC-437",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/37-cadastro-cripto.md",
    "docs/adr/ADR-049.md",
    "docs/adr/ADR-050.md",
    "docs/features/FEATURE-32.md",
    "docs/data-model/07-criptoativos.md",
    "docs/data-model/08-cotacoes.md",
    "docs/contracts/23-cadastros.md",
    "docs/ux/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "security"
  ],
  "tarefas": {
    "TASK-0437": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-37"
  ],
  "requisitos": {
    "FR-001": "O sistema procura correspondências no catálogo autorizado e mostra rede e identificadores lado a lado. O usuário confirma o vínculo.",
    "FR-002": "Verificar o limite da decisão UX-37."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Cadastro de carteiras, ativos e fontes de preço no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Reunir cadastro da carteira, identificação do ativo e escolha opcional da referência de preço no mesmo fluxo. Permitir concluir sem fonte automática. Usar os dados de catálogo já autorizados, sem contratar provedores ou ampliar a frequência de coleta."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Encontrar ativo de nome semelhante.",
      "esperado": "Exigir confirmação da identidade."
    }
  }
}
```

## Objetivo e limites

Verificar Cadastro de carteiras, ativos e fontes de preço conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Reunir cadastro da carteira, identificação do ativo e escolha opcional da referência de preço no mesmo fluxo. Permitir concluir sem fonte automática. Usar os dados de catálogo já autorizados, sem contratar provedores ou ampliar a frequência de coleta.

Informar nome e tipo da carteira. Instituição opcional. Manter permissões por recurso e permitir carteiras distintas na mesma corretora. Não pedir chave privada, frase de recuperação ou endereço pessoal para consultar preços.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0437** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [37-cadastro-cripto](../../ux/37-cadastro-cripto.md) · [ADR-049](../../adr/ADR-049.md) · [ADR-050](../../adr/ADR-050.md) · [FEATURE-32](../../features/FEATURE-32.md) · [07-criptoativos](../../data-model/07-criptoativos.md) · [08-cotacoes](../../data-model/08-cotacoes.md) · [23-cadastros](../../contracts/23-cadastros.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
