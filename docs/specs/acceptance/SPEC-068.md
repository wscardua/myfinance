# SPEC-068 — L08 · Internacionalização

```yaml
{
  "id": "SPEC-068",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/architecture/GAPS.md",
    "docs/adr/ADR-281.md",
    "docs/adr/ADR-282.md",
    "docs/adr/ADR-283.md",
    "docs/adr/ADR-284.md",
    "docs/adr/ADR-285.md",
    "docs/adr/ADR-286.md",
    "docs/adr/ADR-287.md",
    "docs/adr/ADR-288.md",
    "docs/adr/ADR-289.md",
    "docs/adr/ADR-290.md",
    "docs/adr/ADR-291.md",
    "docs/adr/ADR-292.md",
    "docs/adr/ADR-293.md",
    "docs/architecture/ARQ-11-clients.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux"
  ],
  "tarefas": {
    "TASK-0068": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "L08"
  ],
  "requisitos": {
    "FR-001": "Internacionalização"
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Trocar idioma e digitar número ambíguo.",
      "esperado": "Pedir escolha explícita sem mudar moeda ou valor salvo."
    }
  }
}
```

## Objetivo e limites

Produzir evidência para L08. A lacuna permanece aberta até conferência do resultado.

## Fluxo e invariantes

Verificar o catálogo em pt-BR e a formatação compartilhada no desktop e no portal, incluindo erros e acessibilidade. Conferir os exemplos e a alternância entre Brasil e Estados Unidos em datas, números, moedas e criptoativos sem alterar idioma, precisão, moeda, fuso financeiro, valores históricos ou exportações. Testar números digitados e colados com leituras distintas, equivalentes ou inválidas. Conferir datas ambíguas, anos bissextos e seleção pelo calendário sem deslocamento da data civil. Verificar formatos por coluna em CSV e XLSX, células tipadas, prévias e bloqueio de registros ambíguos. Validar a reutilização de modelos sem dados de exemplo, com mudanças de estrutura e formatos e isolamento das rotinas aceitas. Comparar correção local e criação de versão, conferindo a preservação da anterior e a independência da efetivação do lote. Verificar a seleção por compatibilidade com uma, várias ou nenhuma versão autorizada compatível. Conferir importação parcial e retomada com linhas incompatíveis, dependências e repetição sem duplicidades. Validar correção individual e reenvio, autoria, correspondências incertas e progresso do lote original. Verificar a separação de linhas novas com confirmações independentes e controle de duplicidade entre lotes. Conferir a revisão de divergências em registros efetivados com confirmação separada e preservação do histórico. Verificar reutilização e reabertura da decisão com mudanças de usuário, lote, versão, conteúdo, interpretação e permissões.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0068** — Conferir o relatório no ponto do backlog indicado para L08. Registrar limites da medição e divergências. Não publicar nem provisionar capacidade.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.

Fontes · [GAPS](../../architecture/GAPS.md) · [ADR-281](../../adr/ADR-281.md) · [ADR-282](../../adr/ADR-282.md) · [ADR-283](../../adr/ADR-283.md) · [ADR-284](../../adr/ADR-284.md) · [ADR-285](../../adr/ADR-285.md) · [ADR-286](../../adr/ADR-286.md) · [ADR-287](../../adr/ADR-287.md) · [ADR-288](../../adr/ADR-288.md) · [ADR-289](../../adr/ADR-289.md) · [ADR-290](../../adr/ADR-290.md) · [ADR-291](../../adr/ADR-291.md) · [ADR-292](../../adr/ADR-292.md) · [ADR-293](../../adr/ADR-293.md) · [ARQ-11-clients](../../architecture/ARQ-11-clients.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
