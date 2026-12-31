# UX-23 — Revisão de acesso a recursos compartilhados

**Opção B aprovada** · v1.1 · 31/12/2026 · [Etapa 9](INDEX.md)

## Decisão de experiência

Antes de confirmar uma alteração de acesso a uma conta, projeto, documento ou carteira de criptoativos, como apresentar o público efetivo do recurso? Aplicar as regras de [visibilidade](../adr/ADR-174.md) e [delegação](../adr/ADR-176.md) em todos os casos.

| Opção | Revisão | Benefício e risco |
|---|---|---|
| A · Lista final | Mostrar quem terá acesso e oferecer consulta à lista anterior. | Facilita conferir um grupo pequeno. É possível deixar passar uma remoção involuntária. |
| B · Alterações em destaque | Mostrar quem ganha ou perde acesso, identificar quem mantém o acesso e oferecer a lista final. | Evidencia mudanças acidentais. Exige renovar a comparação se papéis ou vínculos mudarem. |

![Revisão de uma conta restrita com inclusão de Ana e retirada de Bruno](23-acesso.png)

**Opção B aprovada em 31/12/2026.** No [exemplo fictício](23-acesso.svg), o titular inclui Ana e retira Bruno da consulta à conta. Os documentos vinculados preservam suas permissões independentes. Consultar o recurso não concede o direito de editar ou compartilhar.

## Fluxo e contrato aprovados

- Cada domínio responsável oferece prévia e confirmação específicas para acesso, separadas da [edição cadastral](../contracts/23-cadastros.md). Informar espaço, recurso, versão esperada, modalidade e vínculos selecionados conforme a [MD-02](../data-model/02-acesso.md). Verificar a elegibilidade com Identity e apresentar os efeitos calculados pelo servidor.
- Ao passar para compartilhado, esclarecer que membros elegíveis futuros também poderão consultar. Restringir a mudança de modalidade ao titular. O delegado só pode gerir outros participantes elegíveis de um recurso restrito, preservando o próprio acesso e o do titular.
- Exigir confirmação da prévia vigente. Se o público ou a autoridade mudar, interromper a gravação e renovar a revisão autorizada. Auditar a mudança sem copiar conteúdo privado. Identificar inclusões e remoções em texto e permitir conferência por teclado.
- Verificar mudança concorrente de papel, retirada de acesso durante a revisão, retorno de membro com novo vínculo e remoção de resultados derivados em buscas, memórias, IA e tarefas de segundo plano.

**Histórico · 31/12/2026.** Aprovada a opção B. A lista final permanece disponível para consulta. Aplicar a mesma revisão nos quatro tipos de recurso.
