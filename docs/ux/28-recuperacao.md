# UX-28 — Janela de recuperação do banco e dos documentos

**Opção B aprovada** · v1.1 · 31/12/2026 · [Etapa 9](INDEX.md)

## Decisão de privacidade, custo e recuperação

Por quanto tempo manter pontos de recuperação do banco e as versões anteriores dos documentos necessárias para restaurar um conjunto consistente? A comparação registra as alternativas avaliadas para a V1.0. A [UX-27](27-exclusao-espacos.md) mantém o bloqueio imediato do espaço excluído e a meta de 24 horas para a limpeza ativa.

| Opção | Janela móvel | Consequência |
|---|---|---|
| A | 7 dias | Reduz o período de guarda de cópias. Uma inconsistência descoberta após duas semanas pode ficar sem ponto anterior ao erro. |
| B | 30 dias | Amplia as opções para investigar uma divergência descoberta na conferência mensal. Pode elevar o custo de armazenamento e prolonga a presença de dados em cópias isoladas. |

**Opção B aprovada em 31/12/2026.** Adotar 30 dias como janela operacional de recuperação coordenada. Antes de ativar, validar a configuração, as dependências entre banco e arquivos, o custo por volume e o descarte efetivo. A decisão não autoriza contratar capacidade adicional.

## Experiência e controles

- Antes da exclusão, explicar que cópias isoladas podem persistir durante a janela de recuperação. Não oferecer restauração ao usuário nem prometer eliminação física em data calculada apenas pela janela. A confirmação da exclusão permanece definitiva.
- No portal, mostrar ao administrador geral o ponto consistente mais antigo disponível, lacunas de cobertura e cópias cuja expiração exige verificação. Não exibir conteúdo financeiro. Distinguir pontos de recuperação de auditoria e outras [retenções por finalidade](../adr/ADR-216.md).
- Coordenar a expiração das cópias do banco e das versões de objetos. Preservar os arquivos necessários aos pontos ainda recuperáveis. Inventariar também snapshots manuais e restaurações em andamento. Remover cópias sem finalidade remanescente e verificar o descarte. Manter o [registro mínimo de exclusões](../adr/ADR-218.md) enquanto houver dependências ou faltar evidência.
- Restaurar em isolamento e [reaplicar exclusões e restrições](../adr/ADR-217.md) antes de liberar acessos, automações ou reconstrução de índices. Preservar as metas separadas do [ADR-386](../adr/ADR-386.md) de perda máxima de 15 minutos de dados financeiros confirmados e retomada do serviço essencial em até 4 horas.

## Evidências necessárias

Simular divergência detectada 14 dias depois, documento substituído durante a janela, espaço excluído após o ponto escolhido e restauração ainda em andamento na expiração. Conferir consistência dos arquivos, isolamento, registro de exclusões e custo medido. A [L14](../architecture/GAPS.md) permanece aberta até comprovar a remoção e as dependências. A janela aprovada não define a retenção de auditoria nem a de dados ativos.
