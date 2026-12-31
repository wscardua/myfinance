# PB-39 — Ativação conjunta de rotas de IA e cotas

**Opção B aprovada** · v1.2 · 31/12/2026 · [Etapa 8](INDEX.md)

## Base aprovada

A [MD-20](../data-model/20-configuracoes.md) mantém versões imutáveis e vigências por configuração. O [ADR-060](../adr/ADR-060.md) exige avaliação e ativação explícita da rota por tarefa e ambiente. A [RN-05.01](../business-rules/05-administracao-governanca.md) preserva os limites simultâneos. Falta definir como publicar alterações que dependem umas das outras.

| Opção | Publicação | Consequência |
|---|---|---|
| A · Separada | Ativar cada configuração em uma operação, validando também os estados intermediários. | Simplifica cada gravação. Pode exigir uma configuração temporária ou interromper a tarefa durante a troca. |
| B · Conjunta | Revisar a rota e as cotas relacionadas e ativar todas as versões selecionadas na mesma transação. | Evita vigência parcial. Um conflito em qualquer configuração exige renovar a revisão do conjunto. |

## Decisão aprovada · 30/12/2026

**Opção B.** Se o administrador geral mudar o modelo usado em uma tarefa e ajustar seus limites de consumo, mostrar as versões atuais e propostas, o ambiente e o impacto sobre a disponibilidade. Se uma versão perder a aprovação, preservar o conjunto vigente. Manter edições independentes disponíveis separadamente.

A suspensão emergencial de uma rota continua imediata e independente. A publicação não aprova modelos, contrata serviços ou amplia o orçamento por conta própria. Respeitar a [governança de custos](../adr/ADR-388.md). Uma nova política preserva o consumo e as reservas do período. Se o teto for inferior ao comprometido, bloquear novas reservas e mostrar essa consequência antes da confirmação.

### Contrato aprovado

Chamadas unárias de Administration no portal administrativo. Exigir permissão sobre cada configuração e ambiente. O agente não pode confirmar a publicação. Nenhuma mensagem contém credenciais ou conteúdo financeiro privado.

- PreviewActivationSet recebe 1 · environment string e 2 · changes lista não vazia de alterações. Cada uma contém 1 · setting_id string UUID, 2 · proposed_version int64 positiva e 3 · expected_activation_id string UUID ou 4 · expect_inactive bool verdadeiro, em seleção exclusiva. Recusar duplicatas e combinações de ambientes ou escopos incompatíveis.
- Retornar 1 · preview_id string UUID, 2 · expires_at Timestamp, 3 · impacts lista por configuração com versões, tarefas afetadas e avisos de capacidade e 4 · eligible bool. Verificar dependências além da seleção. Exigir aprovação específica de cada rota, compatibilidade e autorização de custos aplicável. Sinalizar estimativas indisponíveis.
- ConfirmActivationSet recebe 1 · preview_id string UUID e 2 · intent_key string e 3 · justification string não vazia para a trilha administrativa do [ADR-060](../adr/ADR-060.md). Derivar o responsável da sessão. Revalidar identidade, versões, aprovações e dependências. Se o impacto relevante mudar, exigir nova prévia. Encerrar as vigências substituídas, iniciar as novas no mesmo instante e registrar a [auditoria](../data-model/19-auditoria.md) em uma transação. Retornar 1 · activation_set_id string UUID e 2 · activated_at Timestamp. Recuperar o recibo autorizado pela mesma intenção após desconexão. Recusar reutilização da chave com conteúdo diferente. Uma suspensão concorrente prevalece sobre a prévia anterior e impede sua confirmação.
- Intelligence resolve o conjunto vigente de forma consistente antes de cada tentativa e verifica a margem efetiva conforme a [MD-16](../data-model/16-consumo-ia.md). Preservar as versões já usadas. Uma reversão requer nova validação das versões anteriores.

### Impacto sobre o assistente · [UX-30](../ux/30-cotas-ia.md) aprovada em 31/12/2026

Para cotas compartilhadas, incluir na prévia os limites diário e mensal vigentes e propostos, unidade, consumo, reservas e margem automática de cada período conforme a [MD-16](../data-model/16-consumo-ia.md). Identificar ausência de teto, suspensão e redução abaixo do comprometido. Separar indisponibilidade de estimativa de saldo zero. Exigir nova prévia se o impacto relevante mudar antes da confirmação.

Intelligence revalida os limites a cada chamada. Se faltar margem, informar ao solicitante o motivo aplicável e a próxima renovação conhecida sem revelar o consumo de terceiros. Preservar etapas confirmadas e oferecer continuidade manual. Não reenviar ao renovar. Manter ativas as operações determinísticas, inclusive a coleta de preços sem inferência.

### Persistência e verificações previstas

Em administration.setting_activations, associar as vigências do grupo pelo mesmo activation_set_id UUID indexado. Preservar restrições por configuração. Em administration.activation_previews, vincular id UUID primário, autor, ambiente, versões, dependências e expires_at TIMESTAMPTZ indexado. Descartar prévias expiradas sem remover o histórico de ativações.

Em um cenário hipotético com 70 unidades consumidas e 20 reservadas, reduzir o teto de 100 para 80. Manter as 90 unidades comprometidas e bloquear novas reservas. Reverter o teto para 100 com o mesmo comprometimento deixa 10 unidades livres nessa cota, sujeitas às demais cotas aplicáveis.

Verificar alteração concorrente de uma cota, suspensão da rota durante a revisão, redução abaixo do consumo comprometido, falha na segunda gravação e perda de resposta após sucesso. Confirmar que nenhuma tentativa usa a nova rota com a política anterior.
