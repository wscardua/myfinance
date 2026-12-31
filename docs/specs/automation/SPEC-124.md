# SPEC-124 — FEATURE-24 · ALERTAS PROATIVOS

```yaml
{
  "id": "SPEC-124",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "V0.8",
  "fontes": [
    "docs/features/FEATURE-24.md",
    "docs/contracts/COVERAGE.md",
    "docs/features/REVIEW.md",
    "docs/adr/ADR-213.md",
    "docs/adr/ADR-243.md",
    "docs/adr/ADR-276.md",
    "docs/adr/ADR-277.md",
    "docs/adr/ADR-278.md",
    "docs/features/FEATURE-28.md",
    "docs/features/FEATURE-32.md",
    "docs/contracts/31-cotacoes.md",
    "docs/contracts/34-revisao-documental.md",
    "docs/contracts/37-alertas.md",
    "docs/ux/21-alertas.md",
    "docs/ux/31-alertas-cripto.md",
    "docs/ux/32-alertas-planejamento.md",
    "docs/ux/39-lembretes-documentais.md",
    "docs/ux/41-gastos-incomuns.md",
    "docs/features/PENDING.md",
    "docs/roadmap/BACKLOG.md",
    "docs/business-rules/04-documentos-automacoes.md"
  ],
  "relacoes": [],
  "extensoes": [
    "async",
    "operations",
    "security"
  ],
  "tarefas": {
    "TASK-0124": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "FEATURE-24",
    "Q16",
    "Q17"
  ],
  "requisitos": {
    "FR-001": "Revalidar a condição antes do aviso.",
    "FR-002": "Q16 · Permitir ao usuário escolher ativo, moeda de referência e condição de limite superior ou inferior, incluindo igualdade conforme UX-31. Usar as cotações já previstas, inicialmente diárias. Informar fonte e horário no aplicativo. Ignorar referências ausentes ou defasadas e evitar repetir o aviso enquanto a condição persistir. Manter o alerta informativo, sem negociação automática ou promessa de acompanhamento em tempo real.",
    "FR-003": "Q17 · Manter o cadastro manual e permitir que a IA identifique vários eventos no mesmo documento. Apresentar cada evento, sua data e o trecho original correspondente. Permitir definir a antecedência de cada lembrete. Respeitar os perfis documentais e a revisão de OCR. Permitir editar ou descartar a sugestão. Agendar somente após confirmação e revalidar o acesso ao documento antes de notificar. O lembrete não executa pagamentos ou renovações.",
    "FR-004": "Respeitar os limites de leitura e execução da funcionalidade."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Revogar acesso entre agendamento e entrega.",
      "esperado": "Não há aviso com dados restritos."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Aplicar ao limite superior de 100 a sequência 99, 100, 101, 103, 98 e 102.",
      "esperado": "Avisar em 100 e 102. Reprocessar a última cotação não duplica o aviso."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Conferir o caso da questão 17 do refinamento funcional.",
      "esperado": "Um contrato contém datas diferentes para reajuste e renovação. Exibir o trecho de cada uma. Confirmar apenas o reajuste com antecedência de 30 dias e descartar a renovação. Conferir que existe somente um lembrete. A antecedência é ilustrativa."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Repetir o fluxo com a sessão encerrada antes da ação.",
      "esperado": "Sem nova leitura privada, alteração confirmada ou efeito derivado autorizado pela sessão anterior."
    }
  }
}
```

## Objetivo e limites

Delimitar alertas proativos no catálogo. A entrega cobre o recorte do backlog vinculado.

## Fluxo e invariantes

Revalidar a condição antes do aviso. Revogar acesso entre agendamento e entrega. Não há aviso com dados restritos.

**Especificações complementares** · [SPEC-231](../contracts/SPEC-231.md) · [SPEC-234](../contracts/SPEC-234.md) · [SPEC-237](../contracts/SPEC-237.md) · [SPEC-421](../experience/SPEC-421.md) · [SPEC-431](../experience/SPEC-431.md) · [SPEC-432](../experience/SPEC-432.md) · [SPEC-439](../experience/SPEC-439.md) · [SPEC-441](../experience/SPEC-441.md)

O exemplo anterior da questão 16 excluía a igualdade. A UX-31 e as regras vigentes do bloco 4 atualizam a comparação. O retorno a 98 rearma o aviso.

### Pontos do catálogo para revisão

Conferir na fonte o alcance de cada item antes de detalhar novas operações.

- Vencimentos.
- Orçamentos comprometidos.
- Desvios de metas.
- Desvios de projetos.
- Gastos incomuns.
- Alterações relevantes nas projeções.
- Vencimentos de documentos.
- Recomendações priorizadas.
- Configuração de frequência e canais.
- Feedback sobre relevância.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0124** — Conferir backend/src/finance/modules/automation e as superfícies autorizadas. Usar a matriz de cobertura para selecionar as PB, MD e UX do caso. Isolar operações com especificação incompleta antes de programar.

- **async** — Revalidar o acesso também no worker. Interromper após o efeito e antes da confirmação. Retomar pela identidade da tarefa sem repetir efeitos confirmados.
- **operations** — Usar apenas ambiente local, sem publicar. Registrar saída, falhas e recuperação sem segredos ou conteúdo privado. Encerrar os processos criados pelo ensaio.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [FEATURE-24](../../features/FEATURE-24.md) · [COVERAGE](../../contracts/COVERAGE.md) · [REVIEW](../../features/REVIEW.md) · [ADR-213](../../adr/ADR-213.md) · [ADR-243](../../adr/ADR-243.md) · [ADR-276](../../adr/ADR-276.md) · [ADR-277](../../adr/ADR-277.md) · [ADR-278](../../adr/ADR-278.md) · [FEATURE-28](../../features/FEATURE-28.md) · [FEATURE-32](../../features/FEATURE-32.md) · [31-cotacoes](../../contracts/31-cotacoes.md) · [34-revisao-documental](../../contracts/34-revisao-documental.md) · [37-alertas](../../contracts/37-alertas.md) · [21-alertas](../../ux/21-alertas.md) · [31-alertas-cripto](../../ux/31-alertas-cripto.md) · [32-alertas-planejamento](../../ux/32-alertas-planejamento.md) · [39-lembretes-documentais](../../ux/39-lembretes-documentais.md) · [41-gastos-incomuns](../../ux/41-gastos-incomuns.md) · [PENDING](../../features/PENDING.md) · [BACKLOG](../../roadmap/BACKLOG.md) · [04-documentos-automacoes](../../business-rules/04-documentos-automacoes.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
