# Bitácora de Dédalo (crafteo)

Sigue el formato de `PROTOCOLO.md`. Cada entrada añade también una línea en el «Registro común» de `BITACORA.md`.

### 2026-12-17 — Encargo: amuleto Solar con Spirit (pendiente)
- Contexto: Minos pide un amuleto para Blasphemy + Despair automático.
- Objetivo: Solar Amulet, ilvl 75+, Spirit total ≥ 36 (implícito + prefijo), +3 to Level of all Spell Skills, 7-8% increased maximum Mana, +125 maximum Mana o más; sufijo libre recoup.
- Estado: pendiente (plan y coste en Divine).

### 2026-12-18 — Encargo: bastón para Sorceress Varashta «CoEA ArcNova» (pendiente)
- Contexto: segundo personaje (Disciple of Varashta, Cast on Elemental Ailment → Arc, Ice Nova + Cold Exposure, Frost Wall). Mínimo de la guía de OperatorOtter: bastón con +3 a todos los hechizos (o +4 a frío), +60% more damage y +30% de velocidad de lanzamiento.
- Objetivo (tramos de PoB 0.26):
  - Prefijo: +3 to Level of all Spell Skills (Evoker's, ilvl 55) / ideal +4 (Sorceror's, ilvl 78). Alternativa para Arc: +4/+5 to Level of all Lightning Spell Skills (Storming ilvl 55 / Thunderous ilvl 78).
  - Prefijo: «more Spell Damage» ≥ 58% (Occultist's 58-66, ilvl 46). Ideal: Incanter's 67-76 (ilvl 60), Glyphic 77-87 (ilvl 70), Runic 88-99 (ilvl 80).
  - Tercer prefijo (opcional): segundo «more» pequeño (hasta Lich's 35-40), o Gain % as Extra Lightning/Cold Damage (hasta 55-60, ilvl 80).
  - Sufijo: increased Cast Speed ≥ 29% (Sortilege 29-33, ilvl 45). Ideal Legerdemain 34-37 (ilvl 60) o superior.
  - Sufijos libres: increased Critical Hit Chance for Spells (hasta 90-109, ilvl 76), maná, Inteligencia.
  - Base: bastón de nivel de objeto 80+ (para los tramos altos).
- Estado: pendiente (plan, monedas, coste en Divine; comparar con comprarlo hecho).

### 2026-12-18 — Encargo: amuleto para Sorceress ArcNova (pendiente)
- Ver encargos/Dedalo - amuleto ArcNova.txt. Base Solar o Lapis, ilvl 75+: +3 hechizos, Spirit 47-50, 45-50% ES; secundarios % maná, resistencias, Int.

### 2026-12-18 — Motor de crafteo v2 (datos 1.0, Forgemark, desecración)
- Contexto: el usuario pide arreglar el programa de crafteo (Drive, carpeta «Datos y motor de crafteo PoE2 1.0», v1 del 16/12), revisar parches de GGG, la mecánica Forgemark de la liga y poe2db, y subirlo a Drive y GitHub.
- Resultado:
  - Pesos de Craft of Exile: el importador v1 dejaba 6.555 tramos sin emparejar y guardaba pesos por nombre de base. v2 empareja por texto+nivel, grupo y orden de tier, por grupo de base CoE: 63/67 grupos completos (faltan Grasping Mail, Belt, Ring especiales y 2 afijos de Crossbow).
  - Nuevos comandos: `forja` (Forgemark normal/greater/perfect y de mejora), `sangre` (Bloodvial), `desecrar` (huesos, Necromancy, facción, Abyssal Echoes).
  - Reglas 1.0.0/1.0.0b/1.0.0c con fuentes en `dedalo/data/reglas_crafteo_1.0.json`.
  - Copia en Drive: carpeta «v2 - 2026-12-18»; en GitHub: carpeta `dedalo/`.
- Estado: acierto (probado con un Solar de prueba) / condicional en tres puntos: lado del afijo nuevo en Forgemark, pesos Bloodforged, y de dónde salen las 3 opciones de la desecración (no publicado por GGG ni poe2db). poe2wiki bloqueó el acceso (Pendiente).
- Lección: comprobar la cobertura de pesos por grupo de base, no solo el total de tramos emparejados.
