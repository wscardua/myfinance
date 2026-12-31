# Bloco 4 — Documentos e automações

**Documentos e automações · RN-04.01 aprovada** · v1.4 · 31/12/2026 · [Etapa 6](INDEX.md)

## Regras vigentes

- Separar [importação](../features/FEATURE-17.md), deduplicação e [conciliação](../adr/ADR-025.md). Automatizar apenas vínculos integrais 1:1 inequívocos com identificação externa estável, única e compatível. Revisar ambiguidades e alocações parciais. Criar ou alterar efeitos financeiros exige confirmação.
- Preservar o original e a página de origem no [OCR seletivo](../adr/ADR-122.md). Respeitar o perfil e a versão de referência de cada [documento](../features/FEATURE-28.md). Revalidar permissões do workspace, documento e trechos recuperados, inclusive em segundo plano.
- A [RN-01.03](01-nucleo-financeiro.md) permite tolerância apenas para avaliação patrimonial. Cotações defasadas não disparam [alertas](../features/FEATURE-24.md). Uma data extraída por IA só gera lembrete após confirmação do usuário.
- Aplicar [REV-03, REV-04 e REV-08](../architecture/REVIEW.md). Planning calcula as projeções autorizadas. Automation verifica destinatários, permissões, preferências e duplicidade antes da entrega. Alterar filtros no [dashboard](../adr/ADR-243.md) não altera alertas.

A [UX-31](../ux/31-alertas-cripto.md) avalia a última referência válida ao ativar ou alterar a condição de preço, sem nova consulta externa. Incluir igualdade no limite superior ou inferior. Emitir uma vez e só rearmar após referência válida fora da condição. Dados ausentes, pendentes ou defasados não disparam nem rearmam o alerta.

A [UX-32](../ux/32-alertas-planejamento.md) permite ativar separadamente avisos preventivos de orçamento, metas e projetos por usuário e espaço. Todos começam desligados. O desvio confirmado independe da preferência preventiva e atualiza a mesma ocorrência com nova revisão, mesmo se a previsão já tiver sido lida. Aplicar a [PB-37](../contracts/37-alertas.md) sem alterar a RN-04.01.

A [UX-41](../ux/41-gastos-incomuns.md) combina um limite manual por categoria e moeda com comparação histórica opcional, desligada por padrão. Emitir um aviso por compra com os motivos válidos. Sem base comparável, preservar a avaliação manual. Não repetir por parcela ou pagamento de fatura. Analytics seleciona compras comparáveis pelas regras pessoais. Financial calcula a mediana e as diferenças com precisão decimal. Automation aplica os critérios configurados conforme a [PB-37](../contracts/37-alertas.md). A calibração da janela, do mínimo de observações e dos limites absoluto e proporcional permanece pendente.

## RN-04.01 — Alertas de saldo projetado negativo

O cenário que indica falta de caixa determina o nível do aviso.

| Opção | Regra | Consequência |
|---|---|---|
| A · Apenas provável | Avisar quando o saldo provável ficar abaixo de zero nos próximos 30 dias. | Reduz o volume de avisos, mas pode deixar o usuário sem aviso antecipado. |
| B · Dois níveis | Manter o aviso do cenário provável e oferecer um pré-alerta opcional se apenas o pessimista indicar déficit no mesmo horizonte. | Antecipa o risco, mas exige distinguir as hipóteses e evitar repetição. |

### Decisão aprovada · 30/12/2026

**Opção B.** Para alertas habilitados, verificar diariamente os próximos 30 dias corridos no fuso financeiro do workspace. Emitir o aviso principal quando houver déficit no provável, inclusive se o pessimista também indicar déficit. Se apenas o pessimista indicar déficit, emitir o pré-alerta preventivo somente se o usuário o habilitar. Mantê-lo desativado por padrão. Considerar apenas saldos estritamente negativos em projeções válidas. Se faltar a projeção provável, sinalizar a indisponibilidade sem presumir que o déficit seja exclusivo do pessimista.

Agrupar por destinatário, workspace, escopo autorizado e moeda. Enquanto persistir o risco, avisar uma vez por nível, com prioridade para o provável. Repetir a avaliação não duplica entregas. Rearmar após uma avaliação válida sem déficit nos cenários monitorados. Respeitar canais, frequência e [privacidade](../adr/ADR-276.md). Mostrar cenário, primeira data negativa e menor saldo apenas na consulta autorizada.

**Exemplo de verificação.** Com mínimo provável de R$ 100 e pessimista de −R$ 200, enviar apenas o pré-alerta se habilitado. Se o provável cair para −R$ 50, emitir o aviso principal uma vez. Saldo zero não caracteriza déficit.

Reavaliar os mesmos valores não gera novo aviso. Uma projeção indisponível não encerra o risco. Após uma avaliação válida com saldos não negativos em todos os cenários monitorados, um novo déficit no provável volta a gerar o aviso principal.
