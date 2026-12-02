# Testes e validação

## Validações executadas

| Verificação | Resultado |
|---|---|
| Container n8n | `running healthy` |
| Endpoint `/healthz` | HTTP 200 |
| API Telegram `getUpdates` | resposta `ok: true` |
| Webhook Telegram | vazio; polling habilitado |
| Sintaxe dos nós Code | validada sem erros |
| Menu `Chamados abertos` | validado em simulação |
| Primeira confirmação | gera `processar: true` |
| Segunda confirmação igual | gera zero itens adicionais |
| Polling | agenda de 25 s com long polling de 15 s |
| Duplicidade observada anteriormente | mesma atualização processada duas vezes |
| Correção aplicada | margem de execução + deduplicação |

## Cenário manual recomendado

1. enviar `/start`;
2. abrir `Relatar problema`;
3. escolher uma categoria;
4. informar endereço;
5. informar descrição;
6. confirmar;
7. verificar um único aviso de processamento;
8. verificar um único protocolo final;
9. voltar ao menu;
10. abrir `Chamados abertos` e conferir o protocolo.

## Resultado esperado

O relato deve apresentar protocolo, categoria, urgência, endereço, resumo, próximo passo, mapa, clima e qualidade do ar. Se uma API auxiliar falhar, o campo correspondente deve informar indisponibilidade sem impedir o envio do protocolo.

## Limite da validação

Os testes automatizados locais validam saúde do serviço, sintaxe e idempotência. O teste final de ponta a ponta depende de uma nova interação real do usuário no Telegram, porque uma mensagem de entrada não deve ser fabricada pelo sistema.
