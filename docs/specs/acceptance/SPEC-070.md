# SPEC-070 — L10 · Distribuição e atualização do aplicativo Electron

```yaml
{
  "id": "SPEC-070",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/architecture/GAPS.md",
    "docs/adr/ADR-294.md",
    "docs/adr/ADR-295.md",
    "docs/adr/ADR-296.md",
    "docs/adr/ADR-297.md",
    "docs/adr/ADR-298.md",
    "docs/adr/ADR-299.md",
    "docs/adr/ADR-300.md",
    "docs/adr/ADR-301.md",
    "docs/adr/ADR-302.md",
    "docs/adr/ADR-303.md",
    "docs/adr/ADR-304.md",
    "docs/adr/ADR-305.md",
    "docs/adr/ADR-306.md",
    "docs/adr/ADR-307.md",
    "docs/architecture/ARQ-11-clients.md",
    "docs/architecture/ARQ-12-operations.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "desktop",
    "operations"
  ],
  "tarefas": {
    "TASK-0070": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "L10"
  ],
  "requisitos": {
    "FR-001": "Distribuição e atualização do aplicativo Electron"
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Retirar versão do desktop antes da instalação.",
      "esperado": "Instalação bloqueada com recuperação acessível."
    }
  }
}
```

## Objetivo e limites

Produzir evidência para L10. A lacuna permanece aberta até conferência do resultado.

## Fluxo e invariantes

Verificar consultas automáticas e manuais, limites de frequência, notas da versão e falhas de comunicação sem interrupção do trabalho. Conferir download manual e automação por dispositivo, progresso, cancelamento e ausência de instalação ou reinício ao concluir a transferência. Verificar instalação imediata ou ao encerrar, adiamento, cancelamento do agendamento e proteção do trabalho em segundo plano. Testar a revisão guiada com pendências simultâneas, confirmação incerta e tarefas independentes no servidor. Conferir versão mínima e bloqueio conforme o risco em sessão aberta, com acesso à atualização e sem reinício forçado. Testar recuperação assistida sem abertura do cliente, restauração condicionada e reinstalação manual após falhas repetidas. Verificar a escolha do instalador com detecção confiável, inconclusiva e seleção para outro computador. Validar instalação, desinstalação, componentes, notificações, atualização e recuperação nas cinco combinações de sistema e arquitetura da V1.0. Conferir histórico de compatibilidade, avisos por etapas, dispensa de cada aviso, consulta nas configurações e bloqueio de instalação incompatível. Testar distribuição gradual, pausa e retirada da oferta por sistema e arquitetura. Conferir a confirmação antes da instalação com versão retirada, servidor indisponível e saída sem conexão. Validar avisos após a instalação com e sem correção disponível, distinguindo retirada e bloqueio. Conferir rascunho de suporte, remoção de campos e cancelamento sem transmissão.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0070** — Conferir o relatório no ponto do backlog indicado para L10. Registrar limites da medição e divergências. Não publicar nem provisionar capacidade.

- **desktop** — Renderer sem credencial. Expor a ação tipada pelo preload, conferir origem e argumentos no main e descartar respostas de sessão anterior.
- **operations** — Usar apenas ambiente local, sem publicar. Registrar saída, falhas e recuperação sem segredos ou conteúdo privado. Encerrar os processos criados pelo ensaio.

Fontes · [GAPS](../../architecture/GAPS.md) · [ADR-294](../../adr/ADR-294.md) · [ADR-295](../../adr/ADR-295.md) · [ADR-296](../../adr/ADR-296.md) · [ADR-297](../../adr/ADR-297.md) · [ADR-298](../../adr/ADR-298.md) · [ADR-299](../../adr/ADR-299.md) · [ADR-300](../../adr/ADR-300.md) · [ADR-301](../../adr/ADR-301.md) · [ADR-302](../../adr/ADR-302.md) · [ADR-303](../../adr/ADR-303.md) · [ADR-304](../../adr/ADR-304.md) · [ADR-305](../../adr/ADR-305.md) · [ADR-306](../../adr/ADR-306.md) · [ADR-307](../../adr/ADR-307.md) · [ARQ-11-clients](../../architecture/ARQ-11-clients.md) · [ARQ-12-operations](../../architecture/ARQ-12-operations.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
