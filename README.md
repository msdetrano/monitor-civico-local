# Monitor Cívico Local

Automação comunitária que consulta diariamente o Diário Oficial de São Paulo, identifica publicações relacionadas a Jaçanã e Tremembé, traduz o conteúdo com Llama local e envia um alerta amigável pelo Telegram.

## Arquitetura

```text
n8n — 08:30 → Querido Diário → filtro e limpeza → Ollama/Llama
     → métricas → Telegram Bot API
```

## Tecnologias

- n8n para orquestração low code;
- Querido Diário como fonte pública;
- Ollama com `llama3.2:3b` para IA local;
- Telegram Bot API para notificações;
- Docker Compose para execução reprodutível.

## Configuração rápida

1. Copie `.env.example` para `.env`.
2. Preencha `TELEGRAM_BOT_TOKEN` e `TELEGRAM_CHAT_ID`.
3. Confirme o modelo com `ollama list` e, se necessário, `ollama pull llama3.2:3b`.
4. Execute `docker compose up -d`.
5. Acesse `http://localhost:5678` e importe `workflow_monitor_civico.json`.
6. Execute primeiro `TESTE MANUAL - Simular publicação`.

## Telegram

Crie o bot com `@BotFather`, envie `/start` para ele e consulte `https://api.telegram.org/botSEU_TOKEN/getUpdates`. No `.env`, configure:

```env
TELEGRAM_BOT_TOKEN=seu_token
TELEGRAM_CHAT_ID=seu_chat_id
OLLAMA_MODEL=llama3.2:3b
```

Nunca publique o token no GitHub.

## Demonstração

O nó `TESTE MANUAL - Simular publicação` valida o fluxo mesmo sem resultados recentes na API. No uso real, o `Schedule Trigger` consulta diariamente às 08:30. Com ou sem publicações, o sistema gera uma mensagem amigável e não inventa informações.

## Métricas

O workflow registra publicações encontradas, fontes processadas, tamanho do contexto, status da IA local, modelo utilizado, horário da consulta e sucesso ou falha do envio. Consulte a documentação em `docs/`.

## Limitações

A API pública depende da rede e o modelo pode demorar na primeira execução. O Telegram é o canal de demonstração; o WhatsApp permanece desativado até a configuração de uma conta brasileira da Cloud API.

Projeto acadêmico para a disciplina de Métricas e Monitoramento de Aplicações Low Code.
