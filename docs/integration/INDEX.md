# Integrações da V0.1

**v0.2 · 31/12/2026** · [Mapa](map.yaml) · [Memória transversal](MEMORY.md) · [Critérios da V0.1](../roadmap/V01.md)

O [mapa](map.yaml) registra as direções de chamada e os contratos conhecidos. Os oito domínios vêm da [ARQ-01](../architecture/ARQ-01-solution.md). Desktop e Portal são consumidores. As 16 relações são planejadas. O mapa não representa a chamada da [PB-17](../contracts/17-configuracao.md) como acesso direto a Financial. A [SPEC-007](../specs/financial/SPEC-007.md) registra a separação entre configuração e cálculo. Confirmar o domínio responsável pela orquestração antes de criar a relação.

## FLOW-001 · Registrar despesa e recuperar o resultado

Pré-condições do cenário de aceite são uma sessão válida e uma conta autorizada em BRL com abertura de R$ 1.200,00. Criação e abertura têm intenções próprias. Ver [UX-01](../ux/01-area-de-trabalho.md) e [REV-03, REV-04 e REV-08](../architecture/REVIEW.md).

```mermaid
sequenceDiagram
  participant D as Desktop
  participant I as Identity
  participant F as Financial
  participant A as Analytics
  D->>I: GetWorkspaceContext
  D->>F: RecordExpense após confirmação de R$ 50,00
  alt Recibo recebido
    F-->>D: Operação confirmada
  else Resposta perdida
    D->>F: GetWriteOutcome com a mesma intenção
    F-->>D: Resultado autorizado ou pendência
  end
  opt Resultado confirmado e acesso vigente
    D->>F: GetAccountBalance
    D->>A: GetDashboard
  end
```

Financial é responsável por validar a intenção e balancear as partidas na mesma transação. O desktop não calcula o saldo. A consulta [PB-01](../contracts/01-gravacoes.md) tem nome provisório e revalida o acesso. Enquanto o resultado estiver incerto, preservar a intenção e impedir novo débito. Com acesso revogado, não revelar recibos ou valores. Com sucesso, esperar saldo de R$ 1.150,00 e resultado de −R$ 50,00 no mesmo corte.

## FLOW-002 · Criar conta e recuperar a intenção

[Conta privada](../specs/financial/SPEC-006.md) · Listar espaços e abrir o contexto. Consultar a origem da instituição antes de criar. Se a resposta se perder, consultar a chave no serviço de contas. Apenas após confirmar, conferir a lista e o saldo zero sem abertura. Nunca reutilizar a chave da despesa.

## FLOW-003 · Responder a chamado

[Atendimento direto](../specs/administration/SPEC-010.md) · O autor abre o protocolo. O administrador geral lista os chamados e responde. Consultar GetReplyOutcome se houver dúvida. Revalidar permissão antes de exibir a resposta ao autor. Nenhuma nota privada pode aparecer na lista pessoal.

## FLOW-004 · Enviar sugestão

Registrar a sugestão e consultar o protocolo pessoal. Manter canais de suporte e feedback de IA separados. A lista conjunta não amplia permissões.

## Atualizar o mapa

1. Confirme as relações na arquitetura e nos contratos. Use sintaxe JSON, um subconjunto de YAML. Acrescente o arquivo de contrato em fontes e uma REL com origem consumidora, destino fornecedor, operação, FEATURE e estado. Inclua o ID na SPEC afetada.
2. Ao implementar, indique estado `implementada` e caminho local em `codigo`. Para `verificada`, inclua também `evidencia`. Registre no fluxo as condições de erro, autorização, compatibilidade e testes que o mapa sozinho não expressa.
3. Rode `python3 tools/harness.py impact RecordExpense` e `python3 tools/harness.py validate`. Para uma mudança transversal, registre a consequência em `checkpoint integration` e referencie o evento local. Atualize a memória global se mudar a prioridade da entrega.

O impacto percorre relações cadastradas no sentido dos consumidores, evitando ciclos. Os indiretos são candidatos a revisão. O validador verifica IDs, arquivos, menção da operação no contrato e vínculos do fluxo. A inspeção das importações, dos privilégios e dos efeitos em execução cabe à revisão técnica.

**Histórico** · v0.2 acrescenta cadastro, suporte e sugestões ao fluxo de despesa da v0.1.
