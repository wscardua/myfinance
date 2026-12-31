# UX-19 — Lista de suporte do administrador geral

**Opção B aprovada** · v1.1 · 31/12/2026 · [Etapa 9](INDEX.md)

## Decisão de experiência

Ao abrir “Suporte” no [portal administrativo](../features/FEATURE-31.md), quais chamados mostrar primeiro? O [ADR-345](../adr/ADR-345.md) mantém o atendimento direto pelo administrador geral, sem atribuição, delegação ou revisor.

| Opção | Abertura | Benefício e risco |
|---|---|---|
| A · Todos | Apresentar a lista completa com filtro para pendências. | Dá visão geral. Chamados em espera ou já resolvidos podem dificultar a localização de novas demandas. |
| B · Minha ação | Exibir chamados abertos, em atendimento ou aguardando suporte. Manter a aba “Todos” com contagem. | Facilita encontrar quem precisa de resposta. Exige deixar visíveis as contagens e o acesso aos demais protocolos. |

![Quatro chamados no total e dois que precisam de ação do administrador](19-suporte.png)

**Opção B aprovada em 31/12/2026.** Na [ilustração](19-suporte.svg), o administrador pode responder imediatamente aos dois chamados pendentes no [painel da UX-01](01-area-de-trabalho.md). A aba é um filtro sobre as [seis situações](../adr/ADR-326.md). Não cria uma nova situação ou etapa de atendimento.

## Fluxo e contrato aprovados

- Na [PB-20](../contracts/20-solicitacoes.md), usar ListSupportTickets com filtro de ação ou todos e página. Derivar o administrador da sessão. Retornar contagens autorizadas por situação, protocolo, situação, impacto informado, prioridade e espera pela primeira resposta quando aplicável. Manter sugestões e feedback da IA separados.
- Destacar a [prioridade crítica](../adr/ADR-334.md) confirmada, inclusive com aviso de crítico fora do filtro quando aplicável. Preservar os alertas existentes. Distinguir impacto e prioridade, sem reordenar automaticamente pela resposta do usuário ou prometer prazo.
- Revalidar o protocolo ao abrir e responder. Após resposta, manter o histórico acessível e atualizar o filtro conforme a situação confirmada. Chamados reabertos ou devolvidos ao suporte reaparecem em “Minha ação”.
- Conferir filtro vazio, teclado, leitor de tela, acesso revogado e resposta concorrente. Verificar que o administrador pode responder sem assumir ou encaminhar o chamado.

**Histórico · 31/12/2026.** Aprovada a opção B. Manter “Todos” a um clique e destacar críticos fora do filtro sem duplicar protocolos.
