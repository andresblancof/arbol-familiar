# Instrucciones para Claude

Lee `SKILL.md` antes de empezar. Tiene el método completo, de la primera pregunta a la página final.

- `familia/` tiene los datos reales y git la ignora. Si no existe, créala con `python3 scripts/nuevo.py "Nombre"`.
- `ejemplo/` es una familia inventada. No pongas ahí datos reales.
- Después de cada cambio: `python3 scripts/construir.py familia`.
- Antes de un commit, mira `git status`. No subas `familia/`, `salida/` ni fotos de la familia.
