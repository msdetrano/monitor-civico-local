$ErrorActionPreference = 'Stop'

Write-Host 'Construindo a imagem monitor-civico-local:latest...'
docker build -t monitor-civico-local:latest .

Write-Host 'Imagem criada com os workflows e a documentação atualizados. Para iniciar o projeto:'
Write-Host 'docker compose up -d'
Write-Host 'Para verificar:'
Write-Host 'docker image ls monitor-civico-local'
