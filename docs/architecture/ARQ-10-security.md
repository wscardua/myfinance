# ARQ-10 — Segurança e privacidade

**Em análise · ARQ-10.01 pendente** · v1.0 · 27/12/2026 · [Índice](../INDEX.md)

## Ponto de partida aprovado

Em 27/12/2026, o proprietário aprovou o [encerramento da ARQ-09](ARQ-09-review.md) e autorizou a abertura desta arquitetura.

- A [REV-04](REVIEW.md) prevê permissões por workspace e recurso, inclusive para documentos privados em espaços compartilhados. A granularidade da V1.0 está em discussão. Os papéis da [FEATURE 30](../features/FEATURE-30.md) ainda são preliminares.
- O servidor revalida o acesso no domínio responsável, inclusive nos [workers](ARQ-09-events.md). Aplicar as mesmas restrições aos indicadores, notificações, [memórias](ARQ-07-memory.md), [buscas e trechos recuperados](ARQ-08-documents.md) e respostas da IA.
- Manter os [MCPs administrativos e de usuário separados](../adr/ADR-086.md). A administração da plataforma não concede acesso automático a conteúdo privado. Preservar os contratos públicos dos oito domínios, os cálculos no [motor financeiro](ARQ-05-financial.md) e a [confirmação de mudanças financeiras propostas pela IA](../adr/ADR-046.md).

## ARQ-10.01 — Quem pode consultar um recurso em um workspace compartilhado na V1.0?

**Pendente de aprovação.** Em um espaço familiar com três participantes, uma pessoa quer compartilhar um extrato com apenas uma das outras duas. As duas têm o mesmo papel e podem consultar documentos compartilhados. Qual controle oferecer?

| Opção | Visibilidade do recurso | Consequência |
|---|---|---|
| A · Privado ou compartilhado com o espaço | Permitir acesso apenas ao titular ou a todos os membros cujo papel permita a consulta. | Configuração simples, mas o extrato precisa permanecer privado se o titular quiser excluir um dos membros elegíveis. |
| B · Incluir membros selecionados | Além dos dois modos anteriores, permitir escolher quais membros elegíveis podem consultar aquele recurso. | Resolve o exemplo no mesmo espaço, mas exige mostrar quem tem acesso e verificar os efeitos de revogações nos dados derivados. |

### Recomendação para validação

**Opção B.** Oferecer a seleção individual para contas, [carteiras de criptoativos](../features/FEATURE-32.md), [documentos](../features/FEATURE-28.md) e projetos. Exigir vínculo ativo com o workspace, permissão de consulta pelo papel e acesso ao recurso. A seleção apenas restringe o público elegível. A consulta por si só não concede edição ou compartilhamento.

No exemplo, testar que o terceiro participante não encontra o extrato pelo nome, por busca semântica ou por uma resposta da IA. Após revogar o acesso do segundo, repetir essas consultas e verificar indicadores derivados conforme a [L03](GAPS.md). A visibilidade de um documento e a de uma conta vinculada devem ser avaliadas separadamente.

## Pauta proposta

- Visibilidade inicial, responsáveis pelo compartilhamento, permissões por ação e efeitos de mudanças de papel.
- Autenticação, recuperação de acesso, múltiplos fatores, sessões e dispositivos.
- Privacidade por funcionalidade de IA, proteção contra instruções em documentos e acesso administrativo.
- Exportação, portabilidade, retenção, desativação e exclusão coordenada de dados e derivados.

As [lacunas L03, L05, L06, L09 e L14](GAPS.md) continuam abertas. A implementação aguarda a conclusão da arquitetura e da especificação.
