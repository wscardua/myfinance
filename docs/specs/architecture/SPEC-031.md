# SPEC-031 — ARQ-11 · Arquitetura dos clientes

```yaml
{
  "id": "SPEC-031",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/architecture/ARQ-11-clients.md",
    "docs/architecture/REVIEW.md",
    "docs/architecture/ARQ-11-review.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "desktop",
    "ux"
  ],
  "tarefas": {
    "TASK-0031": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ARQ-11"
  ],
  "requisitos": {
    "FR-001": "Separar dados remotos de estado de interface."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Trocar usuário com consulta em andamento.",
      "esperado": "Descartar resposta tardia e preservar privacidade."
    }
  }
}
```

## Objetivo e limites

Separar dados remotos de estado de interface. A revisão conceitual não fixa os exemplos de estrutura nem autoriza provisionamento.

## Fluxo e invariantes

Conferir os pontos abaixo junto à revisão vigente.

- SPEC-736 · Biblioteca de componentes e temas
- SPEC-741 · Fluxo realizado e projetado
- SPEC-745 · Navegação e troca de espaço
- SPEC-751 · Recuperação de gravações e revogação
- SPEC-759 · Reconexão e conflitos de edição
- SPEC-765 · Privacidade de consultas e formulários
- SPEC-771 · Privacidade de documentos, propostas e janelas
- SPEC-781 · Regionalização e entradas ambíguas
- SPEC-785 · Modelos de importação e reenvio
- SPEC-795 · Instalação e recuperação do desktop
- SPEC-802 · Compatibilidade e distribuição gradual
- SPEC-809 · Sugestões, avisos e privacidade
- SPEC-819 · Busca de protocolos e envio de respostas
- SPEC-826 · Situações, vínculos e prioridade
- SPEC-836 · Atendimento exclusivo e notas internas
- SPEC-846 · Portal e indicadores administrativos
- SPEC-850 · Acessibilidade e zoom
- SPEC-854 · Planejamento móvel adiado
- SPEC-855 · Estado local, dados remotos e gráficos
- SPEC-859 · Período e navegação do dashboard
- SPEC-866 · Preferências e novidades do dashboard
- SPEC-871 · Retomada da configuração
- SPEC-876 · Rascunhos e fusos de exibição
- SPEC-881 · Revisão das propostas de configuração

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0031** — Revisar dependências, fronteiras públicas e o cenário de regressão no primeiro componente afetado. Registrar divergências antes de alterar os contratos.

- **desktop** — Renderer sem credencial. Expor a ação tipada pelo preload, conferir origem e argumentos no main e descartar respostas de sessão anterior.
- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.

Fontes · [ARQ-11-clients](../../architecture/ARQ-11-clients.md) · [REVIEW](../../architecture/REVIEW.md) · [ARQ-11-review](../../architecture/ARQ-11-review.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
