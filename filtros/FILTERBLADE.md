# FilterBlade (filterblade.xyz) — cómo funciona y cómo lo usamos (Minos, 29/12/2026)
Fuente: FAQ oficial de FilterBlade y la propia web (versión 1.1.7298, 25/12/2026), leída el 29/12.

## Conceptos
- NeverSink = el filtro (reglas). FilterBlade = la web para personalizarlo (gratis).
- Un filtro es una lista ordenada de reglas: cada objeto baja de arriba abajo y lo atrapa la PRIMERA regla que cumple. Arriba = más prioridad.
- Show / Hide / Disable: Disable quita la regla (el objeto lo atrapa otra; si nadie, sale en ROSA = "catch all").
- Decorators: reglas que añaden estilo sin parar la búsqueda (útil p.ej. borde a corruptos).
- Economy vs Stable: Economy reajusta tiers cada ~4 h con poe.ninja; Stable casi fijo (para SSF).
- Límites del juego: tamaño 18–45; no se distingue un único de otro con la misma base; en PoE2 no se detecta el Tier del objeto (salvo condición "Tier" que FilterBlade sí ofrece en endgame magic/rare); no se leen mods de no identificados ni implícitos de corrupción ni qué mod está fracturado.

## Lo importante para EL MANCO
- Lo que guarda FilterBlade NO es el .filter, son los CAMBIOS (saveFile / save en la cuenta). Al cargar el save, aplica los cambios sobre la última versión + economía actual. Un .filter NO se puede importar ("no se desmonta una tarta en huevos").
- Por eso: nuestro trabajo debe vivir como saveFile (Advanced → Test Local Filter → "Download current saveFile" / "Load filter from saveFile"). Guardar el saveFile en filtros/ del repo.
- La versión web trae la sección "Economy Based Crafting Bases" ACTIVA con listas vivas (en GitHub viene comentada/vacía). 29/12: Lvl82 alto = 14 bases (incluye Solar Amulet, Sinister Quarterstaff, Prismatic Ring…), Lvl82 común = 25, Lvl81 alto/común, Lvl79.
- Secciones útiles (Customize): Endgame → "Highlight specific bases" (regla rápida por base), "Endgame Rares & Crafting" → "Add custom Show/Hide rule", "Economy Based Crafting Bases", "Rings, Amulets, Belts", "Weapons & Armours", "Exceptional & Identified Rules"; Misc → reglas propias generales. Las reglas propias NUEVAS sí permiten cambiar su prioridad; las existentes no.
- Clic derecho = menú con atajos ("Show Priority", mover base de tier, LOCK de tierlist).
- Simulate: pegar objeto (Ctrl+C en juego) → dice qué regla lo atrapa → "Find in Customizer".
- Modules: paquetes de cambios reutilizables en varios filtros (como joyas del árbol). Útil para "reglas EL MANCO" comunes a varios niveles de estrictez.
- Exportar: Download (archivo a Documents/My Games/Path of Exile 2, fiable) o Sync (sube a la cuenta PoE; requiere login OAuth del USUARIO; puede tardar hasta 10 min). Auto-updater = Patreon de pago.
- Actualizar: cargar el save y volver a exportar; diario la 1ª semana de liga, luego semanal.

## Reglas de agentes
- Minos no inicia sesión con la cuenta del usuario (OAuth lo hace él). Descargas al PC: solo con permiso.
- Banner de cookies: no aceptar.

## Búsqueda de alijo para waystones (regex) — Infernalist DC (29/12/2026)
Generado con poe2.re/waystone (datos parche 1.0.1.2.2), cliente en inglés. Resalta waystones SIN estos mods:
- Básica: "!tes|f l|ses|% ma|sk"
  tes = Monster Damage Penetrates #% Elemental Resistances · f l = Players have #% less Recovery Rate of Life and Energy Shield
  ses = #% less effect of Curses on Monsters · % ma = -#% maximum Player Resistances · sk = Players gain #% reduced Flask Charges
- Estricta: "!tes|f l|ses|% ma|sk|wn|emp"  (+ wn = less Cooldown Recovery Rate, emp = periodically Cursed with Temporal Chains)
Probado en juego por el usuario el 30/12/2026: FUNCIONA (pegar en el buscador del alijo, Ctrl+F, con comillas). Vale también para la Lich.
