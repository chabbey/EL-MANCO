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

### 2026-12-18 — Amuleto +4 a hechizos (vídeo de Anime Princess, 18/12) aplicado al Blood Mage
- Contexto: el usuario pide estudiar el vídeo «This +4 Spell Amulet Is Easier to Craft Than You Think!» (anime princess, 18/12/2026) y su guía escrita en Mobalytics (1.0).
- Método de la guía: base ilvl 75+ con +3 a hechizos FRACTURADO → Essence of the Breach (+20% de calidad máxima, también fracturado en 1.0) → Chaos para Spirit (los dos fracturados no se pierden) → Skittering Catalysts 40% + Omens Dextral, Catalysing y Greater Exaltation + Perfect Exalted (velocidad de lanzamiento) → Preserved Collarbone en el último prefijo → Sibilant Catalysts ≥34% de calidad de caster: el +3 pasa a +4.
- Cálculo con el motor v2 (Solar ilvl 82, pesos CoE, Rango): Spirit por Chaos normal 1,38% (~72 Chaos cualquier tier; ~193 para ≥43). Con Greater Chaos solo salen tiers ≥46: Spirit ≥43 en ~103 Greater Chaos. Perfect Chaos: solo T1, ~157.
- Estado: pendiente. Para el Blood Mage cambia el plan del amuleto: +4 en vez de +3 (≈ +15% por nivel según la regla de la bitácora; Condicional, lo mide Minos). Faltan: maná (prefijo) y Dex ≥6, y comprobar que el Blood Mage quiere velocidad de lanzamiento.

### 2026-12-19 — Clase más jugada y piezas para craftear (venta)
- Fuente: poe.ninja, liga Conquerors of Wraeclast (19/12/2026, ~03:45): Master at Arms 23,1% (28.666 personajes), Acolyte of Chayula 13,4%, Infiltrator 10,0%, Deadeye 6,3%, Infernalist 6,0%. Mods leídos de los raros de 51 Master at Arms de nivel 97-99.
- Perfil Master at Arms: sin críticos (100%), físico 88%; Engage/Eviscerate/Sandblast; 56% dos espadas a dos manos.
- Piezas a craftear: 1) espada a dos manos (Greatsword): % físico, precisión, físico plano, +melee, vel. ataque; Bloodforged de Sand Disks (13/51). 2) guantes de armadura: +melee (38/51) + vida + físico plano + vel. ataque. 3) amuleto: +melee (40/51) + vida + Spirit. 4) anillos: vida, rareza, físico plano, resistencias. 5) botas: velocidad + vida + resistencias.
- Motor v2 (Rango): Greatsword, prefijo % físico T1-2 6,5% con Perfect Exalted + Omen; guantes +melee 0,9% por sufijo (pieza cara y buscada); amuleto +melee 0,8%.
- Estado: pendiente de precios (Pluto o el usuario).

### 2026-12-19 — Crafteos para hacer currency (búsqueda web)
- Fuentes: bugfree.gg (10/12), timesaver.gg (precios poe.ninja 16/12), poe2.junhots.com (craft finder), poebuilds.cc (vídeos 1.0), outputlag/fextralife. Reddit bloqueado para el navegador; solo citas indirectas.
- Ideas: (1) básico esencia + desecración en casco +2 esbirros / botas / pecho: ~4-5 div de coste, 20+ div si salen buenos tiers; (2) fracturar bases con un T1 y 4 afijos fracturables (en 1.0 el desecrado no cuenta); (3) Omen of Sanctification + Divine en cetro +4 esbirros (~20% a +5); (4) apuestas de Bloodvial: Sevira en cinturón por +1 charm, Komaki en armas; (5) vender Forgemarks perfect (~2,75 div) y usar los baratos (~1 ex).
- AVISO: bugfree y u4gm dicen que los Forgemarks tienen tope de nivel de objeto 64; poe2db no lo muestra. Si es cierto, el cálculo de Forgemark perfect en amuleto ilvl 82 no vale. Pendiente de verificar en el juego.

## 2026-12-19 (barrido programado, tarde)
- Contexto: barrido de la red (METODO.md).
- Resultado: 3 recetas nuevas (botas ES doble fractura, cetro +4 minions con Spirit, beneficio barato de botas/relleno), 5 observaciones, 11 fuentes en fuentes.csv. Parches: nada nuevo que afecte al crafteo; 1.0.0c renombra Forgemarks de mejora (Condicional).
- Estado: Belton y Keyson pendientes de transcripción. Guías de anillo/guantes Cast Speed Blood Mage descartadas (0.3).
- Lección: los subtítulos de YouTube se leen abriendo «Mostrar transcripción» en el navegador integrado; timedtext devuelve vacío.

### 2026-12-20 — Barrido de la red (tarea programada, mañana)
- Contexto: barrido de crafteos nuevos desde el 19/12.
- Resultado: 2 fichas nuevas (amuleto_4_hechizos_spirit_cast, anillo_minion_genesis_bloodvial), 4 observaciones, 9 URLs en fuentes.csv. 1.0.0c (17/12) confirma Sanguar Resin/Thread/Oil; hasta 1.0.0c Hotfix 5 nada de crafteo.
- Estado: acierto (datos de muestra mínima: Rango).
- Lección: YouTube sí se lee con el navegador integrado (panel de transcripción); el WebFetch lo bloquea.

### 2026-12-20 — Barrido de la red (noche, automático)
- Contexto: barrido programado de crafteos nuevos desde la última fila de fuentes.csv.
- Resultado: 1 ficha nueva (guantes_fisicos_eldra_undying_hide, Pendiente, sin cifras); cambio de 1.0.0c apuntado (Bloodmark Opening Blow 30%); 9 URLs nuevas en fuentes.csv; bastón +6 de Sleepy Cat queda pendiente (subtítulos no cargan).
- Estado: hecho; sin recetas que cambien.
- Lección: los subtítulos de YouTube no se pintan con el panel oculto; probar otra técnica (fotogramas) la próxima vez.

## 2026-12-21 · Barrido de la red (programado, mañana)
- Contexto: barrido automático de crafteos nuevos.
- Resultado: 2 fichas nuevas (amuleto_hechizos_eternal_gold_rithva, casco_es_minion_undying_hide_eldra), 4 observaciones de 1 intento, 13 fuentes en fuentes.csv. Sin parche nuevo.
- Estado: vídeos del 20/12 pendientes (YouTube no legible sin navegador).
- Lección: las guías de RankedBoost dan «líneas posibles» (1 de 34), no intentos: no van a observaciones.

## 2026-12-21 (noche) · Barrido de la red (tarea programada)
- Contexto: barrido automático dos veces al día.
- Resultado: 3 fichas nuevas (cinturon_minion_sevira_collarbone, guantes_proyectil_kolr_fracturing_chaos, daga_fisica_komaki_jawbone), 12 observaciones, 15 URLs en fuentes.csv. Sin parche nuevo (último 1.0.0c Hotfix 5).
- Estado: hecho. Pendientes de leer: StarGazr44 espada, Mattjestic, SaVeQ «How to farm minion belts», guía escrita de daga de Lolcohol.
- Lección: los subtítulos de YouTube sí se leen desde el navegador integrado cogiendo la URL timedtext que pide el reproductor (METODO.md).

## 2026-12-22 (mañana) · Barrido de la red (tarea programada)
- Contexto: barrido automático dos veces al día.
- Resultado: 5 fichas nuevas (amuleto_3_spirit_ciclo_esencia, amuleto_4_hechizos_fracturing_chaos_spirit, baston_6_hechizos_alloys_astrid, anillo_ataque_plano_res_collarbone, casco_es_masivo_esencia_rib), 7 observaciones, 16 URLs en fuentes.csv. Sin parche nuevo (último 1.0.0c Hotfix 5, 18/12).
- Estado: hecho. Pendiente: ElektroPOE día 1, Rogue Monk anillo 4 res (qMvqF29v_Do), Arkk anillo (210JJ3-qUIE), MinionCasualMaster amuleto +4 minions. Aplicar el ciclo de esencia al encargo del amuleto ArcNova.
- Lección: el navegador integrado recarga la página en cada navigate (las funciones guardadas en window se pierden); los scripts largos van en segundo plano y se recoge el resultado después.

## 2026-12-22 (noche) · Barrido de la red (tarea programada)
- Contexto: barrido automático dos veces al día.
- Resultado: 1 ficha nueva (pecho_es_masivo_arnaut), 2 observaciones, 14 URLs en fuentes.csv. Sin parche nuevo (último 1.0.0c Hotfix 5).
- Estado: hecho. Pendientes: Fubgun arco, Diztoh espada, ronarray espada; siguen los del barrido de la mañana.
- Lección: el botón «Mostrar transcripción» del navegador integrado da los subtítulos completos cuando la URL timedtext vuelve vacía.

## 2026-12-23 · Barrido de la red (mañana, programado)
- Contexto: barrido programado de crafteos nuevos.
- Resultado: 3 fichas nuevas (anillo_breach_ataque_catalizador_flux, arma_elemental_doble_desecrado_marca, gemas_2_sockets_vaal_beneficio), 1 ficha ampliada (amuleto_3_spirit_ciclo_esencia, SaVeQ), 2 observaciones, 17 fuentes. Sin parche nuevo (último 1.0.0c Hotfix 5).
- Estado: hecho. Lección: la marca sobre el mod desecrado permitiría volver a desecrar (Condicional, probar en el juego).

## 2026-12-23 20:45 · Barrido de la red (noche)
- Contexto: barrido programado.
- Resultado: 2 recetas nuevas (bastón barato Bigdaddy, cinturones de resistencias Unstoppable); sin parche nuevo (último 1.0.0c Hotfix 5).
- Estado: hecho. Pendiente leer el vídeo qTQiUhRQ5b0.
- Lección: los índices (poebuilds.cc) ya no traen vídeos nuevos desde el 22/12; casi todo lo nuevo ya estaba ingerido.

### 2026-12-24 — Barrido de la red (mañana): parche 1.0.1
- Contexto: barrido programado. Búsquedas de guías, vídeos y parches desde el 23/12.
- Resultado: salió el parche 1.0.1 (23/12). Cambia pesos de anillos/amuletos (Cast Speed +25%, daño elemental/caos en anillo +50%, Life Regeneration −20%), valores de Spell Damage de amuleto y daño de anillo (Divine para actualizar), 2 esencias Sanguar nuevas sin texto publicado, Eldra en escudo/foco/broquel, omens Blackblooded/Sovereign/Liege en dagas/espadas. 11 fichas actualizadas; ninguna receta nueva (la guía de amuleto de Anime Princess es duplicada). Encargo a Minos por Sanguimancy y Demon Magus.
- Estado: pendiente (recargar pesos del motor para anillo/amuleto cuando Craft of Exile/poe2db publiquen los de 1.0.1).
- Lección: los barridos deben mirar también patchbot.io (fue el primero con 1.0.1).

### 2026-12-27 — Barrido de la red (mañana)
- Contexto: barrido programado. Búsquedas de guías, vídeos y parches desde el 24/12.
- Resultado: 1.0.1 Hotfix 1-5 (23-24/12) sin cambios de crafteo salvo un arreglo de Runeforging; ninguna receta cambia. Confirmado el texto de Essence of the Sanguar (poe2db: sufijo de bastón/varita, Corrupted Blood con Empowered Spells 20-30%); Bloodbound Essence en Rango (cfnboost). No sirve a las builds. 1 receta nueva de beneficio: anillos de ataque/resistencias de Unstoppable (2 T1 planos de 70 bases). 10 fuentes descartadas o de parche.
- Estado: hecho. Pendiente: leer las notas oficiales de los hotfixes (posts 24401, 24659, 25208, 25389) cuando haya navegador.
- Lección: las tiendas (mmoexp, timesaver, cfnboost) salen arriba en buscador; mirar la fecha y la versión antes de leerlas.

## 2026-12-27 (noche) · Barrido de la red (programado)
- Contexto: barrido automático de crafteos nuevos desde el de la mañana.
- Resultado: 4 fichas nuevas (cinturón Mage's Legacy por Sevira, amuleto Darkness por Sevira, anillo mana stacking, anillo caster Rithva); 10 observaciones; 27 fuentes en fuentes.csv. Sin parche nuevo (1.0.1 Hotfix 5 sigue siendo el último).
- Estado: hecho. Pendientes 8 vídeos fuera de las builds.
- Lección: en pestañas de fondo los subtítulos no se pintan; usar la URL timedtext del reproductor.

## 2026-12-28 09:30 · Barrido de la red (programado, mañana)
- Contexto: barrido automático dos veces al día (METODO.md, «Barrido de la red»).
- Resultado: 4 recetas nuevas (varita Curse Magnitudes con alloys y Astrid's; amuleto con bucle esencia+hueso; anillo 4 resistencias con Omen of the Sovereign; botas ES Immune to Chill por Eldra), 9 observaciones, 23 fuentes registradas. Sin parche nuevo (1.0.1 Hotfix 5; 1.0.2 no existe en poe2db).
- Estado: hecho. Pendiente confirmar el nombre de la esencia del bucle de Byzontt y qué facción da «Lightning and Chaos Resistances».
- Lección: el lector web rechaza URLs que no vienen de un buscador; el navegador integrado sí las abre.

## 2026-12-28 20:30 · Barrido de la red (programado, noche)
- Contexto: barrido automático dos veces al día (METODO.md, «Barrido de la red»).
- Resultado: 4 recetas nuevas (bastón «mirror» +5 hechizos de Anime Princess; varita Infernalist de rxmoon; botas para vender de exilebrief; botas ES con Essence of Horror de Rogue Monk), 1 observación (Chaos a +4 all Spell Skills ~1/5000), 29 fuentes registradas. Sin parche nuevo (1.0.1 Hotfix 5; 1.0.2 404).
- Estado: hecho. 13 vídeos pendientes (la mayoría fuera de builds o sin descripción).
- Lección: el `fetch` a /results de YouTube desde la página falla tras ~4 búsquedas seguidas; las descripciones de /watch sí se leen en serie con 1,5 s de pausa.

## 2026-12-29 mañana · Barrido de la red (programado)
- Contexto: barrido automático. Fuentes: WebSearch, poebuilds.cc, maxdps, YouTube (navegador integrado, filtro esta semana, subtítulos por timedtext).
- Resultado: 2 fichas nuevas (JustZakTV amuleto +4 hechizos por calidad; ronarray amuleto +4 melee y anillo Vitalic), 7 observaciones, 12 fuentes. Sin parche nuevo (1.0.1 Hotfix 5).
- Estado: hecho. Lección: el umbral 34% de calidad para +3→+4 lo dan dos creadores; confirmarlo en un objeto antes de recomendarlo.

## 2026-12-29 (noche) · Barrido de la red programado
- Contexto: barrido de la tarde (tarea programada).
- Resultado: 3 fichas nuevas (botas_cooldown_infernalist_rxmoon, cetro_minion_resina_forja_mostlyhuman, arma_doble_fractura_marca_exileatlas), 6 observaciones, 14 fuentes. 1.0.1 Hotfix 6 (29/12) sin crafteo.
- Estado: hecho. Pendiente que Minos diga si Cooldown Recovery sirve al Infernalist.
- Lección: la búsqueda de YouTube ordenada por fecha (sp=CAISBAgCEAE%3D) saca vídeos de hace horas que los buscadores aún no tienen.

### 2026-12-30 09:31 · Barrido de la red (mañana, programado)
- Contexto: barrido programado. Navegador integrado disponible (YouTube y poe2db); WebFetch limitado por cuota.
- Resultado: 1.0.1 Hotfix 7 y 8 sin crafteo. 1 fuente con datos nuevos (廃人ゲーマー攻略部: Spirit T2+ 3/104, T1 1/104 en el ciclo de amuleto), 1 resumen (exilebrief), 6 descartes y 1 pendiente. No hay recetas nuevas: se actualiza `amuleto_3_spirit_ciclo_esencia` (omen de Crystallisation por la regla 10).
- Estado: contradicción Alloy-lado anotada como Condicional, con una prueba barata propuesta.
- Lección: separar «Spirit de cualquier tier» de «Spirit T2+» en las observaciones.

### 2026-12-30 20:31 · Barrido de la red (noche, programado)
- Contexto: barrido programado. Navegador integrado disponible (YouTube, poe2db, exiletr); WebSearch.
- Resultado: sin parche nuevo (1.0.1 Hotfix 8, 1.0.2 en 404). 2 fichas nuevas (`anillo_breach_caos_bloodmage_swordorin`, `guantes_venta_presupuesto_mr9lives`), 2 observaciones (Chaos a +2 proj con Kolr's Hunt 1/565; Perfect Exalt a T1 Cast Speed en Breach Ring ~1/7 aprox). 20 fuentes anotadas (4 ingeridas, 1 duplicada, 8 descartadas, 7 pendientes).
- Estado: el anillo de Swordorin es Condicional para el Blood Mage (omens y desecrado sin confirmar; Minos mide).
- Lección: `fetch` de /results y /watch desde youtube.com funciona y ahorra navegaciones; tras ~4 seguidos YouTube corta.

### 2026-12-31 09:31 · Barrido de la red (mañana, programado)
- Contexto: barrido programado. Navegador integrado (poe2db, YouTube, note.com, guides-factory) + WebSearch.
- Resultado: 1.0.1 Hotfix 9 sin crafteo. 2 fichas nuevas (`guantes_proyectil_desecrado_ciclo_exilebrief`, `amuleto_oro_mas3_sufijos_primero_unstoppable`), 2 observaciones aprox (de 0.5), 17 fuentes anotadas (2 ingeridas, 1 duplicada, 4 pendientes, 9 descartadas, 1 parche).
- Estado: hecho. Nada nuevo para las builds del usuario.
- Lección: hoy YouTube devuelve timedtext vacío y get_transcript 400 (FAILED_PRECONDITION); no insistir, anotar como pendiente.

## 2026-12-31 noche · Barrido programado
- Contexto: segundo barrido del día. poe2db en el navegador integrado (WebFetch bloqueado); YouTube por ytInitialData; subtítulos OK con el método del 21/12.
- Resultado: sin parche nuevo (Hotfix 9). 2 fichas: cinturones Sevira en lote (Mattjestic; Legacy 9/346 acumulado) y guantes +2 melee (SaVeQ). 13 URLs a fuentes.csv.
- Estado: hecho. Lección: los subtítulos vuelven a funcionar si se pulsa el botón de subtítulos después de saltar el anuncio.

## 2027-01-01 · Barrido de la red (mañana, programado)
- Contexto: barrido de dos veces al día.
- Resultado: sin parche nuevo (1.0.1 Hotfix 9); sin recetas nuevas. MmoGah repite el anillo Sovereign. 7 fuentes descartadas por versión antigua.
- Estado: 5 vídeos de YouTube y la guía de amuleto de ignatius quedan pendientes (no cargaron).
- Lección: el límite de YouTube del lector web se agota enseguida; sin navegador integrado, dejar los vídeos para la siguiente pasada.

## 2027-01-01 tarde · barrido de la red (programado)
- Contexto: barrido de las 19:31 UTC. Resultado: 1 receta nueva (Absent Amulet +4 hechizos/Spirit/Cast Speed, Anime Princess 01/01); sin parche nuevo (1.0.1 Hotfix 9). Estado: cerrado. Lección: YouTube y Mobalytics de ignatius siguen bloqueando sin navegador integrado.

## 2027-01-01 noche · Barrido de la red (tarea programada)
- Contexto: tercer barrido del día.
- Resultado: sin parche nuevo (1.0.1 Hotfix 9) ni recetas nuevas; 9 URLs nuevas descartadas y anotadas en fuentes.csv.
- Estado: cerrado. Pendientes de vídeos del 01/01 siguen igual.
- Lección: vhpg solo da cifras hipotéticas; no sirve para observaciones.

### 2027-01-01 — Barrido de la red (noche, 2.º, programado)
- Contexto: barrido programado de crafteos nuevos y parches.
- Resultado: sin parche nuevo (1.0.1 Hotfix 9). 1 receta nueva: anillos de ataque en lote de Zilax (vida por Catalysing 6/10 aprox). 14 fuentes apuntadas en fuentes.csv.
- Estado: acierto (solo beneficio; nada para las builds).
- Lección: el navegador integrado sí lee subtítulos de YouTube con el método de METODO.md; el web-fetch no (permiso no respondido).
