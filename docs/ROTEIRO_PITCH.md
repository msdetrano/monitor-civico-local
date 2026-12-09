# Roteiro de vídeo pitch — Monitor Cívico Local

**Duração prevista:** aproximadamente 3 minutos e 40 segundos.
**Formato:** leitura acompanhada de demonstração na tela.
**Objetivo:** apresentar o problema, demonstrar o fluxo e destacar a integração entre n8n, APIs e IA local.

## 0:00–0:25 — Abertura

“Olá. Este é o Monitor Cívico Local, um projeto de participação cidadã desenvolvido com n8n, Telegram, Ollama e APIs públicas.

O objetivo é transformar uma mensagem simples de um morador, como ‘há um problema de iluminação na minha rua’, em um chamado organizado, localizado, classificado e acompanhado por protocolo.”

**Mostrar:** nome do projeto e a tela inicial do bot.

## 0:25–0:55 — Problema

“No dia a dia, moradores identificam buracos, lixo acumulado, falta de sinalização, problemas de iluminação e árvores em situação de risco. Muitas vezes, essas informações ficam apenas em conversas informais e não são registradas com endereço, prioridade ou contexto.

O projeto propõe uma interface acessível pelo Telegram, sem exigir que o cidadão instale um aplicativo novo ou conheça sistemas de atendimento complexos.”

**Mostrar:** menu do Telegram com as opções `Relatar problema`, `Chamados abertos` e `Previsão do tempo`.

## 0:55–1:30 — Registro guiado

“Ao iniciar com `/start`, o morador escolhe a opção `Relatar problema`. Em seguida, seleciona uma categoria, informa o endereço ou ponto de referência e descreve a situação com suas próprias palavras.

Antes de processar o chamado, o bot apresenta um resumo para confirmação. O usuário pode confirmar, corrigir ou cancelar. Essa etapa reduz erros e deixa claro quais informações serão registradas.”

**Mostrar:** seleção de categoria, endereço, descrição e tela de confirmação.

## 1:30–2:15 — Automação e inteligência artificial

“Depois da confirmação, o n8n coordena todo o processo. O relato é enviado ao Ollama, executado localmente, para classificar a categoria, estimar a urgência entre baixa, média, alta ou crise, gerar um resumo e sugerir o próximo passo.

O endereço informado é consultado no Nominatim, usando dados do OpenStreetMap. Quando a localização é encontrada, o sistema gera um link para o mapa. Depois, o workflow consulta o Open-Meteo para obter temperatura, chuva, sensação térmica, vento e qualidade do ar.

Esses dados complementam o relato, mas não substituem a informação fornecida pelo morador. Se uma API externa falhar, o chamado continua sendo registrado e o sistema informa a limitação em vez de inventar um resultado.”

**Mostrar:** workflow no n8n, nó do Ollama, mapa e nós de clima.

## 2:15–2:50 — Resultado

“Ao final, o cidadão recebe um protocolo no formato `MC-XXXXXXXX`, a categoria, a urgência, o endereço, o resumo, o próximo passo, as informações ambientais e o link do mapa.

O resultado deixa de ser apenas uma mensagem solta: passa a ser um registro rastreável, que pode ser consultado posteriormente no próprio Telegram.”

**Mostrar:** protocolo final com mapa, clima e qualidade do ar.

## 2:50–3:15 — Consulta e monitoramento

“A opção `Chamados abertos` lista os registros recentes, permitindo visualizar protocolos, categorias, endereços e urgências. A opção `Previsão do tempo` consulta o clima atual da região.

No n8n, as execuções ficam disponíveis para acompanhamento. Assim, é possível observar o caminho da mensagem, o retorno das APIs, o processamento da IA e o envio da resposta.”

**Mostrar:** chamados abertos, previsão do tempo e canvas do n8n.

## 3:15–3:40 — Encerramento

“O diferencial do Monitor Cívico Local é integrar participação cidadã, automação low-code, APIs públicas, inteligência artificial local e rastreabilidade em uma única solução.

O projeto demonstra que o n8n pode ser usado não apenas para automatizar tarefas, mas para construir um serviço social acessível, observável e responsável.

Em resumo: o morador relata, o sistema organiza, as APIs enriquecem, a IA auxilia e o cidadão recebe uma resposta clara com protocolo. Obrigado.”

## Plano B se algo falhar

Se uma API externa estiver indisponível, mostrar um protocolo já registrado, abrir `Chamados abertos` e explicar que o sistema possui tratamento de falhas. Evite iniciar uma nova consulta durante a apresentação sem confirmar que o n8n e o Ollama estão funcionando.

## Frase final opcional

“Low-code não significa baixa complexidade: neste projeto, o n8n coordena estado, APIs, IA local, persistência, tratamento de falhas e comunicação com o cidadão.”
