$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot

Write-Host 'Subindo n8n...' -ForegroundColor Cyan
docker compose up -d

Write-Host 'Aguardando n8n ficar pronto...' -ForegroundColor Cyan
for ($i = 0; $i -lt 30; $i++) {
  try {
    $health = Invoke-WebRequest -UseBasicParsing http://localhost:5678/healthz -TimeoutSec 2
    if ($health.StatusCode -eq 200) { break }
  } catch { Start-Sleep -Seconds 2 }
}

Write-Host 'Importando workflow...' -ForegroundColor Cyan
docker compose exec n8n n8n import:workflow --input=/files/workflow_monitor_civico.json

Write-Host 'Testando Ollama no host...' -ForegroundColor Cyan
try {
  $tags = Invoke-RestMethod http://127.0.0.1:11434/api/tags -TimeoutSec 5
  $model = $env:OLLAMA_MODEL
  if (-not $model) { $model = 'llama3.2:3b' }
  $found = $tags.models | Where-Object { $_.name -eq $model }
  if ($found) { Write-Host "Ollama OK: modelo $model encontrado." -ForegroundColor Green }
  else { Write-Warning "Ollama respondeu, mas o modelo $model não apareceu em /api/tags." }
} catch { Write-Warning 'Ollama não respondeu em http://127.0.0.1:11434. Inicie o Ollama e execute este script novamente.' }

Write-Host 'Projeto disponível em http://localhost:5678' -ForegroundColor Green
