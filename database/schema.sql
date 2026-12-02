CREATE TABLE IF NOT EXISTS relatos (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  protocolo TEXT NOT NULL UNIQUE,
  chat_id TEXT,
  categoria TEXT NOT NULL,
  urgencia TEXT NOT NULL CHECK (urgencia IN ('baixa','media','alta','crise')),
  endereco TEXT NOT NULL,
  descricao TEXT NOT NULL,
  resumo TEXT,
  sentimento TEXT,
  acao_sugerida TEXT,
  latitude REAL,
  longitude REAL,
  status TEXT NOT NULL DEFAULT 'Registrado',
  criado_em TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_relatos_urgencia ON relatos(urgencia);
CREATE INDEX IF NOT EXISTS idx_relatos_status ON relatos(status);
CREATE INDEX IF NOT EXISTS idx_relatos_criado_em ON relatos(criado_em);
