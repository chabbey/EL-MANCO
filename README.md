# EL MANCO — motor de builds para Path of Exile 2

Proyecto para diseñar y mejorar builds de PoE2 con cálculo real (Path of Building 2 sin interfaz), mejorando de liga en liga.

## Estructura

- `BITACORA.md` — bitácora común (Minos) y Registro común de todos los agentes. **Empieza por aquí.**
- `PROTOCOLO.md` — cómo escribe cada agente en su bitácora.
- `bitacoras/` — bitácoras de Dédalo, Pluto y Dante.
- `motor/` — scripts de Minos (Python que maneja el motor Lua de PoB2 0.26.0).
  - `sess.py` — sesión rápida (~0,5 s por cálculo): cargar, cambiar gemas/nodos, recalcular.
  - `lib.py` / `calib.py` — evaluación con presets (jefe "Pinnacle", mapas "None").
  - `lua_h.py` — utilidades (cambiar grupos de gemas, Spirit libre).
  - `sets9.py` — evalúa set 1 y set 2 de armas por separado.
  - `sweep_sup.py`, `greedy_sup.py`, `tree_opt.py`, `tree_realloc.py`, `anoint.py` — barridos de soportes, árbol y anoints.
- `dedalo/` — motor de crafteo de Dédalo (v2): `dedalo_craft.py`, datos y reglas 1.0. Ver `dedalo/LEEME.md` y lo aprendido en `dedalo/CONOCIMIENTO.md` (leer antes de cada encargo).
- `pobs/` — PoBs del personaje por versión (sin IDs de objeto ni URL), y referencias de poe.ninja.
- `estudios/` — estudios anteriores (+25% Ice Shot y Blood Mage, con nombres de la Divina Comedia).

## Agentes

- **Minos**: motor de cálculo.
- **Dédalo**: crafteo.
- **Pluto**: cerrado el 2026-12-18 (trade2 inaccesible). El mercado lo lleva **Minos** (poe.ninja); los precios de raros los pasa el usuario.
- **Dante**: líder y auditor.

## Reglas

- Solo objetos reales (propios, de personajes reales o anuncios pegados).
- Ideas de poe.ninja / Mobalytics sí; copiar builds no.
- Nombres de builds y versiones: Divina Comedia.
- Lo que el motor no sabe calcular se marca como **Condicional** y se prueba en el juego.

## Uso del motor

Requiere PoB2 0.26.0 (Lua) y el wrapper `pob_builder`. Rutas absolutas siempre (el motor cambia de directorio).
