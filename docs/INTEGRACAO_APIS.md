# Integração de APIs

## APIs ativas

| API | Uso no projeto | Autenticação |
|---|---|---|
| Telegram Bot API | Mensagens, botões, callbacks e polling | Token do bot |
| Nominatim/OpenStreetMap | Geocodificar o endereço informado | Não exige chave para uso moderado |
| Open-Meteo Forecast | Temperatura, chuva, sensação, umidade e vento | Não exige chave |
| Open-Meteo Air Quality | PM2.5, PM10, ozônio, NO₂ e AQI europeu | Não exige chave |
| Querido Diário | Publicações oficiais | Consulta pública |
| Ollama | Classificação e resumo local | Serviço local |

## Ordem de enriquecimento do chamado

```text
Relato confirmado
  → Ollama: urgência, resumo e próximo passo
  → Nominatim: latitude e longitude
  → Open-Meteo Forecast: clima
  → Open-Meteo Air Quality: qualidade do ar
  → protocolo e mensagem final
```

## Nominatim

O endereço digitado pelo morador é enviado ao endpoint de busca com o complemento `São Paulo, SP`. O fluxo usa o primeiro resultado e monta um link do OpenStreetMap.

Se o endereço não for localizado, o sistema conserva o endereço original e cria um link de busca textual. A mensagem não afirma que o ponto foi encontrado quando isso não ocorreu.

## Open-Meteo

Com as coordenadas do Nominatim, o workflow consulta:

```text
GET https://api.open-meteo.com/v1/forecast
current=temperature_2m,relative_humidity_2m,apparent_temperature,precipitation,weather_code,wind_speed_10m
```

Para qualidade do ar:

```text
GET https://air-quality-api.open-meteo.com/v1/air-quality
current=pm2_5,pm10,nitrogen_dioxide,ozone,european_aqi
```

Os nós possuem `continueOnFail`. Assim, uma falha de clima ou mapa não descarta o chamado principal.

## Serviços próximos

A antiga opção “Consultar serviços” foi substituída por “Chamados abertos”, que consulta os registros mantidos no estado persistente do workflow. Isso torna o botão útil para a demonstração e evita uma consulta externa sem retorno garantido.

## Tratamento de falhas

- timeout definido nos nós HTTP;
- fallback de urgência para `media` quando o retorno do Ollama não é válido;
- textos como “indisponível” quando uma API auxiliar falha;
- nenhuma resposta é fabricada para compensar ausência de dados;
- origem dos dados indicada na mensagem sempre que aplicável.
