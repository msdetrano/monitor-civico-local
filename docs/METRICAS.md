# Métricas e monitoramento

## Dados do chamado

Cada registro conversacional contém protocolo, `chat_id`, categoria, urgência, endereço, descrição, resumo, ação sugerida, latitude, longitude, URL do mapa, temperatura, chuva, qualidade do ar, status `aberto` e horário de criação.

## Indicadores para avaliação acadêmica

1. **Disponibilidade**: percentual de execuções concluídas sem erro.
2. **Tempo de resposta**: tempo entre confirmação e protocolo.
3. **Taxa de sucesso das APIs**: mapa, clima, ar e Telegram.
4. **Taxa de duplicidade**: deve permanecer zero após a deduplicação.
5. **Cobertura do fluxo**: menu, relato, confirmação, cancelamento, clima e chamados abertos.
6. **Rastreabilidade**: existência de protocolo e horário para cada chamado.

## Critérios de sucesso

- o `/start` abre o menu;
- cada atualização é processada uma única vez;
- um relato confirmado gera apenas um protocolo;
- o endereço informado aparece na resposta;
- falha de API auxiliar não apaga o relato;
- `Chamados abertos` lista registros persistidos;
- o n8n exibe as execuções para auditoria.
