# MD-11 — Histórico de simulações salvas

**Opção B aprovada** · v1.5 · 31/12/2026 · [Etapa 7](INDEX.md)

## Base aprovada

A [FEATURE 16](../features/FEATURE-16.md) permite salvar simulações e comparar cenários. Conforme o [ADR-045](../adr/ADR-045.md), Financial fornece os dados autorizados e calcula os efeitos financeiros. Planning projeta os cenários. Uma simulação não altera lançamentos, [faturas](10-faturas.md), saldos nem a série observada do [índice de saúde financeira](../features/FEATURE-27.md).

## Decisão estrutural

O que o usuário encontra ao reabrir uma simulação depois de uma mudança nos saldos, nas cotações ou nas regras?

| Opção | Organização | Consequência |
|---|---|---|
| A · Salvar as hipóteses | Guardar os parâmetros e recalcular com os dados atuais na reabertura. | Reduz o armazenamento. O usuário pode perder o resultado que motivou sua decisão. |
| B · Salvar hipóteses e resultados por versão | Reabrir o resultado salvo com sua data de referência. Permitir atualizar e salvar outra versão para comparação. | Preserva a comparação histórica. Exige mais armazenamento e controle de acesso aos resultados derivados. |

## Decisão aprovada · 30/12/2026

**Opção B.** Salvar hipóteses, fontes e resultados por versão. Ao reabrir, apresentar o resultado salvo com sua data, respeitando as permissões atuais. Identificar o resultado original pela data de referência e pelo instante em que os dados eram conhecidos. Separar a base observada das hipóteses. Recalcular somente a pedido e preservar a versão anterior ao salvar a atualização. Não executar a operação simulada.

### Recorte físico aprovado

Planning mantém no schema planning os registros abaixo. Aplicar [chaves por workspace](01-chaves.md), [precisão decimal](06-precisao.md) e permissões vigentes. Cada entidade possui id UUID e workspace_id UUID obrigatórios.

| Tabela | Campos principais | Integridade e consulta |
|---|---|---|
| simulations | owner_user_id UUID, name TEXT, created_at TIMESTAMPTZ | Identidade estável da simulação. Indexar por workspace, proprietário e criação. |
| simulation_versions | simulation_id UUID, revision BIGINT, reference_date DATE, known_at TIMESTAMPTZ, saved_at TIMESTAMPTZ, method_version TEXT | Revisão única por workspace e simulação. Preservar os [cortes temporais](../adr/ADR-019.md) e as versões das regras. |
| simulation_inputs | version_id UUID, scenario TEXT, kind TEXT, parameters JSONB | Validar hipóteses específicas por esquema versionado. Usar valores decimais exatos e identificar unidades. Não copiar extratos ou documentos completos. |
| simulation_sources | version_id UUID, source_domain TEXT, resource_kind TEXT, resource_id UUID, source_version TEXT | Registrar dependências, inclusive [cotações](08-cotacoes.md) usadas. Revalidar o acesso pelo contrato do domínio responsável. |
| simulation_results | version_id UUID, scenario TEXT, metric TEXT, reference_date DATE, value NUMERIC, unit TEXT | Distinguir base e cenários. Indexar por workspace, versão, cenário, métrica e data. Não substituir resultados indisponíveis por zero. |

### Origem das hipóteses · [UX-42](../ux/42-simulacoes-salvas.md) aprovada em 31/12/2026

Registrar em simulation_inputs, por campo do esquema versionado, a origem e a classificação de dependência apuradas pelo servidor. Distinguir entrada independente, campo vinculado e origem desconhecida. Não concluir independência pela ausência de vínculos, inclusive em versões antigas. Uma edição manual de valor derivado não elimina automaticamente sua origem.

Em planning.simulation_input_sources, vincular workspace_id, version_id, input_id e source_id UUID a field_path TEXT obrigatório. Garantir unicidade dessa combinação e referências compostas à entrada e à fonte da mesma versão e espaço. Indexar a consulta inversa por espaço, fonte e versão. Incluir dependências indiretas, unidades e contexto necessários para interpretar cada campo. Registrar as referências sem copiar o conteúdo das fontes.

Na [PB-13](../contracts/13-projecoes.md), preparar a seleção de hipóteses em contexto temporário restrito ao solicitante. Não copiar resultados nem duplicar a versão antiga. Ao salvar, criar outra identidade com suas próprias hipóteses, fontes e resultados. Preservar a proveniência necessária a revalidações futuras. Descartar o contexto ao expirar, perder autorização ou cancelar.

### Persistência e reabertura

Gravar a versão e seus componentes atomicamente. Aplicar [REV-03, REV-04, REV-07 e REV-08](../architecture/REVIEW.md). Revalidar as permissões ao salvar, reabrir e comparar. Se uma fonte perder autorização, bloquear a exibição dos resultados que dependem dela, inclusive totais e explicações. Preservar as políticas de retenção e exclusão. Sinalizar alterações de método ou cobertura que impeçam uma comparação direta.

A [PB-12](../contracts/12-antecipacao.md) permite usar a seleção de parcelas e o desconto simulado como rascunho. Preservar o registro manual independente. Exigir nova conferência das condições do emissor e confirmação explícita antes de alterar o cronograma.

A [PB-13](../contracts/13-projecoes.md) mantém o contexto temporário da comparação separado das versões salvas. Selecionar um cenário no dashboard não salva nem recalcula uma simulação histórica.

Na [UX-11](../ux/11-simulacao.md), ao salvar, registrar em simulation_inputs o cenário de referência e o cronograma completo de cada hipótese, inclusive parcelas além do horizonte. Em simulation_results, distinguir a base, a compra à vista e a parcelada. Preservar custos, saldos, cobertura, indicadores de déficit e valores fora do período na mesma versão. Não depender da referência temporária para reabrir resultados autorizados.

### Verificações previstas

Uma simulação parte de R$ 3.000 e projeta uma compra de R$ 800. O saldo simulado salvo é R$ 2.200. Após uma despesa real de R$ 200, a reabertura mantém o resultado original identificado pela data. Ao recalcular com a nova base de R$ 2.800, o resultado passa a R$ 2.000. Salvar essa atualização preserva as duas versões. O saldo real continua em R$ 2.800.

Se uma cotação mudar, conservar a versão utilizada no cenário original. Uma nova simulação pode usar a cotação atual. Se o acesso a uma conta for revogado, impedir que a comparação, os totais ou as explicações revelem dados dessa conta. Conferir que o recálculo da saúde financeira simulada e do impacto nas metas não modifica o histórico observado nem as reservas.
