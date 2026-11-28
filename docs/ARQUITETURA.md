# Arquitetura

- **n8n:** agenda, chama APIs, toma decisões e envia alertas.
- **Querido Diário:** fonte pública filtrada por território e termos locais.
- **Ollama/Llama:** resume os trechos localmente, sem créditos externos.
- **Telegram:** entrega a mensagem final ao morador.

Quando `total_gazettes` é zero, o fluxo cria um contexto informativo, passa pelo mesmo processo de formatação e envia um aviso claro, sem inventar ocorrências.
