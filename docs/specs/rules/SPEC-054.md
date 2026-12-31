# SPEC-054 — Documentos e automações

```yaml
{
  "id": "SPEC-054",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/business-rules/04-documentos-automacoes.md",
    "docs/business-rules/REVIEW.md",
    "docs/adr/ADR-025.md",
    "docs/adr/ADR-122.md",
    "docs/adr/ADR-243.md",
    "docs/adr/ADR-276.md",
    "docs/features/FEATURE-17.md",
    "docs/features/FEATURE-24.md",
    "docs/features/FEATURE-28.md",
    "docs/contracts/37-alertas.md",
    "docs/ux/31-alertas-cripto.md",
    "docs/ux/32-alertas-planejamento.md",
    "docs/ux/41-gastos-incomuns.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "async",
    "security"
  ],
  "tarefas": {
    "TASK-0054": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "RN-04.01"
  ],
  "requisitos": {
    "FR-001": "RN-04.01 · Para alertas habilitados, verificar diariamente os próximos 30 dias corridos no fuso financeiro do workspace. Emitir o aviso principal quando houver déficit no provável, inclusive se o pessimista também indicar déficit. Se apenas o pessimista indicar déficit, emitir o pré-alerta preventivo somente se o usuário o habilitar. Mantê-lo desativado por padrão. Considerar apenas saldos estritamente negativos em projeções válidas. Se faltar a projeção provável, sinalizar a indisponibilidade sem presumir que o déficit seja exclusivo do pessimista.",
    "FR-002": "Separar importação, deduplicação e conciliação. Automatizar apenas vínculos integrais 1:1 inequívocos com identificação externa estável, única e compatível. Revisar ambiguidades e alocações parciais. Criar ou alterar efeitos financeiros exige confirmação.",
    "FR-003": "Preservar o original e a página de origem no OCR seletivo. Respeitar o perfil e a versão de referência de cada documento. Revalidar permissões do workspace, documento e trechos recuperados, inclusive em segundo plano.",
    "FR-004": "A RN-01.03 permite tolerância apenas para avaliação patrimonial. Cotações defasadas não disparam alertas. Uma data extraída por IA só gera lembrete após confirmação do usuário.",
    "FR-005": "Aplicar REV-03, REV-04 e REV-08. Planning calcula as projeções autorizadas. Automation verifica destinatários, permissões, preferências e duplicidade antes da entrega. Alterar filtros no dashboard não altera alertas."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Projetar déficit dentro da janela de 30 dias.",
      "esperado": "Identificar risco no horizonte sem gravar uma saída real."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Repetir o caso do bloco com e sem acesso ao recurso afetado.",
      "esperado": "No caso autorizado, separar importação, deduplicação e conciliação. Automatizar apenas vínculos integrais 1:1 inequívocos com identificação externa estável, única e compatível. Revisar ambiguidades e alocações parciais. Criar ou alterar efeitos financeiros exige confirmação. Na perda de permissão, não expor o recurso nem seus derivados privados."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Repetir o caso do bloco com e sem acesso ao recurso afetado.",
      "esperado": "No caso autorizado, preservar o original e a página de origem no OCR seletivo. Respeitar o perfil e a versão de referência de cada documento. Revalidar permissões do workspace, documento e trechos recuperados, inclusive em segundo plano. Na perda de permissão, não expor o recurso nem seus derivados privados."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Repetir o caso do bloco com e sem acesso ao recurso afetado.",
      "esperado": "No caso autorizado, a RN-01.03 permite tolerância apenas para avaliação patrimonial. Cotações defasadas não disparam alertas. Uma data extraída por IA só gera lembrete após confirmação do usuário. Na perda de permissão, não expor o recurso nem seus derivados privados."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Repetir o caso do bloco com e sem acesso ao recurso afetado.",
      "esperado": "No caso autorizado, aplicar REV-03, REV-04 e REV-08. Planning calcula as projeções autorizadas. Automation verifica destinatários, permissões, preferências e duplicidade antes da entrega. Alterar filtros no dashboard não altera alertas. Na perda de permissão, não expor o recurso nem seus derivados privados."
    }
  }
}
```

## Objetivo e limites

Aplicar as regras do bloco em todos os casos de uso que alterem o resultado.

## Fluxo e invariantes

### RN-04.01 · Alertas de saldo projetado negativo

Para alertas habilitados, verificar diariamente os próximos 30 dias corridos no fuso financeiro do workspace. Emitir o aviso principal quando houver déficit no provável, inclusive se o pessimista também indicar déficit. Se apenas o pessimista indicar déficit, emitir o pré-alerta preventivo somente se o usuário o habilitar. Mantê-lo desativado por padrão. Considerar apenas saldos estritamente negativos em projeções válidas. Se faltar a projeção provável, sinalizar a indisponibilidade sem presumir que o déficit seja exclusivo do pessimista.

Agrupar por destinatário, workspace, escopo autorizado e moeda. Enquanto persistir o risco, avisar uma vez por nível, com prioridade para o provável. Repetir a avaliação não duplica entregas. Rearmar após uma avaliação válida sem déficit nos cenários monitorados. Respeitar canais, frequência e [privacidade](../../adr/ADR-276.md). Mostrar cenário, primeira data negativa e menor saldo apenas na consulta autorizada.

**Exemplo de verificação.** Com mínimo provável de R$ 100 e pessimista de −R$ 200, enviar apenas o pré-alerta se habilitado. Se o provável cair para −R$ 50, emitir o aviso principal uma vez. Saldo zero não caracteriza déficit.

Reavaliar os mesmos valores não gera novo aviso. Uma projeção indisponível não encerra o risco. Após uma avaliação válida com saldos não negativos em todos os cenários monitorados, um novo déficit no provável volta a gerar o aviso principal.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0054** — Adicionar testes de domínio antes de integrar a regra ao transporte. Verificar a revisão dos consumidores indicados nas fontes.

- **async** — Revalidar o acesso também no worker. Interromper após o efeito e antes da confirmação. Retomar pela identidade da tarefa sem repetir efeitos confirmados.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [04-documentos-automacoes](../../business-rules/04-documentos-automacoes.md) · [REVIEW](../../business-rules/REVIEW.md) · [ADR-025](../../adr/ADR-025.md) · [ADR-122](../../adr/ADR-122.md) · [ADR-243](../../adr/ADR-243.md) · [ADR-276](../../adr/ADR-276.md) · [FEATURE-17](../../features/FEATURE-17.md) · [FEATURE-24](../../features/FEATURE-24.md) · [FEATURE-28](../../features/FEATURE-28.md) · [37-alertas](../../contracts/37-alertas.md) · [31-alertas-cripto](../../ux/31-alertas-cripto.md) · [32-alertas-planejamento](../../ux/32-alertas-planejamento.md) · [41-gastos-incomuns](../../ux/41-gastos-incomuns.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
