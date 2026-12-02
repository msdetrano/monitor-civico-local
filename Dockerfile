FROM ghcr.io/n8n-io/n8n:latest

USER root

RUN mkdir -p /opt/monitor-civico-local/workflow /opt/monitor-civico-local/docs

COPY monitor-civico-conversacional.json /opt/monitor-civico-local/workflow/monitor-civico-conversacional.json
COPY workflow_monitor_civico.json /opt/monitor-civico-local/workflow/workflow_monitor_civico.json
COPY workflow_mapa_necessidades.json /opt/monitor-civico-local/workflow/workflow_mapa_necessidades.json
COPY README.md /opt/monitor-civico-local/README.md
COPY docs/ /opt/monitor-civico-local/docs/

RUN chown -R node:node /opt/monitor-civico-local

USER node

LABEL org.opencontainers.image.title="Monitor Cívico Local"
LABEL org.opencontainers.image.description="Monitoramento do Diário Oficial com n8n, Ollama e Telegram"
