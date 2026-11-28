# Métricas e monitoramento

| Métrica | Objetivo |
|---|---|
| `total_publicacoes` | Quantificar resultados recuperados |
| `fontes_consultadas` | Medir documentos processados |
| `caracteres_contexto` | Controlar o volume enviado ao Llama |
| `status_ia` | Identificar sucesso ou ausência de dados |
| `consultado_em` | Rastrear a atualização do alerta |

Também devem ser observados disponibilidade da API, tempo de resposta do Ollama, falhas do Telegram e taxa de execuções concluídas.

## Critérios de sucesso

1. Execução diária no horário programado.
2. Mensagem compreensível com ou sem resultados.
3. Resumo sem fatos inventados.
4. Entrega no Telegram.
5. Métricas disponíveis no output do n8n.
