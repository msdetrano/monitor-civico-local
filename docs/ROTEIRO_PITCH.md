# Roteiro objetivo para vídeo pitch

## Duração sugerida: 2 minutos e 30 segundos

### 0:00–0:15 — Gancho

“Um buraco, uma lâmpada apagada ou uma árvore caída parecem problemas simples, mas muitas vezes não existe um canal organizado para registrar, localizar e acompanhar essas ocorrências. O Monitor Cívico Local transforma uma mensagem de Telegram em um chamado estruturado.”

**Tela:** nome do projeto e a frase “Do relato do morador ao protocolo cidadão”.

### 0:15–0:35 — Problema e proposta

“O cidadão precisa de uma interface simples. A prefeitura e a comunidade precisam de informação organizada. Nossa proposta usa n8n para orquestrar APIs públicas e Ollama para interpretar o relato localmente, mantendo transparência quando alguma fonte não possui dados.”

**Tela:** Telegram → n8n → APIs → protocolo.

### 0:35–1:20 — Demonstração ao vivo

1. Abrir o bot e enviar `/start`.
2. Clicar em `Relatar problema`.
3. Escolher `Árvore` ou `Iluminação`.
4. Informar: `Rua Hélio, 39 - Vila Nova Galvão`.
5. Descrever: `Árvore próxima à fiação, com risco de queda`.
6. Mostrar a tela de confirmação.
7. Clicar em `Confirmar`.

Narrar: “O n8n envia o texto ao Ollama, que classifica a urgência, cria um resumo e sugere o próximo passo. Em seguida, o endereço passa pelo Nominatim. Com as coordenadas, consultamos clima e qualidade do ar no Open-Meteo. Se uma API auxiliar falhar, o relato continua válido e a mensagem informa a limitação.”

### 1:20–1:45 — Resultado

Mostrar no Telegram protocolo, categoria, urgência, endereço, resumo, próximo passo, informações ambientais e link do mapa.

“O resultado não é apenas uma mensagem: é um registro rastreável, com protocolo e contexto para acompanhamento.”

### 1:45–2:00 — Chamados abertos

Enviar `/start` e clicar em `Chamados abertos`.

“O morador também consegue consultar os chamados registrados, sem sair do Telegram.”

### 2:00–2:20 — n8n e monitoramento

Mostrar no canvas: long polling, controle de estado, Ollama, mapa, clima, qualidade do ar, protocolo e Telegram.

“O n8n oferece visibilidade de cada etapa, tempo de execução e falhas. Isso permite demonstrar automação low-code com observabilidade.”

### 2:20–2:30 — Diferencial e encerramento

“O diferencial é combinar participação cidadã, dados públicos, APIs externas, IA local e monitoramento em uma solução acessível. O Monitor Cívico Local não inventa informações: quando não encontra dados, informa a ausência e preserva a rastreabilidade.”

## Plano B para a apresentação

Se uma API externa estiver indisponível, mostrar a mensagem de fallback, abrir `Chamados abertos` para provar a persistência e usar o painel demonstrativo em `dashboard/index.html`.

## Mensagem final para os professores

“Este projeto demonstra que low-code não significa baixa complexidade: o n8n coordena estado, APIs, IA local, persistência, tratamento de falhas e comunicação com o cidadão em um fluxo auditável.”
