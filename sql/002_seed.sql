--
-- Semillas iniciales para Borapp
--

-- Insertar juegos si no existen
INSERT INTO games (slug, name, description)
VALUES
  ('mini1', 'Minijuego 1', 'Traducción español a bora'),
  ('mini2', 'Minijuego 2', 'Traducción bora a español')
ON CONFLICT (slug) DO NOTHING;

-- Insertar preguntas para mini1 (español → bora)
INSERT INTO game_questions (game_id, question, answer)
VALUES
  ((SELECT id FROM games WHERE slug = 'mini1'), '¿Cómo se dice "hola" en bora?', 'yaú'),
  ((SELECT id FROM games WHERE slug = 'mini1'), 'Traduce "gracias" al bora', 'baʔe'),
  ((SELECT id FROM games WHERE slug = 'mini1'), '¿Qué significa "buenos días" en bora?', 'hiʔra báe'),
  ((SELECT id FROM games WHERE slug = 'mini1'), 'Traduce "adiós" al bora', 'níra');

-- Insertar preguntas para mini2 (bora → español)
INSERT INTO game_questions (game_id, question, answer)
VALUES
  ((SELECT id FROM games WHERE slug = 'mini2'), '¿Qué significa "yaú" en español?', 'hola'),
  ((SELECT id FROM games WHERE slug = 'mini2'), 'Traduce "baʔe" al español', 'gracias'),
  ((SELECT id FROM games WHERE slug = 'mini2'), '¿Qué significa "hiʔra báe" en español?', 'buenos días'),
  ((SELECT id FROM games WHERE slug = 'mini2'), 'Traduce "níra" al español', 'adiós');