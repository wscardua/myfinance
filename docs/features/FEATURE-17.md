# FEATURE 17 — IMPORTAÇÃO FINANCEIRA

**V1.0 · escopo funcional aprovado** · v1.25 · 30/12/2026 · [Índice](../INDEX.md)

**Parcelamentos em andamento · [PB-30](../contracts/30-parcelamentos.md).** Recusar a projeção das parcelas restantes preserva a cobrança importada. A linha 07/12 não comprova o pagamento das seis anteriores.

- Na [UX-05](../ux/05-saldo-inicial.md), destacar linhas anteriores à abertura da conta e impedir dupla contagem. A revisão do histórico preserva valores liquidados.
- Na [UX-06](../ux/06-revisao-importacao.md), abrir a revisão de CSV e XLSX com pendências agrupadas por motivo principal. Contar cada linha uma vez, exibir todos os motivos no detalhe e permitir consultar a ordem original. Filtrar a lista preserva os totais e o escopo da confirmação.

- Arquivos OFX.
- CSV.
- XLSX.
- PDF conforme capacidade de extração.
- Identificação de layouts.
- Mapeamento de colunas.
- [Sugerir o formato regional do CSV ou XLSX e permitir ajustes por coluna](../adr/ADR-285.md). Comparar original e interpretação na prévia. Preservar datas e números já reconhecidos no XLSX. Exigir escolha nas ambiguidades, sinalizar linhas incompatíveis e bloquear registros pendentes no servidor.
- [Modelos reutilizáveis de CSV e XLSX](../adr/ADR-286.md) com mapeamento, formato regional padrão e ajustes por coluna, sem dados de exemplo. Revalidar a compatibilidade a cada arquivo, identificar os formatos na prévia e exigir revisão das inconsistências sem alterar automaticamente o modelo ou as rotinas aceitas.
- [Aplicar correções somente ao arquivo atual ou salvar nova versão](../adr/ADR-287.md). Mostrar as diferenças antes de criar a versão por escolha explícita. Preservar a anterior e as rotinas aceitas. Salvar o modelo não efetiva o lote.
- [Sugerir a única versão compatível na importação manual](../adr/ADR-288.md) e justificar na prévia. Comparar apenas versões autorizadas. Em caso de empate, mostrar diferenças e pedir escolha sem pré-seleção. Sem correspondência, oferecer configuração manual. Exigir validação no servidor e confirmação do lote.
- A [PB-07](../contracts/07-importacoes.md) vincula a confirmação ao lote, à versão da prévia, ao escopo e à quantidade revisada. Exigir nova revisão se a composição mudar, mesmo com quantidade idêntica.
- [Importar parcialmente CSV ou XLSX](../adr/ADR-289.md) apenas após confirmação explícita dos registros válidos e independentes. Permitir corrigir antes ou cancelar. Mostrar contagens, linhas e motivos, identificar o lote parcial no histórico e retomar pendências sem duplicar registros.
- [Corrigir pendências no aplicativo ou por reenvio](../adr/ADR-290.md). Comparar original e correção, registrar autoria e revisar vínculos incertos. Revalidar no servidor as linhas e dependências, exigir confirmação e atualizar o lote original sem duplicar lançamentos.
- [Separar linhas novas no reenvio](../adr/ADR-291.md) em prévia de outro lote, com confirmação própria. Preservar o total e o histórico do lote original, revisar correspondências incertas e impedir duplicação entre lotes.
- [Comparar divergências em lançamentos já efetivados](../adr/ADR-292.md) após confirmar a identidade da linha. Permitir manter o registro ou abrir a revisão autorizada. Exigir confirmação separada para corrigir, preservando o original e o histórico.
- [Identificar divergências já revisadas](../adr/ADR-293.md) e permitir reabrir a revisão. Reutilizar a decisão de manter o registro somente para o mesmo usuário autorizado e lote, com origem confirmada, versão, dados e interpretação inalterados.
- Identificação de conta e moeda.
- Reconhecimento de categorias e fornecedores existentes.
- Sugestão de novos cadastros quando necessário.
- Pré-visualização. Mostrar quem poderá consultar cada nova conta, carteira, documento ou projeto com titular identificado e indicar a visibilidade no resumo do lote. Aplicar [privacidade por padrão](../adr/ADR-175.md) sem escolha explícita de público.
- Validação.
- Nas importações automáticas, [revalidar o titular e as permissões a cada execução](../adr/ADR-178.md) antes de acessar a origem. Se a titularidade estiver pendente ou inválida, suspender a criação afetada e solicitar revisão sem expor dados privados.
- [Comparar a configuração proposta com o escopo aceito](../adr/ADR-179.md). Incluir outra conta exige nova aceitação do titular, mesmo que o horário também mude.
- [Manter a importação na versão aceita](../adr/ADR-180.md) sem usar contas ou parâmetros da proposta pendente. Se faltar autorização ou isolamento entre versões, suspender a execução afetada e solicitar revisão.
- Ao [corrigir uma proposta pendente](../adr/ADR-181.md), exigir aceite da nova versão. A confirmação de uma tela antiga não autoriza importar de outra conta.
- Histórico de importações.
- Reversão controlada de lotes.

Para o [aprendizado pessoal](../adr/ADR-106.md), preservar a data da compra e a do primeiro registro no workspace ao reprocessar a mesma compra identificada. A suspensão em qualquer dessas datas exclui a compra apenas das inferências pessoais do usuário.

O [primeiro registro efetivo](../adr/ADR-107.md) é determinado por compra. Prévias, rascunhos e linhas rejeitadas ou canceladas antes da efetivação ficam fora do aprendizado. Conciliar com um lançamento existente preserva seu primeiro registro.

A reimportação da mesma compra identificada preserva a [exclusão individual do aprendizado pessoal](../adr/ADR-108.md).

A [reconstrução de tabelas entre páginas](../adr/ADR-125.md) preserva linhas distintas e suas origens. A criação de lançamentos segue o fluxo de importação e validação.

**[Questão 11 aprovada · 30/12/2026](PENDING.md).** Oferecer reversão integral quando elegível ou seletiva por operação independente. Exibir prévia dos impactos, exigir confirmação explícita e registrar o resultado por linha. Preservar lançamentos preexistentes e atualizar saldos e indicadores conforme o [ADR-024](../adr/ADR-024.md).

[Catálogo](INDEX.md)
