# UX-21 — Preferências de alertas e resumos

**Opção B aprovada** · v1.3 · 31/12/2026 · [Etapa 9](INDEX.md)

## Decisão de experiência

Como configurar os [alertas financeiros](../features/FEATURE-24.md) sem confundir as escolhas pessoais do espaço com as notificações de um computador?

| Opção | Organização | Benefício e risco |
|---|---|---|
| A · Por tipo de aviso | Listar risco, resumo e notificações com indicação de alcance em cada linha. | Acesso direto por assunto. A diferença entre os dispositivos pode passar despercebida. |
| B · Por local de aplicação | Separar “Para mim neste espaço” de “Só neste computador”. | Explicita quais escolhas acompanham o usuário. Exige mostrar o resultado de cada grupo quando apenas parte das mudanças for salva. |

![As mesmas preferências de alertas em lista ou agrupadas por espaço e computador](21-alertas.png)

**Opção B aprovada em 31/12/2026.** No [exemplo](21-alertas.svg), o usuário mantém o aviso de risco e o resumo semanal no aplicativo, mas deixa as notificações do sistema desativadas neste computador. A figura ilustra uma configuração possível.

## Fluxo e contrato aprovados

- Para o espaço, consultar e gravar em Automation as preferências do usuário autenticado com versão esperada e chave de intenção. Oferecer resumo desativado, semanal ou mensal. Manter alertas urgentes independentes. Aplicar a [RN-04.01](../business-rules/04-documentos-automacoes.md) ao risco de saldo negativo, com pré-alerta opcional desativado inicialmente.
- Em “Para mim neste espaço”, incluir três controles da [UX-32](32-alertas-planejamento.md) para avisos preventivos de orçamento, metas e projetos, inicialmente desligados. Nenhum altera o pré-alerta de saldo negativo ou suprime desvios confirmados.
- Em “Para mim neste espaço”, configurar os critérios de [gastos incomuns](41-gastos-incomuns.md) separadamente por categoria e moeda. Indicar quando falta histórico para a comparação. Permitir desligar esse critério sem perder o limite manual.
- Para o computador, manter o canal financeiro nativo desativado inicialmente por usuário e dispositivo. Exibir a permissão do sistema separadamente da escolha pessoal. Aplicar o [ADR-277](../adr/ADR-277.md) e preservar os canais de suporte, sugestões e segurança.
- Salvar apenas os grupos alterados. Informar o resultado de cada grupo, preservar alterações confirmadas e permitir repetir apenas o que falhou. A troca de espaço exige nova consulta e descarte de respostas tardias.
- Conferir dois computadores, usuários distintos, falha parcial, reconexão e [leitura sincronizada](../contracts/37-alertas.md). Desativar o canal local não marca alertas como lidos. Preservar privacidade e identificação dos controles por teclado e leitor de tela.

**Histórico · 31/12/2026.** Aprovada a opção B. O bloqueio de notificações pelo sistema operacional não altera a configuração do espaço. Ver [PB-37](../contracts/37-alertas.md).
