# Arquitetura do Monitor Cívico Local

## Visão geral

O projeto é composto por um workflow n8n principal, conversacional, que recebe interações do Telegram e enriquece os chamados com APIs públicas.

## Workflow conversacional

```text
Schedule Trigger
  → deleteWebhook
  → Telegram getUpdates (long polling)
  → guardar e deduplicar atualizações
  → controlar estado da conversa
  → menu/consulta OU confirmação de relato
  → Ollama
  → Nominatim/OpenStreetMap
  → Open-Meteo clima
  → Open-Meteo qualidade do ar
  → gerar protocolo
  → enviar Telegram
```

O estado é controlado por `chat_id` e por etapas: `menu`, `categoria`, `endereco`, `descricao`, `confirmacao` e `processando`.

## Prevenção de duplicidade

O Telegram é consultado por long polling, com janela de 15 segundos e agenda de 25 segundos. Essa margem evita que duas execuções leiam a mesma atualização ao mesmo tempo.

Além disso, o fluxo mantém:

- `telegram_offset`: próximo `update_id` a consultar;
- `processed_update_ids`: histórico curto de atualizações já lidas;
- `confirmacoes`: chave de deduplicação da confirmação;
- `relatos_processados`: proteção contra geração de dois protocolos para o mesmo relato em uma janela de 10 minutos.

## Persistência

O workflow conversacional usa `staticData` do n8n, que é persistido no volume Docker `monitor_civico_n8n_data` e, neste ambiente, utiliza SQLite interno. O esquema em `database/schema.sql` representa uma evolução para uma tabela externa de chamados.

## Princípios do projeto

1. **Fonte identificável**: respostas enriquecidas informam as APIs consultadas.
2. **Falha tolerante**: indisponibilidade de uma API auxiliar não impede o registro do chamado.
3. **Não alucinação**: ausência de dados é apresentada como ausência de dados.
4. **Baixa barreira de acesso**: o Telegram funciona como interface principal.
5. **Observabilidade**: execuções e métricas ficam disponíveis no n8n.
