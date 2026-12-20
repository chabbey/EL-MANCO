# Bitácora — EL MANCO (PoE2 1.0, Conquerors of Wraeclast)

Registro de decisiones, aciertos, errores y pendientes. Cada entrada: fecha, qué se decidió, con qué cifras (motor Minos, set 1, nivel 90, preset jefe "Pinnacle" / mapas "None") y si salió bien.

Convención de cifras: "jefe" y "mapas" sin Despair = lo realista; "con Despair" = Despair siempre puesto (irreal a mano). En builds con Power Siphon se excluye "Full Culling DPS".

---

## Resumen de la evolución (Blood Mage, sapos)

| Fecha | PoB | Cambio principal | Jefe (con Despair) | Jefe (sin Despair) | Mapas (sin Despair) | EHP |
|---|---|---|---|---|---|---|
| 17-dic | v1 (`pobs/now5`) | punto de partida | 382k | — | — | 19,7k |
| 17-dic | v2 (`pobs/now7`) | Nascent Hope, Lavianga's Spirits, Damnation Call, 3 nodos | 428k | 353k | 481k | 19,3k |
| 17-dic | v3 (`pobs/now8`) | Blight Mantle (+2 Greater Mind), Eagle Circle, Zalatl en casco, Mind en Sunsplinter, sin Clarity | 507k | 429k | 625k | 20,2k |
| 18-dic | v4 (`pobs/now9`) | Varita Sorrow Cry (+4 frío, 45% + 13% more, 23% cast, 49% crit hechizos, runa +1 hechizos) | **802k** | **674k** | **966k** | 20,3k |

Resultado del día: ×2,1 de daño contra jefes con algo más de EHP y resistencias al máximo.

---

## Decisiones

- **Seguir con los sapos (Dark Consequences) y no cambiar a Exsanguinate.** Exsanguinate real (personaje de poe.ninja con Mageblood + Morior) ≈ 145–165k contando Corrupted Blood a mano; sapos 382k ya entonces.
- **Escalar por niveles de hechizos de frío / maldición, "more Spell Damage" y maná**, no por % de daño.
- **Pecho Blight Mantle (10 div) + Eagle Circle (50 ex)**: +22% jefe / +30% mapas realistas, EHP +5%. Las dos piezas se tapan las resistencias entre sí (frío ↔ rayo).
- **No comprar Rift Circle (5 div), Cataclysm Knuckle (9 div), Pain Knot (2 div), Viper Spiral (7 div)**: +0–3% o peor que el Chimeric Band.
- **Mantener el Chimeric Band**: su 38% de daño de rayo cuenta (+2,3%).
- **Varita Sorrow Cry** con runa **+1 a todos los hechizos** (mejor que +90 de maná: +10–12% frente a −2% EHP).
- **Anoint: Aspiring Genius** (+10%). Cooked descartado (−4% EHP, menos daño).
- **Despair automático**: Spellslinger + Ritual Cadence **no funciona** en el juego (probado). Plan B: Blasphemy + Despair con amuleto Solar (Spirit total ≥ 36 con el equipo v4).
- **Ice Shot (monje)**: Asphyxia's Wrath > Cadiro's Gambit contra jefes tras el nerf 1.0; Cadiro solo para mapas.

## Aciertos (lo que el motor predijo bien)

- Ganancia por niveles: cada +1 nivel a hechizos de frío / maldición / todos los hechizos ≈ +15–16%. Confirmado con The Vertex, runas y varitas.
- El maná escala a los sapos: +1.000 de maná ≈ +25–32%.
- Calibración contra personajes reales de poe.ninja: Exsanguinate 126k (ninja 149k) y sapo 1,48M; desvío ~16–25% por la configuración, relativo correcto.
- Comparación justa de Despair: punto de equilibrio 47% de tiempo puesto; Blasphemy compensa en mapas.

## Errores (y cómo se detectaron)

| Error | Corrección | Lección |
|---|---|---|
| Recomendé quitar Lifetap | El usuario vio que gastaba el maná; el motor confirmó coste de 236 maná/s | Medir coste y regeneración antes de quitar un soporte de coste |
| Usé efectos antiguos de Cadiro's Gambit (poe2db desactualizado) → "Cadiro mejor" | Notas oficiales 1.0: Diamond pasa a Lucky, Crescendo sin +60% por salto | Contrastar siempre con las notas oficiales del parche actual |
| Dije que la velocidad de lanzamiento no contaba | Los anillos comparados tenían la misma velocidad | Variar una sola cosa por prueba |
| Dije que el +4 a frío no importaba (leí niveles sin recalcular) | Recalculado: sin varita EW nivel 29, con +4 frío nivel 33 | Recalcular antes de leer salidas del motor |
| Dije que "more damage with spells that cost Life" no contaba | El motor sí lo aplica (Sanguimancy) | No afirmar sin medir; marcar como Condicional lo que el motor no sabe |
| El motor trata Withered como daño en el tiempo | En PoE2 es +5% de daño de caos recibido por acumulación (máx. 10) | El motor (PoB 0.26) tiene huecos: Withered, Corrupted Blood, Cadiro, weapon sets |
| No comprobé la Inteligencia al cambiar el pecho | Faltaban 7 de Int (150/157) | Revisar requisitos de atributos en cada cambio de equipo |
| Transcribí a mano un código PoB y salió corrupto | Extraer por partes con huella (sha256) | Verificar todo dato transferido con hash |

## Huecos conocidos del motor (PoB 0.26.0)

- No calcula Corrupted Blood (Exsanguinate) ni el efecto de Cadiro's Gambit.
- Withered: lo modela como daño en el tiempo (incorrecto para PoE2 1.0).
- Weapon sets: hay que emularlos (set1 / set2) a mano.
- Las líneas "Bonded" de las runas no cuentan.
- Spellslinger: no modela su Spirit ni cómo se dispara.
- "Full Culling DPS" infla las cifras con Power Siphon.

## Pendientes

1. **Amuleto Solar** para Blasphemy + Despair: Spirit total ≥ 36, +3 a hechizos, % de maná y maná plano (objetivo de Dédalo).
2. **Probar Withering Touch** en el grupo de Elemental Weakness (en lugar de Fire Mastery): ¿se acumulan 10 Withered? Estimado +25–30%.
3. **Comprobar en el juego** si el bonus "spells that cost Life" llega a los sapos.
4. **Wither Away** (3 puntos): +4–6% en mapas; buscar qué 3 puntos rinden menos.
5. **Optimizador**: que el motor pruebe solo nodos, gemas y stats y saque una lista de lo que más compensa por punto y por divine (cuando el usuario lo indique).
6. Monje Chayula Ice Shot: subida de nivel con la guía.

---

## 2026-12-18 — Siguientes puntos del árbol (barrido del motor, PoB v4, sin Despair)

Barrido de 952 caminos de 1-4 puntos. Ganancia por punto (daño jefe / EHP):
1. Ingenuity (1 pt): +2,0% daño, +1,1% EHP.
2. Lightning Penetration (1 pt, +2,9%; 2 pts +5,4%): cuenta por el daño de rayo de Archmage.
3. Mental Alacrity (3 pts): +8,1% daño, +0,5% EHP.
4. Spell Critical Damage (1 pt): +2,4%.
5. Sacrificial Blood (4 pts): +8,0%.
Defensa: Core of the Guardian (4 pts) +9,6% EHP; Wide Barrier (4 pts) +9%.
Wither Away (3 pts): el motor no lo mide (Withered mal modelado); estimado +4-6% en mapas. Condicional.

## Registro común (una línea por entrada de cualquier agente; ver `PROTOCOLO.md`)

- 2026-12-17 · Minos · decisión · Seguir con sapos; Exsanguinate descartado (145–165k vs 382k) · BITACORA.md#decisiones
- 2026-12-17 · Pluto · precio · Cadiro 4,63 div (−75%/7 d), Asphyxia 0,04 div · bitacoras/pluto.md
- 2026-12-17 · Minos · acierto · Pecho Blight Mantle + Eagle Circle: +22% jefe / +30% mapas · BITACORA.md#resumen-de-la-evolución-blood-mage-sapos
- 2026-12-17 · Minos · error · Cadiro evaluado con efectos antiguos; corregido con notas 1.0 · BITACORA.md#errores-y-cómo-se-detectaron
- 2026-12-17 · Dédalo · pendiente · Plan amuleto Solar con Spirit · bitacoras/dedalo.md
- 2026-12-18 · Minos · acierto · Varita Sorrow Cry + runa +1 hechizos: 802k jefe (×2,1 desde 382k) · BITACORA.md
- 2026-12-18 · Minos · error · Spellslinger + Ritual Cadence no automatiza Despair (probado en juego) · BITACORA.md#decisiones
- 2026-12-18 · Minos · decisión · Orden de puntos: Ingenuity, Lightning Penetration, Mental Alacrity, Spell Crit Dmg, Sacrificial Blood · BITACORA.md
- 2026-12-18 · Minos · decisión · Sorrow Cry: precio visto 188 div (anuncio, Condicional). Plan: craftear otra varita antes de vender. Sin ella: Woe Cry+runa +1 = −23% jefe; varita con un solo «more» = −19% · BITACORA.md
- 2026-12-18 · Minos · decisión · Segundo personaje: Sorceress Varashta CoEA ArcNova (semana próxima). Encargo de bastón a Dédalo · bitacoras/dedalo.md
- 2026-12-18 · Minos · pendiente · Encargo amuleto ArcNova a Dédalo · encargos/Dedalo - amuleto ArcNova.txt
- 2026-12-18 · Minos · decisión · Pluto cerrado (tarea programada borrada): trade2 inaccesible; poe.ninja lo mira Minos y los raros los pasa el usuario · archivo/pluto_tarea_programada.md
- 2026-12-18 · Minos · decisión · Instrucciones de Dante actualizadas: sin Pluto, Dédalo en conversación propia, memoria en GitHub, build vigente sapos · bitacoras/dante.md
- 2026-12-18 · Dédalo · crafteo · Motor de crafteo v2: pesos CoE arreglados (63/67 bases), Forgemark, Bloodvial y desecración; reglas 1.0.0c · bitacoras/dedalo.md
- 2026-12-18 · Minos · decisión · Plan de leveo Sorceress ArcNova: Chronomancer con Ice Nova+Snap en campaña, Frost Wall a jefes; paso a Varashta (CoEA+Arc) con bastón Dédalo + foco +1 + ~5k ES · doc «Sorceress ArcNova — plan de leveo (1.0)»
- 2026-12-18 · Dédalo · crafteo · Amuleto +4 a hechizos (guía Anime Princess 1.0: +3 fracturado + Essence of the Breach + Sibilant): Spirit ~103 Greater Chaos; propuesto para el Blood Mage · bitacoras/dedalo.md
- 2026-12-18 · Minos · estudio · Árbol vs sapo 1,48M: su maná sale del equipo (anillos 207/214+4%, amuleto 208, cinturón 107, guantes 84, runas en casco/botas/pecho, bastón set 2 216), no del árbol. Prueba motor: Crimson Power en vez de Sanguine Tides = mismo daño, +208 vida, EHP 20,3k→21,2k (+4,5%); se pierde Blood Reservoir y el leech persistente (no medible) · Pendiente de decisión del usuario
- 2026-12-18 · Minos · acierto · v5 (árbol rehecho con el usuario): jefe realista 674k→718k (+6,6%), con Despair 802k→842k; EHP 20,3k→22,4k (+10%); vida 2.276→2.511; maná 2.897→3.139. Whispers of the Flesh no lo mide el motor (≈+17,6% estimado). Dynamism +6,5% solo con la condición «habilidad disparada» activada · pobs/now10_v5_arbol_whispers.xml
- 2026-12-18 · Minos · error→corrección · El motor se quedó corto con v5: crudo 674k→670k (decía «igual»), el usuario notó «mucho más daño». Creado motor/correcciones.py: activa «habilidad disparada» (sapos = disparados; Dynamism +7,2%) y aplica Whispers of the Flesh x1,176. Corregido: v4 674k → v5 845k (+25%), con Despair 802k → 990k (+23,5%). A partir de ahora toda comparación pasa por correcciones.py · motor/correcciones.py
- 2026-12-18 · Minos · decisión · Creado conocimiento/reglas_de_experiencia.md (reglas generales de creadores fiables + lo aprendido) y optimizador por perfiles motor/optimizador.py (daño / equilibrado / defensa). Nueva regla en PROTOCOLO: lo no medible se investiga, no se deja así · conocimiento/reglas_de_experiencia.md
- 2026-12-18 · Minos · error→corrección · «Storm Charged» no se podía medir porque en los datos se llama «Stormcharged» (una palabra): búsqueda por nombre exacto falló. Medido: +4,3% por sí solo; con él, los 3 nodos de Elemental Penetration solo suman +0,5% (la penetración se satura). Esos 3 puntos se pueden mover · conocimiento/reglas_de_experiencia.md
- 2026-12-18 · Minos · estudio · Optimizador por perfiles sobre v5 (con correcciones; Whispers x1,176 aplicado al informar). Daño: 845k→1,06M (+26%), EHP 22,4k→22,1k, quita 3 nodos de área de hechizo (clear no medido) y mete Sacrificial Blood (+15% coste de vida, riesgo). Equilibrado: 845k→988k (+17%) y EHP 22,4k→24,1k (+7,8%). Defensa: solo +7,8% EHP con −4,9% daño (el árbol da poca defensa; la defensa sale del equipo). Recomendado: equilibrado · estudios/optimizador/
- 2026-12-18 · Minos · estudio · Mods de joya (Sapphire) medidos sobre v5: Unmaking 18% crit dmg +2,9%, Annihilating 12% crit +2,3%, Triggered 16% +2,2%, Enchanting 4% vel. +2,2%, Mystic 12% +1,7%, Chaotic +0,9%, Hexing 4% +0,4% (solo vía Despair), área/duración de maldición y «of Mind» 0 (MoM ya al 100%). Recuperación de maná no medible en EHP pero clave con MoM · conocimiento/reglas_de_experiencia.md
- 2026-12-18 · Minos · acierto · v6 aplicada por el usuario (árbol equilibrado + 4 Sapphire: crit dmg, Triggered, cast speed, spell dmg): jefe corregido 845k→1,145M (+35%), con Despair 990k→1,334M; EHP 22,4k igual. Cada joya aporta +4,2% a +5,3%. Joya de maldición descartada: magnitud de maldición ≈+0,4% por 4% (solo vía Despair) · pobs/now11_v6_equilibrado_joyas.xml
- 2026-12-18 · Minos · estudio · Runa Legacy of Cursecarver (+3 a nivel de maldiciones en varita; se crea con Aldur's Legacy 42,7 div + Cursecarver 0,004 div): +33,1% de daño sustituyendo la runa de +1 a hechizos, +54,3% si se pudiera añadir sin quitar nada. Es la mejora más grande encontrada por divino. Idea a probar en el juego: Cursecarver con Elemental Weakness como maldición aleatoria (+4) en el set 2 · Pendiente de dinero
- 2026-12-18 · Usuario+Minos · acierto · v7: el usuario cambió los 3 Elemental Penetration (saturados) por Master of Hexes + 3 Curse Effect en set 1. Medido: jefe 1,145M→1,169M (+2,1%), con Despair 1,334M→1,405M (+5,4%), EHP igual. Master of Hexes acorta la duración de maldición un 25% (posible efecto extra en Impending Doom/disparo de sapos, no medido) · pobs/now12_v7_maldicion.xml
- 2026-12-19 · Dédalo · crafteo · Clase más jugada: Master at Arms 23% (poe.ninja); piezas a craftear: espada 2M física, guantes/amuleto +melee, anillos físico+vida · bitacoras/dedalo.md
- 2026-12-19 · Minos · estudio · poe.ninja (19/12, top 100 por daño de cada clase, DPS según el PoB de cada jugador): Acolyte (92% sapos) mediana 3,9M; Blood Mage 3,1M; Infernalist 3,0M (EHP 9,5k); Deadeye Spiral Volley 2,9M; Master at Arms 1,0M; Assassin 0,9M; Titan 0,9M; Gemling 0,87M; Infiltrator 0,39M. Los sapos (Dark Consequences) dominan el top 100 general. Solo Acolyte-sapos supera claramente al Blood Mage-sapos (≈+25% en mediana). Nuestro v7 (≈1,4M con Despair en nuestro motor) está por debajo del puesto 100 de Blood Mage (2,6M): margen en equipo (runa Cursecarver +33%)
- 2026-12-19 · Minos · estudio · Grupo de Elemental Weakness medido (v7): Fire Mastery vale +13,7% (da +1 nivel a EW); Cold Mastery da lo mismo pero no se suma con Fire Mastery (varias masteries = 0); cambiar Fire Mastery por Heightened Curse −9,6%, por Atalui's Bloodletting −13,7%. Mantener el grupo como está. En Mobalytics no hay guías de sapos 1.0; referencia: NickZiri «One-Button Frogpocalypse» (0.5)
- 2026-12-19 · Dédalo · crafteo · Crafteos para currency (web): esencia+desecración, fracturas, Sanctification en cetros, apuestas de Bloodvial; AVISO posible tope ilvl 64 en Forgemarks · bitacoras/dedalo.md
- 2026-12-19 09:15 Minos: equipo completo de NomadXXxuu (mejor Blood Mage sapos, usa Legacy of Cursecarver en Runeseeker's Call con runas x2) en estudios/referencias/NomadXXxuu_equipo.md para Dédalo.
- 2026-12-19 · Dédalo · encargo · A Minos: medir Legacy of Cursecarver (+3 maldiciones) frente a Hedgewitch (+1 hechizos) en la varita Sorrow Cry, y la opción +6 (Runeseeker's Call) · encargos/Minos - Legacy of Cursecarver en varita.txt
- 2026-12-19 · Dédalo · crafteo · Estudio a fondo: reglas de marcas confirmadas (tope ilvl 64 solo en el normal, mismo lado, una reforja), crafteados/Astrid/aleaciones, guía de bastón de anime princess; nuevo comando `bucle` · dedalo/CONOCIMIENTO.md
- 2026-12-19 · Dédalo · crafteo · Vertex con +3-5 maldiciones (Cultivation): ~10-15 div, 2,65 orbes de media (Rango); presupuesto 30 div · dedalo/planes/vertex_maldiciones_v1_2026-12-19.md
- 2026-12-19 · Dédalo · crafteo · Decisión del usuario: craftear el Vertex con maldiciones (no comprar uno de +3 a 24 div); presupuesto 30 div · dedalo/planes/vertex_maldiciones_v1_2026-12-19.md
- 2026-12-19 · Dédalo · método · Nueva regla en PROTOCOLO.md: barrido histórico de parches (origen → hoy, oficial y extraoficial) para adquirir conocimiento; aplicada al Cultivation Orb/Vertex · dedalo/CONOCIMIENTO.md
- 2026-12-19 · Dédalo · estudio · Pecho ES Heart of Ice (Anime Princess): método y probabilidad observada ~6% · dedalo/CONOCIMIENTO.md
- 2026-12-19 · Dédalo · encargo · Precios del pecho Heart of Ice pedidos a Minos (Pluto cerrado) · encargos/Minos - precios pecho Heart of Ice.txt
- 2026-12-19 · Dédalo · método · Nueva técnica de ingesta de crafteos de la comunidad (fichas + observaciones + estimación Wilson) · dedalo/ingesta/METODO.md
- 2026-12-19 · Dédalo · estudio · 3 vídeos de bilibili ingeridos (bucle de marcas en arma y amuleto Spirit) · dedalo/ingesta/recetas/
- 2026-12-19 · Dédalo · encargo · A Minos: posibilidades del Vertex (4 originales/4 cultivados, atributos justos) y del amuleto con bucle de marcas · encargos/Minos - posibilidades Vertex y amuleto.txt
- 2026-12-19 · Dédalo · crafteo · Ningún afijo de raro da niveles de maldición; fuentes: Vertex, Legacy (+3, ~47 div), Jiquani's Soul Core of Malediction (+1, ~0,66 div). Pedido a Minos medir hueco de varita y Sunsplinter vs focus · encargos/Minos - posibilidades Vertex y amuleto.txt
- 2026-12-19 · Minos · estudio · Respuesta a los 3 encargos de Dédalo (base v7). Legacy of Cursecarver +33,8% (Jiquani −0,3%, no). El +1 a hechizos SÍ sube las maldiciones (neto +2). EW topa en 40. Vertex +4: +63% (pierde crit) a +74%, pero EHP −30% hasta recolocar ~31% frío y ~27% rayo (luego −8%); ningún caso rompe atributos; mejor «Skill Gems have no...». Legacy+Vertex: +121%. Amuleto: +4 hechizos +15,7% > %vida > Spirit (no medible sin gema). Sunsplinter no se cambia (sin ella −42% daño, −27% EHP). Precios Heart of Ice en el encargo · encargos/
- 2026-12-19 · Dédalo · decisión · Con las medidas de Minos: Vertex aceptar cualquier +3 o más (recolocar frío/rayo antes); Legacy sí; Jiquani no; Sunsplinter se queda; amuleto: primero +4 hechizos, no Spirit · dedalo/planes/
- 2026-12-19 · Dédalo · decisión · Propuesta 30 div: runas de resistencia → Vertex (reserva 15) → amuleto +4 (4) → ahorro Legacy; vida % en amuleto descartada (~50 div para +3% EHP). Confirmación pedida a Minos · dedalo/planes/presupuesto_30div_2026-12-19.md
- 2026-12-19 · Dédalo · encargo · A Minos: orden de prioridades de afijos del amuleto y del peor anillo, con mínimo aceptable · encargos/Minos - prioridades amuleto y anillo.txt
- 2026-12-19 · Dédalo · datos · PoB actual del usuario (nivel 92) guardado para Minos · pobs/now9/usuario_nv92_2026-12-19.xml
- 2026-12-19 · Dédalo · método · Hilo autónomo Dédalo↔Minos para decidir los 30 div (turnos en el archivo, termina con ACUERDO) · encargos/HILO Dédalo-Minos - decidir 30 div.md
- 2026-12-19 · Usuario+Minos · decisión · Spirit del amuleto (+42, en lugar de +36 ES): Vitality II en Archmage (regen ~50→75 vida/s) + Blasphemy con Despair para mapas (+12% vs sin Despair); en jefes apaga Blasphemy y lanza otra Despair a mano (1,38M). Spirit queda a 0: Clarity II no cabe. Blasphemy rinde −7% frente a lanzarla · encargos/Minos - posibilidades Vertex y amuleto.txt
- 2026-12-19 · Dédalo+Minos · decisión · ACUERDO 30 div: amuleto +4 (4) → Vertex hasta +3 (15) + runas C2 el mismo día → anillo solo si ≤3 div → Spirit fuera → resto ahorro Legacy. Total +81% daño · dedalo/planes/presupuesto_30div_2026-12-19.md
- 2026-12-19 · Dédalo · crafteo · Amuleto +4 HECHO: la esencia quitó el ES, calidad Caster 40%. Breach queda como fractured crafted (bloquea marcas) · dedalo/planes/presupuesto_30div_2026-12-19.md
- 2026-12-19 · Dédalo · corrección · Vaal Cultivation Orb: un solo uso por objeto (ya con afijo Vaal no admite más). Cambia la ruta del Vertex · dedalo/CONOCIMIENTO.md
- 2026-12-19 · Dédalo · decisión · Vertex: comprar ya cultivado con maldiciones (~24 div) en vez de craftear (~27 de media, un orbe por casco y bases sin cultivar a ~7 div) · dedalo/planes/presupuesto_30div_2026-12-19.md
- 2026-12-19 · Dédalo · método · Nueva regla en PROTOCOLO.md: no dar nada por hecho (mecánicas confirmadas en la versión actual y precios del día antes de gastar) · PROTOCOLO.md
- 2026-12-19 · Dédalo · encargo · A Minos: medir anillo Brimstone Circle (1 div) y runa de maldiciones del Vertex de 22 div antes de pagar · encargos/Minos - medir anillo Brimstone Circle y Vertex 22div.txt
- 2026-12-19 17:40 · Minos · medida · PoB nuevo del usuario (pobs/now13_v8_vertex_amuleto4.xml): Vertex +3 maldiciones (+8% Attributes, conserva crit, Equipment no attr, runa Idol of Egrin) y amuleto +4 hechizos (pierde ES, maná 121→101). Jefe 2,047M (+75%), con Despair 2,522M, pero res 77/45/51/75 y EHP 15.162. Arreglo medido mejor que C2: mantener Idol of Egrin (vale +6%); pecho 2 Greater Mind→Greater Glacial, Medved's Tending→Greater Storm, Sunsplinter Mind→Storm → res 77/76/78/75, jefe 2,000M (+71% sobre nv92), EHP 19.324, vida 2.404.
- 2026-12-19 17:50 · Minos · medida · PoB v9 (pobs/now14_v9_res_arregladas.xml): res 77/76/78/75, jefe 2,047M (+75% sobre nv92), con Despair 2,522M, EHP 20.256, vida 2.503. Cambios: botas nuevas corruptas (Chimeric Urge: +125 vida, +123 maná, +23% frío, +31% rayo crafteado, runa Greater Body Rune +75 vida), 1 Greater Glacial en el pecho, Greater Storm en Sunsplinter. Mejor que el plan C2: conserva Idol of Egrin y Medved's Tending.
- 2026-12-19 18:40 · Minos · límite del motor · La Ritualist de Queen's Procession no se puede medir: PoB 0.26 (y el de poe.ninja) no incluye Queen's Procession ni calcula cuántas veces se dispara Shadow Illusion al recibir golpes mientras corres (le da 0 DPS). Con el PoB de CoW_WevRit sale 0,66M de 'Full DPS', pero viene de Mace Strike, Molten Shower, etc., no del enjambre. Solución pendiente: modelo a mano (golpe de la explosión × golpes por segundo del enjambre, ~0,14-0,3 s), validándolo con daño visto en el juego.
- 2026-12-19 18:55 · Minos · motor · Nuevo modelo motor/modelos/queens_procession.py para la Ritualist (Queen's Procession + Shadow Illusion). Por qué hacía falta: PoB no tiene Queen's Procession y a la explosión le pone el ritmo de la velocidad de ataque del arma. Cálculo: daño por explosión (de PoB) / (0,3 s / (1+CDR)). CoW_WevRit (nivel 97, pobs/referencias/ritualist_CoW_WevRit.xml): 173,8k por explosión, CDR 44% → 4,8 explosiones/s → ~0,83M contra Pinnacle corriendo el 100% del tiempo (con el intervalo de 0,14 s de Dreamcore serían 1,24M). Calculado, SIN VALIDAR en el juego. Blood Mage v9: 2,05M.
- 2026-12-19 19:10 · Minos · motor · Modelo Queen's Procession corregido: (1) la CDR de los soportes del grupo de Queen's Procession (Cooldown Recovery II = +40) se pasa a mano, porque PoB borra ese grupo; (2) se prueban los dos sets de armas (la build de maná tenía el set 2 activo y daba 3k por explosión). Resultados contra Pinnacle, corriendo el 100% del tiempo: maná/frío (Goy04, Twisted Empyrean) 337k por explosión × 4,67/s = 1,57M, EHP 11,2k (vida 1, CI); vida/fuerza (CoW_WevRit) 174k × 6,13/s = 1,07M, EHP 21k; caos (bilibiligaozisr) 166k × 4,67/s = 0,77M, EHP 29,6k. Blood Mage v9: 2,05M, EHP 20,3k. Calculado, SIN VALIDAR.
- 2026-12-19 19:40 · Minos · urgente · El usuario vendió por error la Sorrow Cry. Medido: sin varita 0,48M; con +4 frío solo 0,87M; con +4 frío, Cast, Crit y 45% more crafteado 1,58M (la Sorrow Cry hacía 2,05M). La base tiene que ser Siphoning Wand (Power Siphon). Encargo a Dédalo en encargos/Minos - varita nueva tras vender Sorrow Cry.txt
- 2026-12-19 · Dédalo · regla+receta · Regla 5: nunca decir nada sin saberlo al 100%. Varita: Sinistral Necromancy + Omen of the Liege + Preserved Jawbone para el prefijo de Amanamu 43-49% more Spell Damage con hechizos que cuestan vida · dedalo/CONOCIMIENTO.md
- 2026-12-19 · Dédalo · regla · Regla 6: antes de recomendar, comparar alternativas y dar solo la mejor · PROTOCOLO.md
- 2026-12-19 19:56 · Usuario · REGLA · No ser complacientes ni mentir. Si no se sabe algo al 100%: «no lo sé». Sin ánimos ni consuelos, solo mejoras. Añadida a PROTOCOLO.md para todos los agentes. Además: el usuario ya tiene varita nueva (peor que la Sorrow Cry) y no va a gastar más por ahora; el hilo de la varita queda cerrado sin compra.
- 2026-12-19 20:00 · Minos · medida · v10 (pobs/now15_v10_varita_attuned.xml): varita nueva Attuned Wand (+4 frío, 19% Cast Speed, 74% Elemental Damage desecrado, 43% more crafteado, runa Hedgewitch). Jefe 1,626M (−21% frente a la Sorrow Cry, 2,047M), con Despair 1,986M. EHP 20.145. Resistencias iguales. Pierde Power Siphon (la base no lo da), el 49% de Crit for Spells y el 13% more.
- 2026-12-19 20:10 · Minos · medida · Runeseeker's Call sobre la v10. Actual 1,63M; actual + «+6 to Level of all Curse Skills» 2,21M (+36%); Runeseeker's Call como la de NomadXXxuu (runas ×2: +6 maldiciones, +2 hechizos, 120% Spell Damage, 112% Crit for Spells, 14% extra de todos los elementos) 2,43M (+50%); sin la Legacy (sin el +6) 1,14M, peor que la actual; con el Bonded de 100% Crit Damage (no se sabe si funciona fuera de Shaman) 2,84M. EW topa en 40. El Vertex de Nomad NO lleva maldiciones (el del usuario lleva +3). Precios poe.ninja: Runeseeker's Call 194-200 div; Aldur's Legacy 56 div. Los 7,9M de poe.ninja de Nomad son de otro cálculo (su configuración); no se pueden comparar con el motor.
- 2026-12-19 20:20 · Minos · estudio · Equipo de NomadXXxuu pieza a pieza sobre la v10 (cambiando solo esa pieza, sin Bonded). Daño (y lo que rompe): Ring 1 Breach +23% (frío 76→24, caos 75→58, EHP −24%); Amulet +27% (fuego 77→57, vida −150); Gloves +20% (fuego 50, rayo 55); Ring 2 +13% (frío 63); Body +10% (EHP +16%, caos 67); Boots +7% (res rotas); Focus en lugar de Sunsplinter −20%; su Vertex (sin maldiciones) −38% frente al nuestro. Patrón: su ventaja está en Cast Speed, Crit for Spells y Spell Damage en joyería y guantes, y maná en todo; nuestras resistencias dependen de esas mismas piezas. Siguiente paso: un optimizador de equipo que mantenga las resistencias ≥75.
- 2026-12-19 20:20 · Minos · optimización de equipo · Cambiar líneas muertas de la joyería por Cast Speed y Spell Damage, sin tocar resistencias: +47% (2,40M) con EHP −1,5%. Solo los sufijos de Cast Speed: +34%. Avisos: el recoup del amuleto no lo valora el motor; quitar +29 Str del anillo 2 deja la fuerza en 38/45. Encargo a Dédalo: encargos/Minos - joyeria con Cast Speed sin perder resistencias.txt
- 2026-12-19 20:15 · Minos · pedido · Pedido de piezas a Dédalo por prioridad (amuleto con Cast Speed, anillo 2, anillo 1) · encargos/Dédalo - PEDIDO piezas (amuleto y anillos).txt
- 2026-12-19 20:22 · Usuario+Minos · regla · Formato fijo para los pedidos de piezas a Dédalo (fichas por prioridad con mínimos de base y valores antes de calidad). Añadido a PROTOCOLO.md
- 2026-12-19 20:25 · Usuario+Minos · error y arreglo · Minos explicó mal la defensa (dijo «vida» cuando el personaje aguanta con MANÁ por Mind Over Matter; la vida es el recurso de los hechizos). Para no empezar de cero en cada conversación: nuevo PERSONAJE.md, de lectura obligatoria al empezar. · PERSONAJE.md
- 2026-12-19 · Dédalo · plan · Guantes con crit (sufijo 30-34%, sin esencia) y maná; conflicto de huecos de sufijo con 3 resistencias, pregunta a Minos · dedalo/planes/guantes_crit_v1_2026-12-19.md
- 2026-12-19 20:55 · Dédalo · barrido de la red · 3 crafteos nuevos (botas ES doble fractura con Incurable Hide 3/8; cetro +4 minions + Spirit; beneficio barato botas/relleno). Sin cambios de parche que afecten a recetas; guías Cast Speed Blood Mage de anillo/guantes son de 0.3 y no valen · dedalo/CONOCIMIENTO.md, dedalo/ingesta/
- 2026-12-19 · Dédalo · método · Regla 7 y nuevo verificador de planes (dedalo/verificar_pasos.py): detecta dos esencias, omens que sobran, huesos equivocados, Forgemark normal >64, objeto fracturado, Cultivation repetido · PROTOCOLO.md
- 2026-12-19 21:20 · Minos · estudio · Vídeo de farmeo de zonas de jefe (KaidGames2, patrocinado por RMT: fiabilidad baja). Resumen y precios · estudios/referencias/farmeo_jefes_kaidgames_19dic.md
- 2026-12-19 22:05 · Minos · pendiente · El motor da 7,7 s de duración a Elemental Weakness sin aplicar el −60% de Imminent Doom (el usuario dice que no son 7 s). Con el −60%: ~3,1 s (~2,0 s con Compressed Duration II). Pendiente: el usuario mira la cifra real en el juego (recordatorio para el 20/12).
- 2026-12-19 · Dédalo · dato · Curse less duration Bloodforged solo en cascos (no cinturón); alternativa Compressed Duration II (35% less). Para Minos: medir con los sapos · dedalo/CONOCIMIENTO.md
- 2026-12-19 · Dédalo · encargo · A Minos: sapos antes por supervivencia (Compressed Duration II, 35% less) · encargos/Minos - sapos antes (Compressed Duration II).txt
- 2026-12-19 · Dédalo · dato · 28% Cast Speed del anillo de Nomad = 20% × calidad Caster 40% del Breach Ring (confirmado poe.ninja). Pregunta a Minos: calidad Caster o Mana · dedalo/CONOCIMIENTO.md
- 2026-12-20 · Dédalo · encargo · A Minos: comparar Siphoning (Power Siphon, 30% cast) vs Attuned (curse mag 15%, exposure 28%) · encargos/Minos - comparar 2 varitas (20-12).txt
- 2026-12-20 09:08 · Minos · medida · Runeseeker's Call en venta sobre la v10 (1,63M): 269 div (Extra all Elements, 56% crit, Corrupted) 2,15M (+32%); 270 div (Extra Lightning, sin corromper) 2,10M (+29%); 399 div (480% Spell Damage) 2,18M (+34%); 190 div (runas de frío, sin niveles) 0,88M. Recomendada la de 269. Mageblood (Jade/Granite/Diamond/Bismuth) en lugar del cinturón: 1,88M (+16%), EHP 27,1k (+35%). Con la varita, EW llega a 40 justo con el +3 del Vertex: sin él EW 38 y −27%; el casco no se puede quitar. Precios poe.ninja 20/12: Runeseeker's Call 240-255, Aldur's Legacy 90, Mageblood media 417.
- 2026-12-20 · Dédalo · respuesta · Runeseeker's Call: runas cambiables en A (corrupta) y B; solo runas, no almas; recomendación A (2,15M, 269 div); medir Fenumus y Perfect Glacial en el hueco · encargos/Minos - RESPUESTA Runeseeker's Call (20-12).txt
- 2026-12-20 09:15 · Minos · medida · 5º hueco de Runeseeker's Call: gana la Saqawal que ya lleva la A (2,15M / 2,60M con Despair). Glacial y Desert 2,10M; Fenumus 2,00M (2,66M con Despair solo si el Bonded de físico funciona). Compra recomendada: A (269 div) sin cambiar runas · encargos/Minos - RESPUESTA Runeseeker's Call (20-12).txt
- 2026-12-20 09:25 · Minos · estudio · Prioridades con la varita A (base 2,151M / 2,597M Despair, res 77/76/78/75), cambiando líneas muertas sin tocar resistencias: anillo 1 (Adds cold to Attacks + 38% Lightning Damage → 28% Cast Speed + 47% Spell Damage) 2,558M +19%; amuleto (19% Recouped → 30% Cast Speed) 2,516M +17%; anillo 2 (26% Fire Damage → 20% Cast Speed) 2,389M +11% (quitar +29 Str rompe Str 38/45); guantes (+205 Accuracy → 32% Crit Chance) 2,322M +8%. Juntos joyería 3,175M (+48%), con guantes 3,427M (+59%). Sunsplinter: sus +niveles valen el 37% (sin ellos 1,361M); un focus solo puede tirar +1 a hechizos (prefijo) → no cambiar. Spirit libre 4; Clarity II pide 20 (faltan 16). Spirit solo sale en amuleto (prefijo, hasta 47-50) y pecho (hasta 57-61). Pecho de Nomad +7,8% daño, EHP 23,3k, +51 Spirit, pero caos 75→67.
- 2026-12-20 09:30 · Minos · pedido · A Dédalo, prioridad 1: anillo 1 con 28% Cast Speed + 47% Spell Damage + 200 maná, frío ≥52 y caos ≥17 (+17% solo, +19% con el Skill Speed) · encargos/Dédalo - PEDIDO 1 anillo 1 (20-12).txt
- 2026-12-20 · Dédalo · respuesta · Pedido 1 anillo 1: Sapphire Ring (frío implícito) + Essence of the Breach + Sibilant 40% → Cast 28 / Spell Damage 47; riesgo 1/3 de perder el Spell Damage · encargos/Dédalo - PEDIDO 1 anillo 1 (20-12).txt
- 2026-12-20 · Dédalo · encargo · A Minos: equilibrar resistencias con anillo Torment Nail (10 div, sin frío) y guantes Chimeric Hand (5 div, cast 9% + vida) · encargos/Minos - equilibrar anillo Torment Nail y guantes Chimeric Hand (20-12).txt
- 2026-12-20 09:50 · Dédalo · barrido de la red · 2 crafteos nuevos: amuleto +4 hechizos con Spirit y Cast Speed dirigido (Skittering + Catalysing Exaltation; útil para la prioridad 2 de Minos) y anillos de minions de la Genesis Tree con Bloodvial (beneficio). 1.0.0c (17/12) confirma Sanguar Resin/Thread/Oil; hasta 1.0.0c Hotfix 5 nada de crafteo · dedalo/CONOCIMIENTO.md, dedalo/ingesta/
- 2026-12-20 09:55 · Minos · decisión · Cinturón Heavy Belt «Maelström Bind» (4 div, elegido por el usuario por las cargas) + Fenumus' Rune of Spinning en guantes: 2,248M (+4,5%), EHP 20,0k, res 77/76/76/75. Pedido del anillo 1 actualizado: frío ≥8 (antes 52), caos ≥17 · encargos/Dédalo - PEDIDO 1 anillo 1 (20-12).txt
- 2026-12-20 10:00 · Minos · medida · PoB v11 (Runeseeker A + Maelström Bind): 2,151M / 2,597M, EHP 20,2k, res 77/76/78/75, EW 40, Despair 34 (coincide con lo previsto). Guantes: Spinning 2,248M (+4,5%); Spinning + cambiar +205 Accuracy por 32% Crit Chance 2,427M (+12,8%); por 9% Cast Speed 2,358M (+9,6%). Los guantes necesitan conservar fuego 37, rayo 9, caos 14, vida y maná · pobs/now16_v11_runeseeker_maelstrom.xml
- 2026-12-20 · Dédalo · corrección · La reforja solo fractura el afijo de la marca, no todo el objeto (visto en los guantes del usuario) · dedalo/CONOCIMIENTO.md
- 2026-12-20 10:20 · Minos · pedido · Plan anillos: objetivo en Ring 1 + Kalandra's Touch (44 div) en Ring 2 = 3,000M (+33% sobre 2,248M), EHP 19,3k, res cuadradas. Mínimos del anillo 1 suben a frío ≥16, caos ≥23; 3 nodos Int→Str · encargos/Dédalo - PEDIDO 1 anillo 1 (20-12).txt
- 2026-12-20 10:25 · Minos · pedido · Guantes nuevos Barbed Bracers (v12): 2,217M (+3%), res 77/76/78/75; con Spinning el rayo cae a 67. Decisión: primero anillo objetivo + Kalandra (2,955M, +33%), mínimos anillo 1: frío ≥16, caos ≥21; luego guantes · pobs/now17_v12_guantes_barbed.xml
- 2026-12-20 10:35 · Minos · diseño · Anillos y guantes desde cero: hueco fuego 27, frío 31, rayo 11, caos 59, Str 12. Propuesta (2 anillos CS+Spell Damage+maná+2 res, guantes vida+maná+crit+caos+rayo) = 2,963M (+34%), EHP 19,6k, res al tope, sin Kalandra · encargos/Minos - DISEÑO anillos y guantes desde cero (20-12).md
- 2026-12-20 10:45 · Minos · pedido · A Dédalo: los dos anillos (sustituye al pedido del anillo 1 y al plan Kalandra). Entre los dos: frío 31, caos 41, Str 12 (o 3 nodos). Ambos con +200 Mana, 47% Spell Damage y Cast Speed (28/20). Juntos 2,856M (+29%), EHP 19,5k · encargos/Dédalo - PEDIDO anillos 1 y 2 (20-12).txt
- 2026-12-20 10:40 · Minos · pedido · Anillo 2 = Grim Hold (13 div). Con números del juego faltan frío 54 y caos 34 entre anillo 1 y guantes. Ficha completa del anillo 1 a Dédalo: 200 maná, 47% SD, 28% CS, frío ≥31, caos ≥21. Guantes con Spinning. Motor y juego no cuadran (pendiente PoB) · encargos/Dédalo - PEDIDO anillos 1 y 2 (20-12).txt
- 2026-12-20 10:45 · Minos · pedido · Ficha definitiva anillo 1: 200 maná, 47% SD, 28% CS, frío ≥9, caos ≥7; regla anillo+guantes frío ≥54, caos ≥34 · encargos/Dédalo - PEDIDO anillos 1 y 2 (20-12).txt
- 2026-12-20 10:50 · Minos · pedido · Guantes a Dédalo: vida, maná, 32% Crit Chance, frío y caos según anillo 1 (≥23/13 con el objetivo, ≥34/19 con el Rage Turn), Fenumus' Rune of Spinning · encargos/Dédalo - PEDIDO guantes (20-12).txt
- 20/12 10:48 · Dédalo · Anillo 1 Entropy Knot comprado (1 div) y desecrado: fuego 19 en vez de caos; pendiente Sibilant. Pedido a Minos: reequilibrar caos 7 y maná.
- 2026-12-20 10:55 · Minos · corrección · En anillo, Spell Damage máx. 30-34% y Cast Speed 19-20%: los 47/28 solo con Sibilant 40% en Breach Ring. Anillo 1 = Entropy Knot del usuario + Sibilant (motor ≈2,86M). Botas: Soul Core of Tacati (+13% caos). Guantes: frío ≥20, caos ≥21 · encargos/Dédalo - PEDIDO anillos 1 y 2 (20-12).txt
- 2026-12-20 11:00 · Minos · pedido · Guantes definitivos a Dédalo (hay que craftearlos): frío ≥20, caos ≥21, vida y maná altos, 32% Crit Chance, Fenumus' Rune of Spinning · encargos/Dédalo - PEDIDO guantes (20-12).txt
- 2026-12-20 11:20 · Minos · medida · PoB v13 (anillos Grim Hold + Entropy Knot, guantes Engraved Bracers, botas Pious Leggings con Tacati): 2,931M / 3,596M (+32% sobre v12), EHP 19,4k, res 77/76/78/75, EW 40, Despair 34. Faltaba Str (24/50): 6 nodos Int→Str → 2,873M, Str 56/50. Pedidos de anillos y guantes a Dédalo CERRADOS · pobs/now18_v13_anillos_guantes_botas.xml
- 2026-12-20 11:30 · Minos · ERROR PROPIO · No detecté hasta hoy que el árbol tiene «Energy Shield Convert To Mana 100%» (nodo 57513): todo el escudo de energía del equipo se vuelve maná (= defensa por Mind Over Matter). Nuestra conversión: 258; la build de sapos de referencia: 1.900 (maná total 2.318 frente a 4.937). Lo tuve delante (el pecho de Nomad subía el EHP un 16%) y no investigué por qué. Medido en v13: pecho de Nomad +434 maná, guantes +471, botas +303. PRIORIDAD NUEVA: bases de escudo de energía en pecho, guantes y botas manteniendo resistencias.
- 2026-12-20 11:45 · Minos · estudio · Escudo de energía → maná: pecho, guantes y botas en bases de ES con las mismas resistencias = 3,403M (+18%), maná 3.146 (+41%), EHP 20,8k (+7%, dudoso con MoM). El árbol aporta poco. Kraken Sanctuary (4 div) NO: −118 maná · estudios/escudo_energia_a_mana_20dic.md
- 2026-12-20 12:30 · Minos · comprobación · El motor SÍ calcula bien Mind Over Matter 100%: el colchón es vida + maná sin reservar (CalcDefence: sharedMoMHitPool = LifeHitPool + ManaUnreserved). v13: 3.488 + 2.234 = 5.722. Con pecho, guantes y botas de ES: 3.213 + 3.146 = 6.359 (+11%): el maná sube +912 pero se pierden 275 de vida al quitar las líneas de vida. Por eso el EHP solo sube un 7%. Lo que importa es vida + maná, no el maná solo.
- 2026-12-20 12:50 · Minos · medida · v14 (botas Corpse Slippers): 2,989M / 3,656M; colchón vida+maná 5.749 (antes 5.722); PERO rayo 67 (<75) y Dex 78/83. Amuletos sobre v14: Blight Scarab (7 div) 2,429M, EW 39, colchón 5.474 → NO. Tu amuleto modificado (fuego→30% CS, recoup→40% crit, +8% max Mana) 3,767M (+26%), colchón 5.901. Objetivo nuevo (189 Mana, 159 Life, 8% Mana, +4 hechizos, 33% CS, 40% crit; caster 40%) 3,958M (+32%), colchón 6.056; con rayo 24 en vez de crit 3,626M y rayo 78 · pobs/now19_v14_botas_corpse.xml
- 2026-12-20 12:55 · Minos · pedido · Amuleto versión crítico a Dédalo: 189 Mana, 159 Life, 8% max Mana, +3 hechizos, CS 24, Crit 40, Sibilant 40% (+4/33%), anoint Aspiring Genius. Con Greater Storm en guantes (arregla rayo a 78): 3,836M (+28%), colchón 6.056 (+307) · encargos/Dédalo - PEDIDO amuleto (20-12).txt
- 2026-12-20 13:10 · Minos · decisión · El usuario descarta modificar su amuleto actual («no es posible») y el amuleto objetivo de 6 líneas. Queda solo buscar en trade: +4 a hechizos (o +3 con +20% Maximum Quality y calidad Caster), Cast Speed ≥15, y vida/maná altos. Rage Collar y Blight Scarab medidos: NO.
- 20/12 13:14 · Dédalo · PoB nuevo del usuario en pobs/usuario_2026-12-20_1314.xml: amuleto Honour Medallion +4 (Breach en Fractured Item: CONFIRMADO), guantes Plague Grip con vida desecrada +102, anillos Entropy Knot y Grim Hold (maná 215).
- 2026-12-20 13:20 · Minos · medida · v15 (amuleto Crimson «Honour Medallion»: 8% max Mana, +4 hechizos, 25% CS; runa del pecho Greater Mind → Greater Storm): 3,060M / 3,755M (+2,4% sobre v14), rayo 78 (arreglado), colchón 5.509 (−240). FALTA el anoint Aspiring Genius: con él 3,255M (+9%). Dex 67/83: faltan 16 (4 nodos Int→Dex: Dex 89/83, Int 165/157) · pobs/now20_v15_amuleto_crimson.xml
- 2026-12-20 13:30 · Minos · medida · v16 (Aspiring Genius en el amuleto Crimson + ajuste de atributos): 3,255M / 3,994M (+9% sobre v15; +13% sobre v14), res 77/76/78/75, colchón 5.479, EW 40, Despair 34. Dex 78/83 (faltan 5; confirmar en el juego) · pobs/now21_v16_aspiring_genius.xml
- 2026-12-20 14:45 · Minos · estudio · Personaje nuevo (90 div), Duelist/Shadow. Ninguna de las 4 ascendancias sirve a la build actual de maldiciones. poe.ninja 20/12: Master at Arms 24% (Engage 80%, Eviscerate 78%, Sandblast 70%; únicos baratos: Greentusk 0,04, Agnar 1,6, Constricting Command 0,14; los top llevan Mageblood 417), Infiltrator 9% (Blazing Vortex 60%, Gas Arrow 59%, Elemental Weakness 54%, Frost Bomb 43%; Flame of Hope 0,18, Nascent Hope 0,13, Heart of the Well 0,67), Assassin 4%, Knight 3%. El motor (PoB 0.26) tiene las habilidades de la 1.0. Pendiente: elegir arquetipo y diseñar build propia.
- 2026-12-20 15:10 · Minos · estudio · Personaje nuevo Master at Arms: mecánica (Greatsword + 2 Greentusk en el set secundario; Engage aplica Parried; Eviscerate 50% del daño). Pesos: +1 Melee +10%, 10% AS +9%, 30% phys +8%, crit poco. · estudios/personaje_nuevo/master_at_arms_20dic.md
- 2026-12-20 17:15 · Minos · estudio · Mana stackers (MoM, 6.749 pj): Blood Mage 29%, Infernalist 28%. Blood Mages como la nuestra tienen 3.400-4.460 de maná (nosotros 2.358) con pecho/guantes/botas de ES con maná y Tasalian Focus. Bonded = solo Shaman (el motor ya no las cuenta) · estudios/mana_stackers_20dic.md
- 2026-12-20 17:20 · Minos · decisión · El proyecto nuevo de mana stacker rápido SUSTITUYE al Master at Arms (estudios/personaje_nuevo/master_at_arms_20dic.md queda archivado). Candidato propuesto: Blood Mage de Spark (Spellslinger + Cast on Critical). Pendiente: confirmar candidato y presupuesto.
