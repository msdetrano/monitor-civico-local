# Monitor Cívico Local: automação cidadã com n8n, APIs públicas e IA local

> **Relatório acadêmico estruturado conforme a ABNT NBR 14724:2024. Confira as exigências específicas da Faculdade UniECAF antes da entrega final.**

**FACULDADE UNIECAF**
**GRADUAÇÃO EM INTELIGÊNCIA ARTIFICIAL E AUTOMAÇÃO DIGITAL**

**MARCOS DETRANO RODRIGUES JUNIOR**

## MONITOR CÍVICO LOCAL: ASSISTENTE CONVERSACIONAL PARA PARTICIPAÇÃO CIDADÃ

**SÃO PAULO – SP**
**2026**

---

## Resumo

Este trabalho apresenta o Monitor Cívico Local, uma solução de automação cidadã desenvolvida com a plataforma n8n, o Telegram, o modelo de linguagem local Ollama/Llama e APIs públicas. O sistema permite que moradores registrem problemas urbanos por meio de uma conversa guiada, informando categoria, endereço e descrição. O fluxo classifica a urgência, gera resumo e próximo passo, geocodifica o endereço e consulta informações complementares de clima e qualidade do ar. Ao final, o cidadão recebe um protocolo e pode consultar chamados abertos. A proposta demonstra como low-code, dados públicos e inteligência artificial local podem ser combinados em uma aplicação com rastreabilidade, tolerância a falhas e foco em utilidade social.

**Palavras-chave:** participação cidadã; n8n; Telegram; APIs públicas; inteligência artificial local; automação low-code.

## Abstract

This paper presents Monitor Cívico Local, a civic automation prototype that combines n8n, Telegram, a local Ollama/Llama model and public APIs. The system guides residents through the registration of neighborhood problems, classifies urgency, geocodes the reported address, retrieves weather and air-quality information, generates a tracking protocol and allows users to consult open requests. The project demonstrates how low-code orchestration, local artificial intelligence and public data can support accessible and traceable civic participation.

**Keywords:** civic participation; n8n; Telegram; public APIs; local artificial intelligence; low-code automation.

## 1 Introdução

Informações públicas podem estar disponíveis na internet e, ainda assim, permanecer pouco acessíveis para a população. Serviços de mapas e dados ambientais são fontes relevantes, mas exigem consulta, interpretação e organização. Ao mesmo tempo, problemas urbanos cotidianos dependem de registros com localização e descrição suficientemente claras para permitir encaminhamento.

O Monitor Cívico Local foi desenvolvido para aproximar essas duas necessidades. De um lado, oferece ao morador uma conversa simples pelo Telegram. De outro, coordena APIs públicas, inteligência artificial local, persistência e mensagens por meio do n8n.

## 2 Problema de pesquisa

Como utilizar automação low-code, APIs públicas e inteligência artificial local para facilitar o registro de problemas do bairro e transformar dados públicos em informação compreensível para os moradores?

## 3 Objetivos

### 3.1 Objetivo geral

Desenvolver um protótipo de monitoramento cívico que receba relatos pelo Telegram, organize os dados e produza respostas contextualizadas por meio de um workflow n8n.

### 3.2 Objetivos específicos

- criar uma interface conversacional com opções e etapas;
- registrar categoria, endereço e descrição do problema;
- classificar urgência em baixa, média, alta ou crise;
- utilizar Ollama/Llama sem depender de uma API de IA paga;
- geocodificar o endereço com Nominatim/OpenStreetMap;
- consultar clima e qualidade do ar com Open-Meteo;
- gerar protocolo rastreável;
- listar chamados abertos;
- tratar falhas externas sem descartar o chamado;
- documentar a solução para reprodução e avaliação acadêmica.

## 4 Justificativa

A escolha do Telegram reduz a barreira de acesso porque o usuário não precisa instalar uma aplicação específica. O n8n permite visualizar e auditar cada etapa do processo, tornando o protótipo adequado para demonstrar integração de APIs, automação e observabilidade. A utilização de Ollama local também cria uma alternativa didática para estudar IA sem enviar o conteúdo do relato a um provedor externo.

## 5 Fundamentação tecnológica

### 5.1 Automação low-code

Plataformas low-code representam processos por nós conectados. No projeto, o n8n coordena gatilho, consulta HTTP, lógica condicional, código JavaScript, tratamento de falhas e envio de mensagens.

### 5.2 APIs públicas

APIs permitem que a aplicação consuma dados de outras fontes. O projeto utiliza Telegram, Nominatim e Open-Meteo. A arquitetura diferencia o dado principal do enriquecimento: se clima ou qualidade do ar falhar, o registro do chamado permanece válido.

### 5.3 Inteligência artificial local

O Ollama executa o modelo `llama3.2:3b` localmente. O prompt exige resposta JSON com categoria, urgência, sentimento, resumo e ação sugerida. O workflow valida a urgência e usa `media` como fallback quando a saída não atende ao contrato esperado.

## 6 Metodologia

O desenvolvimento foi organizado em etapas: definição do problema; modelagem da conversa; construção do workflow n8n; integração do Ollama; integração de mapa, clima e qualidade do ar; criação do protocolo; testes de duplicidade, falha de API e persistência; documentação e preparação da demonstração.

## 7 Desenvolvimento da solução

### 7.1 Conversa guiada

O morador inicia com `/start`. O workflow mantém a etapa por `chat_id` e apresenta opções para relatar, consultar chamados ou consultar previsão do tempo. No relato, o usuário informa categoria, endereço e descrição. Antes do processamento, os dados são exibidos para confirmação.

### 7.2 Classificação e urgência

O Ollama recebe o contexto do relato e retorna uma estrutura controlada. As categorias de urgência são `baixa`, `media`, `alta` e `crise`. O sistema não substitui os canais oficiais de emergência; a classificação serve para organização e priorização demonstrativa.

### 7.3 Localização e dados ambientais

O endereço informado passa pelo Nominatim. Quando há coordenadas, o workflow monta um link do OpenStreetMap e consulta Open-Meteo. Quando a localização não é encontrada, o endereço original é preservado e a mensagem utiliza um link de busca textual.

### 7.4 Protocolo e chamados abertos

Após o enriquecimento, o n8n gera um protocolo no formato `MC-XXXXXXXX`, armazena o registro no estado persistente do workflow e envia a resposta ao Telegram. O botão `Chamados abertos` recupera os registros com status `aberto`.

## 8 Arquitetura

```text
Telegram → n8n → Ollama
                 ├→ Nominatim/OpenStreetMap
                 ├→ Open-Meteo
                 └→ armazenamento persistente do n8n
```

Para impedir duplicidade, o Telegram é consultado com long polling, offset persistido e histórico de `update_id`. Confirmações repetidas e geração repetida do mesmo protocolo são ignoradas em uma janela de proteção.

## 9 Resultados

O protótipo permite abrir o menu do bot, conduzir o registro por botões, confirmar ou cancelar um relato, classificar urgência, consultar mapa, clima e qualidade do ar, gerar protocolo, listar chamados abertos e visualizar execuções no n8n.

As validações locais confirmaram que o container n8n permanece saudável, que o endpoint de saúde responde HTTP 200, que a API do Telegram aceita consultas e que os nós JavaScript do workflow corrigido não apresentam erro de sintaxe. Também foi simulada a proteção contra confirmação duplicada: a primeira confirmação processa e a segunda não gera item adicional.

## 10 Limitações

O protótipo depende de conectividade com APIs públicas e do Ollama disponível no host. O armazenamento atual utiliza o estado persistente do n8n; uma implantação de produção deve migrar os chamados para PostgreSQL ou outro banco gerenciado, criar autenticação no painel e definir encaminhamento oficial para prefeitura ou subprefeitura.

O resultado da IA deve ser revisado em cenários reais. O sistema não deve ser usado como canal de emergência nem como decisão administrativa automática.

## 11 Conclusão

O Monitor Cívico Local demonstra uma aplicação prática de n8n como camada de orquestração. A solução conecta interação humana, IA local, APIs públicas, persistência, monitoramento e comunicação em um único processo. O principal resultado é reduzir a distância entre o cidadão e a informação, mantendo clareza sobre a origem dos dados e sobre as limitações do sistema.

## 12 Apêndice A — evidências da demonstração

As figuras a seguir documentam a execução do protótipo no Telegram.

### Figura 1 — Menu principal e consulta de chamados

![Figura 1 — Menu principal e consulta de chamados](evidencias/01-menu-e-chamados-abertos.png)

Fonte: elaboração dos autores (2026).

### Figura 2 — Registro e confirmação do problema

![Figura 2 — Registro e confirmação do problema](evidencias/02-preenchimento-e-confirmacao.png)

Fonte: elaboração dos autores (2026).

### Figura 3 — Protocolo com dados complementares

![Figura 3 — Protocolo com dados complementares](evidencias/03-protocolo-enriquecido.png)

Fonte: elaboração dos autores (2026).

### Figura 4 — Consulta de clima

![Figura 4 — Consulta de clima](evidencias/04-consulta-clima.png)

Fonte: elaboração dos autores (2026).

## Referências normativas

ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. **ABNT NBR 14724:2024: informação e documentação — trabalhos acadêmicos — apresentação**. Rio de Janeiro: ABNT, 2024.

ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. **ABNT NBR 10520:2023: informação e documentação — citações em documentos — apresentação**. Rio de Janeiro: ABNT, 2023.

ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. **ABNT NBR 6023:2025: informação e documentação — referências — elaboração**. Rio de Janeiro: ABNT, 2025.

## Referências

N8N. **Documentação da plataforma n8n**. Documentação oficial. Disponível em: https://docs.n8n.io/. Acesso em: 9 dez. 2026.

OLLAMA. **Ollama: executar modelos de linguagem localmente**. Documentação oficial. Disponível em: https://ollama.com/. Acesso em: 9 dez. 2026.

TELEGRAM. **Telegram Bot API**. Documentação oficial. Disponível em: https://core.telegram.org/bots/api. Acesso em: 9 dez. 2026.

OPEN-METEO. **Weather and Air Quality APIs**. Documentação oficial. Disponível em: https://open-meteo.com/. Acesso em: 9 dez. 2026.

OPENSTREETMAP. **Nominatim Search API**. Documentação oficial. Disponível em: https://nominatim.org/release-docs/latest/api/Search/. Acesso em: 9 dez. 2026.

## Orientações de formatação ABNT para entrega

Este arquivo é o conteúdo-base; o Markdown não substitui a diagramação final exigida pela universidade. Ao converter para Word ou PDF, aplicar a NBR 14724:2024 e o manual institucional: fonte legível tamanho 12 no corpo do texto; alinhamento justificado; espaçamento 1,5; recuo de primeira linha; margens superior e esquerda de 3 cm e inferior e direita de 2 cm; páginas numeradas; títulos hierarquizados; referências em seção própria; legendas e fontes nas figuras. Citações, quando incluídas, devem seguir a NBR 10520:2023 e as referências devem seguir a NBR 6023:2025.

### Checklist antes da entrega

- [ ] substituir instituição, curso, disciplina, autores, cidade e ano;
- [ ] conferir se a universidade exige capa, folha de rosto, folha de aprovação, resumo em língua estrangeira e sumário;
- [ ] gerar o sumário automático no Word ou LibreOffice;
- [ ] inserir as figuras no documento final com numeração, legenda e fonte;
- [ ] revisar citações e referências conforme o manual da instituição;
- [ ] exportar para PDF e conferir paginação, margens e quebras de página;
- [ ] anexar o link do repositório e, se solicitado, o arquivo JSON do workflow.
