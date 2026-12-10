# Monitor Cívico Local

> Projeto acadêmico de automação cidadã com n8n, Telegram, Ollama e APIs públicas.

**Status:** protótipo funcional validado para demonstração acadêmica.

O **Monitor Cívico Local** é uma solução acadêmica de participação cidadã que usa **n8n**, **Telegram**, **Ollama/Llama** e APIs públicas para transformar problemas cotidianos do bairro em chamados organizados, enriquecidos e fáceis de acompanhar.

O projeto possui um fluxo principal:

1. **Assistente conversacional do Telegram**: recebe relatos, orienta o morador por botões, classifica categoria e urgência, localiza o endereço, consulta clima e qualidade do ar, gera protocolo e lista chamados abertos.

## Por que este projeto importa

Fontes públicas são úteis, mas nem sempre são simples de consultar. O projeto aproxima a informação do cidadão pelo canal que ele já utiliza, sem exigir uma aplicação complexa ou conhecimento técnico.

O sistema foi pensado para:

- facilitar o registro de problemas urbanos;
- evitar relatos sem localização ou sem contexto;
- classificar urgência em `baixa`, `media`, `alta` ou `crise`;
- enriquecer o chamado com dados de mapa, clima e qualidade do ar;
- acompanhar chamados abertos;
- manter a IA local, reduzindo dependência de serviços pagos;
- informar claramente quando uma fonte externa não responde, sem inventar dados.

## Demonstração do fluxo

```text
Morador no Telegram
        │
        ▼
Menu com botões → categoria → endereço → descrição → confirmação
        │
        ▼
Ollama/Llama classifica categoria, urgência, resumo e próximo passo
        │
        ├── Nominatim/OpenStreetMap: coordenadas e link do mapa
        ├── Open-Meteo: temperatura, chuva e condição climática
        ├── Open-Meteo Air Quality: índice de qualidade do ar
        └── n8n static data/SQLite interno: registro do chamado
        │
        ▼
Protocolo + resposta no Telegram + opção “Chamados abertos”
```

## Funcionalidades atuais

### Assistente do Telegram

- `/start` abre o menu principal;
- `Relatar problema` conduz o morador por etapas;
- categorias: buraco, iluminação, lixo, árvore, sinalização, transporte e outro;
- confirmação, correção e cancelamento;
- classificação de urgência com regras orientadas pelo prompt do Ollama;
- endereço informado pelo próprio morador usado na geocodificação;
- link para abrir o endereço no OpenStreetMap;
- clima atual e qualidade do ar no local;
- protocolo no padrão `MC-XXXXXXXX`;
- `Chamados abertos` lista os registros abertos mais recentes;
- deduplicação de confirmações e protocolos;
- polling Telegram em long polling para impedir leituras simultâneas da mesma atualização.

## Tecnologias

| Tecnologia | Função |
|---|---|
| n8n | Orquestração, decisões, chamadas HTTP e automações |
| Telegram Bot API | Interface conversacional e entrega das respostas |
| Ollama + `llama3.2:3b` | Classificação e resumo local |
| Nominatim/OpenStreetMap | Geocodificação e mapa |
| Open-Meteo | Clima e qualidade do ar |
| Docker Compose | Execução reprodutível do n8n |
| SQLite interno do n8n | Persistência do estado do workflow e dos chamados |
| HTML/CSS/JavaScript | Painel demonstrativo de chamados |

## Estrutura do repositório

```text
.
├── monitor-civico-conversacional.json  # workflow principal do Telegram
├── workflow_mapa_necessidades.json     # fluxo complementar/protótipo
├── dashboard/                          # painel demonstrativo
├── database/schema.sql                 # modelo relacional opcional
├── docs/
│   ├── ARQUITETURA.md
│   ├── INTEGRACAO_APIS.md
│   ├── METRICAS.md
│   ├── RELATORIO_ABNT.md
│   ├── TESTES_E_VALIDACAO.md
│   └── ROTEIRO_PITCH.md
├── Dockerfile
├── docker-compose.yml
├── docker-build.ps1
├── start-monitor.ps1
└── .env.example
```

## Pré-requisitos

- Docker Desktop com Docker Compose;
- Ollama instalado no host;
- modelo `llama3.2:3b` disponível no Ollama;
- um bot criado no Telegram pelo `@BotFather`;
- acesso à rede para consultar as APIs públicas.

## Configuração rápida

1. Clone o repositório:

   ```bash
   git clone https://github.com/msdetrano/monitor-civico-local.git
   cd monitor-civico-local
   ```

2. Crie o arquivo de ambiente:

   ```powershell
   Copy-Item .env.example .env
   ```

3. Preencha somente os valores locais em `.env`:

   ```env
   TELEGRAM_BOT_TOKEN=seu_token_do_bot
   TELEGRAM_CHAT_ID=seu_chat_id
   OLLAMA_MODEL=llama3.2:3b
   ```

4. Prepare o modelo local:

   ```bash
   ollama pull llama3.2:3b
   ```

5. Suba o n8n:

   ```bash
   docker compose up -d --build
   ```

6. Acesse `http://localhost:5678`.

7. Importe `monitor-civico-conversacional.json` para o workflow do Telegram.

8. Ative o workflow do Telegram e envie `/start` ao bot.

> O arquivo `.env` nunca deve ser commitado. O `.gitignore` já o protege.

## Como obter o `chat_id`

Depois de criar o bot e enviar `/start`, consulte:

```text
https://api.telegram.org/botSEU_TOKEN/getUpdates
```

Use o valor `message.chat.id`. Não publique o token nem a resposta completa da API em um repositório público.

## Teste de apresentação

No Telegram:

1. envie `/start`;
2. toque em `Relatar problema`;
3. escolha uma categoria;
4. informe um endereço, por exemplo `Rua Hélio, 39 - Vila Nova Galvão`;
5. descreva o problema;
6. toque em `Confirmar`;
7. aguarde o protocolo enriquecido;
8. volte ao menu e toque em `Chamados abertos`.

Para testar urgência alta/crise, use um relato realista, por exemplo: “árvore caída bloqueando a rua e atingindo a fiação”. A classificação é feita pelo Ollama e possui fallback para `media` quando não há informação suficiente.

## Evidências da demonstração

As imagens abaixo registram uma execução real do fluxo conversacional:

### Menu e chamados abertos

![Menu do bot e lista de chamados abertos](docs/evidencias/01-menu-e-chamados-abertos.png)

### Preenchimento e confirmação do relato

![Preenchimento e confirmação do relato](docs/evidencias/02-preenchimento-e-confirmacao.png)

### Protocolo com classificação e dados enriquecidos

![Protocolo, urgência, mapa, clima e qualidade do ar](docs/evidencias/03-protocolo-enriquecido.png)

### Consulta de clima

![Consulta de clima pelo Telegram](docs/evidencias/04-consulta-clima.png)

As capturas são evidências de demonstração e não substituem os testes descritos em [`docs/TESTES_E_VALIDACAO.md`](docs/TESTES_E_VALIDACAO.md).

## Armazenamento

No workflow ativo, os chamados são mantidos em `staticData` do n8n, persistido no volume Docker `monitor_civico_n8n_data`. O registro lógico possui protocolo, chat, categoria, urgência, endereço, descrição, resumo, coordenadas, clima, qualidade do ar e status `aberto`.

O arquivo [`database/schema.sql`](database/schema.sql) apresenta um modelo SQLite relacional para uma evolução futura. Ele não é conectado automaticamente ao fluxo atual; a documentação deixa essa separação explícita para evitar confundir o banco interno do n8n com uma tabela externa.

## Painel

O painel demonstrativo está em [`dashboard/index.html`](dashboard/index.html). Ele apresenta chamados de exemplo com filtros, urgência, endereço, mapa e link para abrir o bot no Telegram.

Para uma integração de produção, substitua os dados demonstrativos por um endpoint protegido do n8n ou por uma API intermediária que leia a tabela `relatos`.

## APIs públicas utilizadas

- Nominatim: conversão de endereço em latitude/longitude;
- OpenStreetMap: visualização do ponto no mapa;
- Open-Meteo Forecast: clima atual;
- Open-Meteo Air Quality: qualidade do ar;
- Telegram Bot API: mensagens e botões.

As APIs externas são tratadas com tolerância a falhas. Se mapa, clima ou qualidade do ar estiverem indisponíveis, o chamado continua sendo registrado e a resposta informa a indisponibilidade.

## Segurança e limites

- não versionar `.env`, tokens ou credenciais;
- trocar o token imediatamente se ele for exposto;
- `NODE_TLS_REJECT_UNAUTHORIZED=0` está no Compose apenas para o ambiente local com certificado/proxy próprio; não use essa configuração em produção;
- respeitar limites das APIs públicas e suas políticas de uso;
- não tratar a classificação da IA como decisão oficial ou emergência real;
- em situação de risco imediato, o cidadão deve acionar os canais oficiais de emergência;
- o projeto é um protótipo acadêmico e não substitui protocolos da prefeitura.

## Documentação acadêmica

- [`docs/RELATORIO_ABNT.md`](docs/RELATORIO_ABNT.md): relatório estruturado para adaptação ao padrão ABNT;
- [`output/pdf/Relatorio_Final_ABNT_Monitor_Civico_Local.pdf`](output/pdf/Relatorio_Final_ABNT_Monitor_Civico_Local.pdf): versão final diagramada para entrega universitária, com capa, sumário, referências e evidências fotográficas;
- [`docs/ARQUITETURA.md`](docs/ARQUITETURA.md): componentes e fluxos;
- [`docs/INTEGRACAO_APIS.md`](docs/INTEGRACAO_APIS.md): contratos e tratamento de falhas;
- [`docs/METRICAS.md`](docs/METRICAS.md): indicadores e critérios de sucesso;
- [`docs/TESTES_E_VALIDACAO.md`](docs/TESTES_E_VALIDACAO.md): validações realizadas;
- [`docs/ROTEIRO_PITCH.md`](docs/ROTEIRO_PITCH.md): roteiro objetivo para apresentação.

### Materiais de apresentação

- [`docs/arte_abertura_monitor_civico_local.png`](docs/arte_abertura_monitor_civico_local.png): arte de abertura em formato widescreen;
- [`docs/evidencias/`](docs/evidencias/): capturas reais da demonstração no Telegram;
- vídeo demonstrativo: acompanhar separadamente na entrega como `video_Marcos_Detrano.webm`.

Para uma entrega universitária, use o relatório ABNT como base, substitua os campos institucionais e finalize a formatação no Word ou LibreOffice conforme o manual da sua universidade.

## Licença acadêmica

Projeto desenvolvido para fins educacionais, demonstração de automação low-code, integração de APIs públicas e participação cidadã.
