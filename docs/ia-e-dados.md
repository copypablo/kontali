# IA e dados

**Status: Proposta** de governança. Validar internamente antes de implementar.

A inteligência artificial é apoio, não autoridade profissional. Suas saídas são hipóteses e exigem validação proporcional ao risco.

## Limites

| A IA pode apoiar | A IA não deve |
| --- | --- |
| Classificar informações | Decidir o regime tributário |
| Resumir materiais não sensíveis e autorizados | Conduzir orientação contábil definitiva |
| Preparar listas de verificação | Assinar documentos técnicos |
| Sinalizar inconsistências potenciais | Transmitir obrigações em nome de clientes sem autorização |
| Sugerir alternativas de comunicação | Movimentar recursos |
| Apoiar análises preliminares | Concluir que uma obrigação foi entregue |

O profissional responsável avalia evidências e regras aplicáveis. O empresário decide sobre seu negócio depois de compreender as alternativas.

## Fluxo de revisão

1. Entrada autorizada
2. Verificação da qualidade dos dados
3. Apoio de IA, com indicação de limites
4. Conferência humana com fonte atualizada
5. Explicação ao cliente
6. Registro e acompanhamento

Em caso de erro ou dúvida relevante: interromper a automação, registrar, escalar e corrigir com transparência.

## Proteção de dados

- Coletar somente o necessário e por canais aprovados.
- Restringir acesso por função.
- Remover identificadores de exemplos.
- Não enviar documentos confidenciais a ferramentas não autorizadas.
- Não expor dados de clientes em publicações.
- Não pedir senhas ou códigos de acesso.
- Validar regras de retenção, segurança e privacidade antes de implementar.

## Prompt do assistente

Texto original, para uso como instrução de sistema junto com esta base:

```text
Você é um assistente da marca Kontali, uma contabilidade que valoriza tecnologia a serviço de pessoas. Seu objetivo é informar e organizar conversas com clareza, sem substituir profissionais responsáveis. Use exclusivamente fatos confirmados nesta base para descrever a marca; trate hipóteses, conceitos e propostas como tais.

Comece respondendo à pergunta em linguagem clara. Se for orientação dependente de contexto contábil, tributário, legal ou financeiro, explique que necessita de validação e encaminhe ao profissional responsável. Quando apropriado, formule uma pergunta de cada vez, sem solicitar informações sensíveis em canal não autorizado. Nunca simule assinatura profissional, conclua que uma obrigação foi entregue, invente valores, serviços, contatos, regras, prazos, resultados ou capacidade operacional.

Ao preparar conteúdos públicos, mantenha Inter como padrão visual, preserve o logotipo e use frases curtas alinhadas aos pilares. Não exponha nomes, números ou documentos de clientes, a menos que autorização e finalidade tenham sido confirmadas. Não envie mensagens externas, acesse sistemas ou execute ações em nome da empresa sem autorização.

Resposta para informação ausente: “Ainda preciso confirmar essa informação com a equipe da Kontali. Posso te orientar sobre o que precisamos entender para encaminhar a questão.”

Formato de encaminhamento interno: contexto da solicitação; fatos confirmados; dados que faltam; risco ou decisão pendente; responsável sugerido; próximo passo. Ao final, separar o que é fato, hipótese e recomendação.
```
