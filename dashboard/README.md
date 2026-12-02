# Painel de chamados

Abra `index.html` no navegador. A página apresenta dados demonstrativos, permite buscar e filtrar por urgência e possui um botão para abrir o bot no Telegram e registrar um chamado.

O painel é uma interface de apresentação. Para conectar dados reais, substitua o array `exemplos` por uma chamada a um endpoint protegido do n8n, por exemplo:

```js
fetch('http://localhost:5678/webhook/monitor-civico/chamados')
```

O workflow atual mantém os relatos no armazenamento persistente do n8n. O esquema SQLite em `../database/schema.sql` é a base para uma evolução com banco externo ou uma API intermediária.
