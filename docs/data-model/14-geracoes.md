# MD-14 — Trechos e vetores entre gerações de busca

**Opção B aprovada** · v1.2 · 30/12/2026 · [Etapa 7](INDEX.md)

## Base aprovada

A [ARQ-08](../architecture/ARQ-08-documents.md) prevê busca híbrida, [reprocessamento seletivo](../adr/ADR-117.md), [piloto isolado](../adr/ADR-120.md) e [retenção temporária da geração anterior](../adr/ADR-121.md). As duas opções permitem reaproveitar o cálculo de resultados comprovadamente compatíveis. A decisão trata de como guardar esses resultados no PostgreSQL.

| Opção | Armazenamento | Consequência |
|---|---|---|
| A · Cópias por geração | Gravar uma cópia física dos trechos e vetores em cada geração, mesmo ao reutilizar um cálculo anterior. | Simplifica o descarte de uma geração, mas repete dados enquanto coexistirem versões. |
| B · Referências a resultados imutáveis | Cada geração registra quais trechos e vetores utiliza. Manter uma única cópia dos resultados compatíveis da mesma versão documental. | Evita repetir dados inalterados, mas exige rastrear dependências antes de excluir ou restaurar uma geração. |

## Decisão aprovada · 30/12/2026

**Opção B.** Cada geração referencia os trechos e vetores imutáveis que utiliza, sem copiar resultados compatíveis já armazenados. Limitar o reaproveitamento ao mesmo workspace, cadastro e versão documental. Duas cópias independentes de um [original idêntico](../adr/ADR-131.md) preservam resultados e permissões próprios. Validar conteúdo, localização de origem, dependências, processamento e configuração efetiva conforme o [ADR-084](../adr/ADR-084.md). A igualdade do texto, por si só, não basta.

### Recorte físico aprovado

Documents mantém as tabelas no schema documents. Exigir workspace_id UUID e [referências compostas](01-chaves.md) que preservem o documento e sua versão. Manter a origem das [extrações e correções](13-metadados.md) e as versões dos [perfis por tipo](../ai/PROFILES.md).

| Tabela | Dados e integridade |
|---|---|
| index_generations | Identificar a geração, execução, versão documental, perfil, situação e instante de publicação. Separar a geração ativa das que estão em preparação, avaliação ou retenção. |
| chunks | Registrar trecho imutável, execução de origem, versão documental, texto, página ou seção, posição e identificação da configuração de segmentação. |
| embeddings | Vincular o vetor ao trecho, modelo, revisão, configuração, conteúdo e instante de criação. Preservar a geração de origem. Aplicar a dimensão prevista na [ARQ-04](../architecture/ARQ-04-data.md) para BGE-M3. |
| generation_items | Associar geração, trecho e vetor compatível quando disponível. As referências garantem que o vetor pertence ao trecho e que o trecho pertence à mesma versão documental. Indexar também no sentido inverso para localizar referências antes do descarte. |

- Publicar atomicamente a geração validada. Conferir se a versão documental e as revisões humanas permanecem vigentes. Revalidar o acesso ao workspace e ao recurso antes da publicação e em cada consulta, inclusive em workers e na recuperação pela IA.
- Impedir que uma consulta misture vetores incompatíveis. Preservar busca textual autorizada quando a vetorial estiver indisponível. Manter os pilotos fora dos resultados dos usuários e revalidar as fontes em qualquer restauração.
- Retirar de uso conteúdo excluído ou sem autorização imediatamente. Coordenar o descarte físico com novas referências e políticas de retenção. Ao retirar uma geração, remover apenas seus vínculos elegíveis para descarte. Conservar a identificação da origem dos resultados ainda referenciados. Não apagar um resultado ainda necessário a outra geração válida. Em caso de dúvida sobre compatibilidade, reprocessar o escopo afetado.

A [PB-15](../contracts/15-consulta-documental.md) vincula a referência temporária do trecho à geração consultada. Se ela for substituída, solicitar nova pesquisa mesmo quando o trecho físico for reutilizado.

### Verificações previstas

Para duas gerações de 100 trechos da mesma versão, com um vetor por trecho e 90 pares comprovadamente reutilizáveis, o modelo aprovado mantém 110 pares físicos e 200 vínculos enquanto ambas coexistem. Ao descartar a primeira geração, apenas os dez pares exclusivos dela são candidatos à remoção. A economia de armazenamento total e o tempo de consulta dependem de medição conforme a [REV-09](../architecture/REVIEW.md).

Se a revisão do modelo for incompatível, gerar novos vetores mesmo para texto idêntico. Se um acesso for revogado durante a troca de geração, a restauração posterior não pode reativar a permissão.
