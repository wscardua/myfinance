# UX-39 — Revisão de lembretes após mudança documental

**Opção B aprovada** · v1.1 · 31/12/2026 · [Etapa 9](INDEX.md)

## Decisão sobre prazos divergentes

O usuário confirmou um lembrete de renovação. Um aditivo autorizado indica outra data para o mesmo evento. Como evitar que o usuário confie em um prazo possivelmente desatualizado enquanto decide qual data vale?

| Opção | Tratamento | Consequência |
|---|---|---|
| A · Revisão na consulta | Suspender o aviso com data questionada e marcar o evento para revisão na área de documentos. | Evita uma notificação adicional. O usuário pode descobrir a divergência tarde demais. |
| B · Aviso de revisão | Suspender o aviso com data questionada e emitir um aviso privado para revisar o evento assim que a divergência for identificada. | Antecipa a revisão. Pode gerar um aviso adicional mesmo quando o usuário decidir manter a data original. |

**Opção B aprovada em 31/12/2026.** Reunir as fontes autorizadas na mesma revisão e oferecer “Manter data”, “Alterar data” e “Cancelar lembrete”. Mostrar a antecedência e a próxima entrega antes de confirmar. Nenhuma sugestão altera a agenda automaticamente.

## Funcionamento aprovado

- Documents verifica a relação entre o evento e as fontes conforme os [perfis documentais](../ai/PROFILES.md). Uma nova versão ou mudança da [referência de busca](../adr/ADR-133.md) não comprova alteração de vigência. Exigir evidência vinculada ao mesmo evento. Tratar [leituras incertas](../adr/ADR-123.md) como pendência de conferência.
- Automation suspende somente o envio questionado. Preservar outros prazos independentes e lembretes manuais sem vínculo documental. Agrupar repetições da mesma divergência. Não usar a data sugerida para agendar uma entrega sem confirmação.
- No desktop, exibir as datas e os trechos em [revisão autorizada](16-comprovantes.md), mantendo as opções sem seleção automática. Respeitar [preferências e privacidade](21-alertas.md). Revalidar acesso ao espaço, documento, versões e trechos ao avaliar, entregar, abrir e confirmar. Se o acesso for revogado, não revelar nem a existência da fonte.
- Aplicar a [questão 17](../features/PENDING.md). Confirmar uma leitura não agenda o lembrete. Se a antecedência já passou, mostrar a situação e solicitar decisão explícita sobre a próxima entrega. Não executar pagamentos ou renovações.

A [PB-34](../contracts/34-revisao-documental.md) mantém a conferência das fontes em Documents. A [PB-37](../contracts/37-alertas.md) separa a suspensão do envio, o aviso privado e a confirmação da decisão em Automation.

## Exemplo fictício

O contrato informa renovação em 30 de junho. Um aditivo indica 15 de junho. A opção B avisa que o prazo precisa de revisão, sem declarar qual data vale. Depois de o usuário confirmar 15 de junho com dez dias de antecedência, a entrega prevista passa a 5 de junho, se ainda futura. O reajuste de setembro permanece inalterado.
