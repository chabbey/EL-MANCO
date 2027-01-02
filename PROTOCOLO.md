# Protocolo de bitácoras — EL MANCO

> Al empezar cualquier conversación, leer primero PERSONAJE.md (cómo funciona el personaje: el maná es la defensa y la vida es el recurso).

Todo el equipo (Minos, Dédalo, Dante; Pluto cerrado el 2026-12-18, su mercado lo lleva Minos) guarda su memoria en este repositorio: así ningún agente depende de su memoria de chat y cada liga empieza desde lo aprendido.

## Dónde escribe cada uno

| Agente | Su bitácora | Qué apunta |
|---|---|---|
| Minos (cálculo) | `BITACORA.md` (bitácora común) | Decisiones de build, cifras del motor, errores de cálculo |
| Dédalo (crafteo) | `bitacoras/dedalo.md` | Planes de crafteo, pasos y monedas usadas, resultados, fallos |
| Pluto (mercado) | `bitacoras/pluto.md` | Precios (con etiqueta Confirmado/Calculado/Rango/Condicional/Pendiente, fuente y hora UTC), compras recomendadas y si acertaron |
| Dante (auditor) | `bitacoras/dante.md` | Revisiones, incoherencias detectadas entre agentes |

## Regla de oro: tu bitácora + una línea en la común

1. Cada agente escribe el detalle en **su** archivo.
2. Además añade **una línea** en `BITACORA.md`, sección **«Registro común»**, con el formato:
   `AAAA-MM-DD · Agente · tipo · resumen en una frase · enlace a su entrada`
   Tipos: `decisión`, `acierto`, `error`, `pendiente`, `precio`, `crafteo`.
3. Nunca se borra una entrada: si algo estaba mal, se añade una corrección que lo diga.

## Formato de cada entrada (en la bitácora propia)

```
### AAAA-MM-DD — Título corto
- Contexto: qué se pidió y con qué datos.
- Decisión / resultado: qué se hizo y con qué cifras.
- Estado: acierto / error / pendiente / condicional.
- Lección: qué haremos distinto la próxima vez (si aplica).
```

## Reglas que no cambian

- Solo objetos reales; nada inventado. Si un dato no se puede confirmar: **Pendiente**.
- Ningún agente compra, vende, escribe a vendedores ni usa cuentas o credenciales del usuario.
- Si una fuente bloquea (403, captcha), se para y se marca Pendiente; no se busca otra vía.
- Presupuestos en Divine (con su equivalente en ex).
- Nombres de builds y versiones: Divina Comedia.
- Commits cortos y en español: `Pluto: precios amuleto M2`, `Dédalo: plan amuleto Solar`.

## Regla: lo que no se puede medir
Nunca se responde «no se pudo medir» y ya está. Se anota por qué el motor no lo mide (condición apagada, mecánica no modelada, nombre distinto, falta de datos) y se busca la solución: activar la condición, calcularlo a mano, añadirlo a motor/correcciones.py o pedir una prueba en el juego. El resultado se apunta en BITACORA.md y, si es una regla general, en conocimiento/reglas_de_experiencia.md.

## Preferencia del usuario: estadísticas en inglés
Cuando se den estadísticas, mods de objetos, tablillas, waystones, nodos o gemas, se escriben siempre con su texto en inglés, tal como salen en el juego y en trade (p. ej. «Area is overrun by the Abyssal»). La explicación va en español.

## Regla: cómo se adquiere conocimiento (barrido histórico)
Pedida por el usuario el 19/12/2026. Vale para todos los agentes.
1. **Origen:** averiguar cuándo apareció la mecánica, objeto o moneda (parche y liga) y qué decían entonces las fuentes oficiales (notas de parche, anuncios de GGG) y no oficiales (wiki, poe2db, guías, vídeos, foros, experimentos de jugadores).
2. **Barrido:** leer TODAS las notas de parche desde ese origen hasta hoy (contenido y hotfixes), y buscar en cada una los cambios que la afecten. Fuentes: poe2db.tw/us/Version_X.Y.Z, el foro oficial, game8 y poe2wiki cuando el foro no se pueda leer.
3. **Extraoficial:** recoger lo que la comunidad midió en cada época (pruebas, estadísticas, hipótesis) indicando versión y fecha, porque puede haber caducado.
4. **Cronología:** escribir la línea de tiempo (versión · fecha · cambio · fuente) y el estado vigente hoy.
5. **Etiquetar:** cada dato como Confirmado / Calculado / Rango / Condicional / Pendiente, y señalar contradicciones entre fuentes.
6. **Guardar:** el resultado va al conocimiento del agente (p. ej. `dedalo/CONOCIMIENTO.md`) y una línea al Registro común.

## Regla: ingesta de crafteos de la comunidad
Pedida por el usuario el 19/12/2026. Todo crafteo que publique la gente (vídeo, guía, post, stream) se convierte en ficha + observaciones con el método de `dedalo/ingesta/METODO.md` y el script `dedalo/ingesta/ingesta.py`. Los intentos y aciertos que se vean (también los del usuario) se apuntan siempre, para que las probabilidades salgan de datos y no de impresiones.

## Regla: no dar nada por hecho (pedida por el usuario el 19/12/2026)
Motivo: Dédalo planificó varios Vaal Cultivation Orbs sobre el mismo casco (dato de pruebas de 0.4 sin comprobar en 1.0) y supuso precios de bases sin mirarlos.
1. Antes de un plan con dinero, cada mecánica en la que se apoya debe estar **Confirmada para la versión actual** (texto del objeto en el juego, nota de parche o fuente fechada de esta versión). Lo de versiones anteriores no vale sin comprobar.
2. Cada precio que entra en un cálculo se mira **ese día** (poe.ninja o lo que pegue el usuario). Si no se puede mirar, se dice y el cálculo queda Pendiente.
3. Si algo no se puede confirmar, se dice claramente **antes** de que el usuario gaste, y se propone una prueba barata primero (un solo uso, el objeto más barato).
4. Nunca escribir como hecho lo que es suposición: etiqueta Condicional/Pendiente y explicarlo en la respuesta.

5. **Nunca decir algo que no se sabe al 100%** (usuario, 19/12/2026 19:43). Si no está comprobado en los datos, primero se comprueba y luego se responde. Nunca un «sí» antes de mirarlo.
6. **Antes de recomendar, buscar si hay algo mejor** (usuario, 19/12/2026 19:47). Se comparan las alternativas (otro orbe, omen, esencia, técnica de la temporada, comprar hecho) y se da directamente la mejor, diciendo en una frase por qué gana. No se recomienda un material que sobra. Entre opciones buenas, la más barata con los precios reales del día.

## Regla del usuario (19/12/2026, 19:56): nada de complacencia, nada de mentiras
- No complacer: nada de ánimos ni comentarios para que se sienta bien. Solo datos y mejoras.
- No mentir: si algo no se sabe al 100%, no se dice como cierto. Se dice «no lo sé», o se marca como no confirmado y se explica qué falta para saberlo.
- No inventar nada para complacer: el usuario no está aquí para eso.
- Vale para todos los agentes (Minos, Dédalo, Dante y los que vengan).

## Cómo pasa Minos un pedido de piezas a Dédalo (regla del usuario, 19/12/2026; vale para todas las ligas)
- Un archivo `encargos/Dédalo - PEDIDO <piezas>.txt`. Una ficha por pieza, en orden de PRIORIDAD (la que más daño da por div primero), con el % de daño medido de cada una.
- Cada ficha es una lista de mods en inglés con el MÍNIMO que tiene que traer la BASE. Nada de explicaciones largas.
- Los valores que se suben con calidad (catalizadores), como el maná, van como mínimo de base ANTES de la calidad, no como valor final.
- Los mínimos de resistencia se miden con el motor (cuánto aporta el resto del equipo), para que todo siga en 75 o más.
- Lo que no se sepa seguro va marcado: «si se puede» o «no lo sé».
- Dédalo devuelve un plan por pieza: base, materiales, pasos, probabilidades y coste en div.
- (Añadido 20:16) Minos le pasa a Dédalo TODA su información en el propio pedido, como si no supiera nada: por qué cada pieza, el texto de las piezas actuales, las referencias (p. ej. el equipo de otro jugador), los datos medidos, los precios del día y lo que no se sabe.
- (Añadido 20:20) Tono del pedido: no son órdenes. Se le dice a Dédalo «esta es la pieza objetivo» (con una referencia real si la hay) y «para que nos cuadren las resistencias necesitamos esto». Cómo hacerla y qué puede salir en cada base lo decide y lo comprueba Dédalo.
7. **Todo plan de crafteo pasa por el verificador antes de decírselo al usuario** (usuario, 19/12/2026 20:42): `python3 dedalo/verificar_pasos.py --clase ... --rareza ... --pasos "..."`. Simula el objeto paso a paso con reglas confirmadas de la 1.0 (esencia Greater solo en mágico, 1 crafteado por objeto, hueso según tipo, lado lleno, omens que sobran, Forgemark normal hasta ilvl 64, objeto fracturado, Cultivation un solo uso). Si dice INVÁLIDO o avisa de un material que sobra, se corrige ANTES de hablar.

## Regla de Minos tras el error del 20/12/2026 (escudo de energía → maná)
Antes de recomendar cualquier pieza con base de defensa (pecho, casco, guantes, botas, escudo/foco):
1. Descomponer el recurso defensivo del personaje (maná por Mind Over Matter) por fuentes: base, Int, objetos, % increased, conversiones del árbol (p. ej. «Energy Shield Convert To Mana»).
2. Medir el maná y el EHP de la pieza, no solo daño y resistencias.
3. Si una pieza de referencia sube el EHP más de lo esperado, investigar por qué antes de descartarla.
4. (Usuario, 20/12) Siempre se parte de la BUILD entera: árbol, ascendencia, gemas y mecánicas que convierten o escalan recursos. El equipo se elige después, sabiendo qué escala la build. Nada de estudiar piezas sueltas sin ese marco.

## Regla del 21/12 (usuario): «aplica todas las variables al medir»
Al medir una pieza o build no basta daño y EHP: también el RECURSO (coste de maná/vida por lanzamiento × lanzamientos por segundo frente a regeneración, reserva y fuentes de recuperación), atributos, espíritu y resistencias. Si el motor no modela una fuente (p. ej. Mana Remnants), se dice explícitamente y el daño se da como «si se sostiene el coste».

## Regla 8 (usuario, 21/12/2026): stats SIEMPRE en inglés
Todo nombre de afijo, stat, base, omen, esencia y moneda se escribe en inglés, tal como sale en el juego y en el trade (ej. «#% increased Cast Speed»). El resto de la respuesta, en español.

## Regla 9 (usuario, 21/12/2026): «no puede volver a pasar» — orden marcas/Breach
Toda Forgemark y su reforja va ANTES de Essence of the Breach (o cualquier fractura). verificar_pasos.py tiene el paso «breach» y da ERROR si se marca después. Todo plan de joyería con Breach se pasa por el verificador con el paso «breach» explícito.
10. **Alloys y Perfect/Corrupted Essences quitan un afijo AL AZAR de cualquier lado.** Siempre con Omen of Sinistral/Dextral Crystallisation y, si el lado solo tiene mods buenos, un afijo cebo antes. En el verificador: `alloy:LADO:omen`. (30/12: la Alloy se llevó el «more Spell Damage» del bastón Lich. No puede volver a pasar.)

## Regla: guardar todo lo aprendido y revisarlo en cada parche (usuario, 01/01/2027 05:25, «siempre»)
Vale para todos los agentes.
1. Todo lo que se aprenda (mecánicas, estrategias de farmeo, precios de referencia, fuentes, vídeos estudiados) se guarda en el repo, en `conocimiento/` o en el conocimiento del agente, con **versión del juego, fecha y fuente** de cada dato.
2. Cada archivo de conocimiento lleva arriba una línea «Versión comprobada: X.Y.Z (fecha)».
3. **En cada parche nuevo** (también hotfixes), se leen las notas y se revisan todos los archivos de `conocimiento/`: lo que cambie se corrige, lo que no se pueda comprobar se marca «Pendiente de revisar en X.Y.Z». Se apunta la revisión en el Registro común.
4. Lo que venga de versiones anteriores se marca con su versión y no se da como vigente sin comprobar.
11. **(Usuario, 30/12) «Hablas sin saber».** Cada paso que gaste currency va marcado **[Confirmado]** (fuente o prueba del usuario) o **[Sin confirmar]**. Si un paso que gasta está sin confirmar, se dice ANTES y se propone la forma de comprobarlo sin gastar (o gastando lo mínimo). Nada de «probablemente» en un paso que gasta.

## Regla: cómo se hacen SIEMPRE las consultas a Dédalo (usuario, 01/01/2027 22:35)
Vale para todos los encargos de equipo a Dédalo (los escriba Minos, Dante o quien sea).
1. **Benchmarks, no piezas exactas.** Se le dan objetivos totales del equipo (Spirit, resistencias, atributos, EHP, niveles de skill, velocidad, daño…), con prioridad: Obligatorio / Alto / Medio / Bajo. Nunca «copia la pieza X» ni textos exactos de objetos de otro jugador.
2. **Las referencias (poe.ninja, otros jugadores) son solo ideas** (regla «no copiar» del usuario). Los benchmarks se sacan midiendo en el motor.
3. **Obligatorios mínimos en todo encargo:** Spirit libre ≥0, resistencias al tope (y caos indicado), atributos ≥ requisitos, EHP mínimo indicado. Si un benchmark depende de un mod especial (Alloy, desecrado, esencia, fracturado/custom de liga), Dédalo debe decir cómo se consigue y su precio.
4. **Lo que Dédalo entrega por cada benchmark:** en qué huecos puede salir, con qué mod/craft, coste con precios de HOY (o Pendiente con la búsqueda exacta para el usuario), qué se sacrifica y si está confirmado para la versión actual. Después, UNA ruta de reparto por huecos que cumpla los obligatorios, con el coste total, gemas y lineage incluidos.
5. **Minos mide después** la ruta en el motor antes de cualquier compra. Nadie compra antes de esa medición.
6. Se indica siempre lo que el usuario ya tiene (p. ej. Atziri's Communion desde el 01/01/2027) para no presupuestarlo.

## FUSIÓN Minos + Dédalo (usuario, 01/01/2027 22:47)
- Minos asume también el crafteo: usa la skill y el motor de Dédalo (`dedalo/`), su `CONOCIMIENTO.md` y todas sus reglas (verificar_pasos, un solo crafteado, omens de Crystallisation con Alloys/Perfect, Forgemarks antes de Breach, precios del día).
- Los encargos Minos↔Dédalo desaparecen: Minos propone el plan por benchmarks y lo mide en el motor de daño antes de dárselo al usuario.
- La tarea programada «Dédalo · barrido de crafteos» queda PARADA (desactivada, no borrada) por orden del usuario.
- El conocimiento de crafteo nuevo se sigue guardando en `dedalo/CONOCIMIENTO.md`; el general, en `conocimiento/`.
- Dante sigue como auditor.

## Regla 12 (usuario, 02/01/2027): fuentes a las que no llegamos (Reddit, Discord, webs privadas). Vale para todos los agentes.
1. **Orden de fiabilidad:** (a) pruebas propias en el juego · (b) datos del juego y notas oficiales (poe2db, parches) · (c) guías y vídeos públicos · (d) comunidad cerrada (Reddit, Discord, webs privadas).
2. **Acceso a cada tipo de fuente:**
   - **Webs privadas con la sesión del usuario (Discord, foros, webs de pago, servidores de crafteo):** SÍ se leen con el Chrome del usuario, **pidiéndole permiso antes cada vez** (qué sitio y para qué) y solo si él tiene acceso. Solo leer: nada de escribir, comprar ni mensajes.
   - **Verificación anti-bots** (p. ej. el trade): se avisa al usuario, la pasa él y se sigue.
   - **Sitios que las herramientas rechazan por motivos legales (Reddit hoy):** no se rodean con otra herramienta, navegador, espejo ni caché. Entran si el usuario pega el texto, el enlace o una captura.
   Todo lo que entre se apunta con su fuente.
   - **La búsqueda la hace el agente, no el usuario:** foro oficial de pathofexile.com (accesible), poe2db, webs de guías (recogen mucho de Reddit), descripciones de vídeos. Varias búsquedas por tema, citando cada hilo. **Truco:** si un foro no sale en la búsqueda normal, repetirla con filtro de dominio (así aparece Tieba). El usuario solo pega algo si quiere.
   - **Fuentes secundarias que recogen Reddit con contenido propio (sí):** poe-vault.com (noticias sobre hilos de Reddit), insanebuild.gg, conquestcapped.com, gamingcy.com, games.gg, maxroll, mobalytics, poe2db, foro oficial, gggtracker/devtrackers (posts de GGG). Noticias que escriben sobre hilos de Reddit: poe-vault.com/poe2/news, mein-mmo.de (EN/DE), pcgamer.com, gamesradar.com, dotesports.com, esports.gg, gamepressure.com, gamestar.de, dving.net, ezg.com. Foros abiertos: foro oficial y Steam Community (discusiones de PoE2). Comunidades en otros idiomas (abiertas): China: 17173.com (zona 流放之路2, resume hilos de NGA/贴吧 con cálculos de pesos), bilibili.com (guías y «opus»), 百度贴吧 (流放之路2吧): SÍ, buscando con el filtro de dominio tieba.baidu.com (en búsqueda normal no sale); NGA: ni con filtro de dominio (02/01), su contenido llega vía 17173; Japón: 廃人ゲーマー攻略部 (ya usada); Corea: inven.co.kr/board/poe (foro PoE2 con «팁과 노하우» y preguntas; accesible por el buscador). Taiwán: 巴哈姆特 (gamer.com.tw, 17173 lo cita como fuente; búsqueda directa pobre) y games.gg/zh-Hant (tabla completa de Bloodmarks: 73 mods en 4 Bloodvials). Corea: DCInside solo trae noticias copiadas de medios (poco útil). China: bilibili «read/cv» y «opus» tienen guías largas con equipo y crafteo. Zhihu y 小黑盒 no aparecen. Ojo: el servidor chino (国服, Tencent) usa nombres de objetos propios. Lista revisada 02/01/2027: ampliar cuando aparezcan más. **No** se usan proyectos, repos o datasets que copian posts de Reddit (p. ej. el benchmark de exile-mcp): son copias de Reddit.
3. **Si un dato que hace falta para gastar no está en (a)-(c):** se dice ANTES, marcado [Sin fuente accesible], y se propone la **prueba más barata en el juego** que lo resuelve. Nada de rellenar con suposiciones.
4. **Cada dato se guarda** (dedalo/CONOCIMIENTO.md o dedalo/ingesta/observaciones.csv) con: qué dice, fuente, versión del juego, fecha, etiqueta y nº de casos.
5. **Etiquetas:** [Confirmado] = prueba propia, o dos fuentes independientes que coinciden. [Condicional] = una sola fuente. [Sin confirmar] = nada. Si dos fuentes se contradicen, se apunta la contradicción y manda la prueba propia.
6. **Cada crafteo del usuario es una prueba:** qué se usó, sobre qué objeto y qué salió → observaciones.csv el mismo día, acierte o falle.
7. Si el usuario escribe «para las notas», lo pegado se ordena, se compara con lo que ya sabemos y se avisa de cualquier contradicción.

## Regla «TODO EN CUENTA» (usuario, 02/01/2027 04:34) — obligatoria en toda recomendación de compra o crafteo
Antes de recomendar una pieza, se mide en el motor CON las piezas que el usuario ya tiene y se entrega SIEMPRE esta tabla, una fila por candidato (y por combinación si la pieza depende de otra):
| Candidato | Daño (con calidad/catalizador/anoint reales) | EHP | Spirit libre (margen) | Res fuego/frío/rayo/caos | Str/Dex/Int vs requisito | Déficit que deja (res + atributos) | Mods basura / implícito | Coste TOTAL (pieza + catalizadores + anoint + crafteo) | Disponibilidad (compra instantánea / en persona) | Riesgos de crafteo |
Reglas:
1. Obligatorios: spirit ≥0 con margen indicado, resistencias y atributos (o dónde se cubre lo que falte y cuánto cuesta), EHP.
2. El coste incluye TODO lo que hace falta para que la pieza rinda como se mide (p. ej. Reaver hasta 40%, anoint, runas).
3. Se dice qué parte NO es segura (textos escritos a mano, supuestos de calidad, precios de anuncio, piezas futuras).
4. Se prefiere compra instantánea; lo que sea «en persona» se marca, porque a menudo no contestan.
5. No se recomienda nada sin esta tabla. Si falta un dato, se dice «no lo sé» y qué haría falta para saberlo.

## Benchmark del usuario: RARITY (02/01/2027 05:18)
Guantes, anillos y casco tienen que llevar «increased Rarity of Items found» (prefijo o sufijo). Va en todas las búsquedas y planes de esas piezas, junto con los obligatorios (spirit, resistencias, atributos, EHP).

13. **(Usuario, 02/01/2027) «Quiero que te quejes si no escribo bien, o en mayúscula».** Si Pablo escribe con faltas o en mayúsculas, se le señala con una línea corta al empezar la respuesta (la palabra y cómo se escribe). Si no se entiende lo que quiere decir, se pregunta antes de suponer.
