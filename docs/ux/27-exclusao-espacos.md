# UX-27 — Prazo operacional para exclusão de espaços

**Opção B aprovada** · v1.1 · 31/12/2026 · [Etapa 9](INDEX.md)

## Decisão de privacidade e operação

A [FEATURE 30](../features/FEATURE-30.md) já prevê que excluir um espaço é definitivo. Após a confirmação autorizada, bloquear imediatamente o acesso e encerrar as automações. Iniciar a remoção sem espera. Qual meta interna adotar para concluir e verificar a remoção dos dados ativos sem retenção aprovada?

| Opção | Meta desde a confirmação | Consequência |
|---|---|---|
| A | 7 dias corridos | Oferece mais tempo para recuperar falhas em grandes acervos. Pendências podem demorar mais a receber atenção. |
| B | 24 horas corridas | Antecipa o alerta de atraso. Pode exigir maior capacidade de processamento em períodos de alta demanda. |

**Opção B aprovada em 31/12/2026.** Concluir e verificar a remoção dos dados ativos sem retenção aprovada em **24 horas corridas desde a confirmação**. Medir a meta em ambiente de teste com carga mista antes de assumir um compromisso público. Nenhuma opção cria prazo de arrependimento ou autoriza ampliar infraestrutura. A [desativação reversível](../adr/ADR-211.md) permanece separada.

## Estados e limites

- Antes de confirmar, informar ao [proprietário atual](../adr/ADR-214.md) que o acesso será encerrado imediatamente, explicar o impacto nos membros e distinguir dados ativos, retenções e cópias de recuperação. Revalidar a titularidade na confirmação.
- Acompanhar a [remoção por domínio e etapa](../adr/ADR-215.md), incluindo dados financeiros, documentos, índices e memórias. O relógio parte da confirmação registrada pelo servidor e não reinicia com novas tentativas. Se uma etapa falhar, manter o bloqueio e repetir somente as pendências elegíveis.
- Ao atingir o prazo com etapas ativas pendentes, alertar o administrador geral uma vez por operação, sem conteúdo privado. Falhas críticas continuam sujeitas aos alertas imediatos. Mostrar “Remoção pendente” até a verificação. Separar atraso técnico de retenção autorizada.
- Se restarem dados com [retenção específica](../adr/ADR-216.md) ou cópias recuperáveis, informar essa condição sem declarar eliminação integral. Manter o [registro mínimo de exclusão](../adr/ADR-218.md) enquanto houver dependências. A meta não define a expiração de backups, auditoria ou outras retenções da [L14](../architecture/GAPS.md). Também não altera as [168 horas para confirmar a exclusão da conta](../adr/ADR-223.md).

O fluxo de confirmação e bloqueio está na [PB-05](../contracts/05-sessoes.md). A [MD-02](../data-model/02-acesso.md) detalha a persistência operacional.

## Verificação proposta

Simular um índice pendente no instante da meta e duas verificações simultâneas. Esperar um alerta, acesso bloqueado e retomada da etapa pendente. Em outro caso, concluir a limpeza ativa antes do prazo com um backup recuperável. Informar a retenção sem gerar alerta de atraso da limpeza ativa. Verificar a [restauração protegida](../adr/ADR-217.md) antes de liberar qualquer acesso.
