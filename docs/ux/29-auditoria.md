# UX-29 — Retenção dos registros de auditoria

**Pendente de aprovação** · v1.0 · 31/12/2026 · [Etapa 9](INDEX.md)

## Decisão de privacidade e custo

Por quanto tempo conservar os metadados mínimos da [MD-19](../data-model/19-auditoria.md) para investigar incidentes e explicar alterações? As alternativas são propostas de produto em dias corridos desde o evento. A decisão abrange os registros de auditoria da V1.0 e preserva os prazos próprios dos dados de origem.

| Categoria e finalidade | A · Menor retenção | B · Maior histórico |
|---|---|---|
| Tentativas negadas e falhas de autorização para investigar padrões de acesso | 30 dias | 90 dias |
| Acessos autorizados a conteúdo sensível e exportações para apurar consultas indevidas | 90 dias | 180 dias |
| Alterações de permissões, configurações críticas, exclusões e restaurações para reconstruir decisões administrativas | 180 dias | 365 dias |

**Recomendação para validação · opção B.** Permite investigar, por exemplo, uma alteração de permissões identificada oito meses depois. A opção A reduz o volume armazenado e o período de exposição dos metadados pessoais. Validar finalidade, volume, custo e requisitos aplicáveis antes de ativar a política. Nenhuma opção autoriza ampliar infraestrutura.

## Aplicação proposta

- Classificar cada evento pela ação e pelo resultado. Uma alteração negada entra em tentativas negadas. A leitura autorizada de um trecho de feedback registra apenas a consulta. O [prazo do trecho](../adr/ADR-227.md) continua independente. Não registrar documentos, mensagens, credenciais, saldos ou valores de transações.
- Mostrar categoria, finalidade, instante, resultado, versão da política e vencimento na consulta administrativa autorizada. Revalidar permissões por escopo e recurso. Bloquear a consulta ao vencer e verificar a eliminação. Reconsultar, corrigir ou restaurar o registro não renova seu prazo.
- Após excluir um espaço, conservar apenas os registros mínimos com justificativa ainda válida conforme o [ADR-216](../adr/ADR-216.md). Eliminar os demais. Não aplicar automaticamente o prazo mais longo a eventos sem categoria. Exigir definição específica de finalidade e término antes de incluí-los.
- Preservar a separação entre auditoria, histórico financeiro, logs operacionais, [cópias de recuperação](28-recuperacao.md) e [registro mínimo de exclusões](../adr/ADR-218.md). Na restauração, reaplicar os vencimentos antes de liberar consultas.

## Verificações propostas

Conferir os instantes anterior, igual e posterior ao vencimento de cada categoria. Simular perda de acesso durante uma consulta, encerramento antecipado da finalidade, restauração de um evento vencido e revogação do compartilhamento de feedback. Verificar a remoção sem expor conteúdo nem ampliar permissões.
