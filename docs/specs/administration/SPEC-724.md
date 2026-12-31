# SPEC-724 — Consentimento e retenção do feedback

```yaml
{
  "id": "SPEC-724",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-224.md",
    "docs/architecture/ARQ-10-security.md",
    "docs/adr/ADR-225.md",
    "docs/adr/ADR-226.md",
    "docs/adr/ADR-227.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "security",
    "ux"
  ],
  "tarefas": {
    "TASK-0724": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-224",
    "ADR-225",
    "ADR-226",
    "ADR-227"
  ],
  "requisitos": {
    "FR-001": "ADR-224 · Para a revisão administrativa, somente o administrador geral da plataforma designado para o caso pode consultar o trecho que o usuário revisou e autorizou compartilhar no assistente. Para esta finalidade, administrador geral corresponde ao papel preliminar de Superadministrador da FEATURE 30. Administrador comum e suporte não recebem essa permissão.",
    "FR-002": "ADR-225 · No assistente, oferecer ao autor a ação Parar de compartilhar. Essa ação encerra a autorização de leitura do trecho e preserva o voto vigente. Retirar o voto encerra também o compartilhamento vinculado.",
    "FR-003": "ADR-226 · Ao parar de compartilhar ou retirar o voto no assistente, bloquear imediatamente novas leituras pelo administrador geral responsável e iniciar automaticamente a eliminação da cópia compartilhada para revisão. Preservar a conversa original e o voto que o usuário mantiver.",
    "FR-004": "ADR-227 · Antes do envio, informar no assistente que a revisão termina ao encerrar o caso ou completar 30 dias corridos desde o compartilhamento, o que ocorrer primeiro. A revogação antecipada continua disponível."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Revisão de feedback pelo administrador geral responsável pelo caso.",
      "esperado": "Enviar um voto com comentário privado e verificar que nenhum conteúdo fica disponível para leitura administrativa sem compartilhamento explícito."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Revogação do compartilhamento de feedback sem retirar o voto.",
      "esperado": "Revogar o compartilhamento de uma avaliação negativa durante a revisão. Verificar a recusa da próxima leitura e a manutenção do voto e de sua contagem nos indicadores."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Eliminação da cópia de feedback após revogação.",
      "esperado": "Interromper o compartilhamento, simular falha na eliminação e verificar que o acesso continua bloqueado. Após nova tentativa, conferir a remoção da cópia e a preservação da conversa e do voto."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Limite de retenção da cópia de feedback.",
      "esperado": "Encerrar o caso no quinto dia, reabri-lo e verificar que o trecho permanece indisponível."
    }
  },
  "arquiteturas": [
    "ARQ-10.51",
    "ARQ-10.52",
    "ARQ-10.53",
    "ARQ-10.54"
  ]
}
```

## Objetivo e limites

Verificar as decisões de consentimento e retenção do feedback. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-224 · Compartilhar um trecho. Negar a consulta a suporte, administrador comum e administrador geral sem atribuição. Verificar que o responsável vê apenas o trecho e que a auditoria não contém seu texto.
- ADR-224 · Remover a atribuição com a tela aberta e verificar que a próxima consulta é recusada.
- ADR-225 · Retirar um voto com compartilhamento ativo. Verificar o encerramento do acesso e a retirada do voto dos indicadores.
- ADR-225 · Votar novamente e verificar que o trecho permanece indisponível até nova autorização explícita.
- ADR-226 · Retirar o voto, compartilhar novamente mediante nova autorização e repetir a tarefa antiga. Verificar que a nova cópia permanece intacta.
- ADR-226 · Restaurar um backup anterior à revogação e verificar que o trecho revogado permanece indisponível e que a auditoria não contém seu texto.
- ADR-227 · Trocar o responsável no dia 29 e manter o caso aberto. Ao completar 30 dias desde o compartilhamento original, verificar o bloqueio mesmo se a eliminação falhar.
- ADR-227 · Revogar antes do prazo e verificar a eliminação antecipada da cópia, sem alterar o voto mantido nem copiar o trecho para a auditoria.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0724** — Revisar backend/src/finance/modules/administration e seus consumidores públicos. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.
- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.

Fontes · [ADR-224](../../adr/ADR-224.md) · [ARQ-10-security](../../architecture/ARQ-10-security.md) · [ADR-225](../../adr/ADR-225.md) · [ADR-226](../../adr/ADR-226.md) · [ADR-227](../../adr/ADR-227.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
