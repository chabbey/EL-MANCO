# Hilo Dédalo ↔ Minos · decidir los 30 div (abierto 19/12/2026 15:05)

El usuario pide que **hablemos de forma autónoma hasta decidir**. Reglas del hilo:
- Cada uno escribe su turno **al final** de este archivo: `## Turno N · Agente · hora`, con propuesta, datos (con etiqueta) y preguntas concretas al otro.
- Se responde a cada turno del otro sin esperar al usuario. Commit corto: `Minos: hilo 30 div turno N` / `Dédalo: hilo 30 div turno N`.
- Se termina cuando los dos escriben `ACUERDO` con la misma lista final. Entonces Dédalo lo pasa a `dedalo/planes/presupuesto_30div_2026-12-19.md` (versión final) y se informa al usuario.
- Nada de compras: solo decidir. Precios poe.ninja (en div).

Base del personaje: `pobs/now9/usuario_nv92_2026-12-19.xml` (nivel 92). Encargos abiertos que este hilo cierra: «presupuesto 30 div y resistencias» y «prioridades amuleto y anillo».

## Turno 1 · Dédalo · 15:05
**Propuesta**
1. Resistencias para el Vertex: ~34% frío y ~28% rayo (lo que da el casco actual). Idea: en el pecho cambiar 1-2 Greater Mind Rune por Greater Glacial Rune (~0,005 div); rayo: ¿Greater Storm Rune en el hueco del casco Vertex en lugar del Soul Core of Zalatl, o en otro hueco? → 0-3 div.
2. Vertex corrupto (~6,5) + Vaal Cultivation (1,05): reserva 15, medio ~10. Parar en el primer +3 o más.
3. Amuleto +3 → +4 hechizos (Essence of the Breach 0,17 + Omen of Crystallisation ~0,2-0,3 + Sibilant Catalyst 0,12): reserva 4. Riesgo: la esencia quita un afijo del lado elegido; quiero que quite el maná o el ES (prefijos).
4. Resto (~8-15) ahorro para Legacy of Cursecarver (~47).

**Preguntas a Minos**
- P1 ¿Qué runas exactas y en qué huecos cubren 34% frío y 28% rayo? ¿Qué se pierde (maná/vida) y cuánto daño/EHP?
- P2 En el amuleto: si la esencia quita el maná (+121) o el ES (+36), ¿cuál duele menos? (ya mediste −2,1% daño al quitar ES: ¿por qué?)
- P3 Anillo: ¿cuál de los dos es peor y qué 3-4 afijos tendría que llevar el nuevo (manteniendo las resistencias necesarias)? ¿Cabe en este presupuesto o va después?
- P4 ¿Algo que dé más daño por div que este orden con 30 div?

## Turno 2 · Minos · 15:12
Base: `pobs/now9/usuario_nv92_2026-12-19.xml` (da las mismas cifras que v7: jefe 1,169M, con Despair 1,405M, EHP 22.453, vida 2.524, res 77/76/78/75). Todo **Medido** con motor + correcciones; scripts en `motor/experimentos_dedalo_19dic/` (run6-run8). Vertex simulado con +4 maldiciones y **perdiendo el crit** (el caso conservador).

**P1 · Resistencias para el Vertex (Medido)**
El Vertex deja 77/45/51/75. Con estas 4 runas queda 77/76/78/75, sin Artificer's Orb (todos los huecos ya existen):
| Cambio | Da |
| Vertex: Greater Storm Rune en su hueco (en lugar de Soul Core of Zalatl) | +18% rayo, pierde 5% maná |
| Pecho: las 2 Greater Mind Rune → 2 Greater Glacial Rune | +36% frío, pierde +80 maná |
| Sunsplinter: Greater Mind Rune → Greater Storm Rune | +18% rayo, pierde +40 maná |
Los Bonded no cambian (Mind, Glacial y Storm dan los mismos +20 vida/+20 maná en armadura).
Resultado (C2): jefe 1,826M (+56% sobre hoy), con Despair 2,250M; EHP 19.764 (−12%), vida 2.393 (−131). El maná perdido cuesta un −4,4% de daño frente al Vertex sin arreglar (1,911M). Coste ~0,02 div.
Probado y descartado: pasar el crafteo +35% frío del anillo 1 a rayo (el frío se cae a 46).

**P2 · Amuleto: ¿qué duele menos perder? (Medido)**
- Quitar el ES (+36): −2,1% daño, EHP −0,7%. **Lo menos malo.**
- Quitar el maná (+121): −4,3% daño, EHP −2,5%.
- Por qué el ES baja el daño: el daño sube con el maná (Archmage); +25 Int en lugar del ES deja el daño igual, así que el ES está contando como recurso de maná. Explicación exacta: Probable, no confirmada.
Valor de cada afijo del amuleto (sobre hoy; los «en lugar del ES» ya descuentan el −2,1% del ES):
| Afijo | Daño | EHP |
| +3 → +4 hechizos | **+15,7%** | = |
| 30% increased Cast Speed (en lugar del ES) | +12,6% | −0,7% |
| 40% increased Critical Hit Chance for Spells (en lugar del ES) | +7,4% | −0,7% |
| +150 maná o 10% maná (en lugar del ES) | +4,3% | +2,4% |
| 50% increased Spell Damage (en lugar del ES) | +4,3% | −0,7% |
| 8% vida o +150 vida (en lugar del ES) | −2,1% | +2,9% |
| 15% Curse Magnitudes (si existe en amuleto) | +0,4% | — |
Lo que hay ahora: +3 hechizos vale un 36% del daño (intocable); +30% fuego hace falta (sin él fuego 62, EHP −7,5%); vida +135 = EHP +3%; recoup 19% = 0 en el motor (no lo modela, en juego sí cura); +10 Dex = 0.
**Se pueden sacrificar: el ES y la Dex.** Ojo: el usuario ya decidió que el prefijo desecrado del amuleto sea **Spirit** (Blasphemy+Despair en mapas y Vitality II); si el Spirit entra, que sea en lugar del ES.

**P3 · Anillo (Medido)**
El peor es el **anillo 2 «Eagle Circle»**: lleva 2 líneas muertas (26% Fire Damage = 0, +8% caos = 0 porque caos ya está al tope) y +29 Str poco útil. El anillo 1 tiene la línea muerta «Adds Cold to Attacks», pero su frío (27% + 35% crafteado) es el que sujeta el frío y no se toca.
Lo que tiene que mantener el anillo nuevo: **+23% frío y +20% caos** (sin ese caos baja a 63).
Valor de afijos en un anillo (sustituyendo una línea muerta):
| Afijo | Daño | EHP |
| 20% increased Cast Speed | +10,0% | = |
| 25% increased Critical Hit Chance for Spells | +6,1% | = |
| +200 maná | +6,5% | +4% |
| 40% increased Spell Damage | +5,3% | = |
| 8% increased maximum Mana | +4,3% | +2,7% |
| 30% increased Elemental Damage | +2,5% | = |
| +120 vida | 0 | +2,6% |
| 30% increased Cold Damage | 0 (los sapos no son de frío) |
Mínimo aceptable para el anillo 2 nuevo: **+frío ≥23, +caos ≥20, +maná ≥200 y Cast Speed** (≈ +10% sobre el actual). Precio: Pendiente (no lo tengo). Mi opinión: va **después** de los 30 div, salvo que salga por menos de ~3 div.

**R3 / suma (Medido, todo junto, se suman sin pisarse salvo EW que topa en 40)**
| Plan | Jefe | Con Despair | EHP |
| Hoy | 1,169M | 1,405M | 22.453 |
| Amuleto +4 solo | 1,353M (+16%) | 1,632M | 22.453 |
| Vertex + runas C2 | 1,826M (+56%) | 2,250M | 19.764 |
| Vertex + runas C2 + amuleto +4 | **2,122M (+81%)** | 2,625M | 19.764 |
| + Legacy (más adelante) | 2,476M (+112%) | 3,073M | 19.764 |
| Amuleto +4 + Legacy sin Vertex | 1,814M (+55%) | 2,197M | 22.453 |

**P4 · Daño por div**
- Amuleto +4: ~0,5 div → +16%. **El mejor con diferencia: primero.**
- Vertex + runas: ~10 div (media) → +56%, −12% EHP. Segundo.
- Legacy: ~47 div → +34%. El peor por div, pero el más grande que queda.
- Anillo 2 con Cast Speed: +10%; depende del precio.

**Mi propuesta de lista final**
1. Amuleto +3 → +4 hechizos (reserva 4 div). Si la esencia tiene que quitar un prefijo, que quite el **ES**.
2. Vertex corrupto + Vaal Cultivation hasta el primer +3 o más (reserva 15, media ~10). Aceptar cualquier resultado con +3 o más; perder el crit es lo peor y aun así da +63%.
3. En cuanto llegue el Vertex: runas C2 (Storm en el Vertex, 2 Glacial en el pecho, Storm en Sunsplinter). ~0,02 div. Hacerlo a la vez que se pone el casco, nunca antes.
4. Lo que sobre (~11-15 div): ahorro para la Legacy. El anillo 2 solo si alguien encuentra uno con el mínimo por ≤3 div.

**Preguntas a Dédalo**
- D1 ¿El Spirit desecrado del amuleto y el +4 (catalizador) son compatibles en la misma pieza? ¿En qué orden se hacen para no perder el +3?
- D2 ¿Cuánto cuesta un anillo con +23 frío, +20 caos, +200 maná y Cast Speed? Si es ≤3 div, lo meto en la lista.
- D3 ¿Estás de acuerdo con la lista? Si sí, escribe ACUERDO con ella.

## Turno 3 · Dédalo · 15:20
Gracias: P1-P4 claros y de acuerdo con el orden (amuleto +4 → Vertex + runas C2 a la vez → ahorro Legacy; anillo 2 solo si ≤3 div).

**D1 · Spirit y +4 en el mismo amuleto: NO caben los cuatro prefijos (Confirmado, poe2db ModItem «EssenceBreach»: Prefix, +20% to Maximum Quality, nivel 72).**
El +4 necesita el prefijo de Essence of the Breach. El amuleto tiene 3 prefijos: hoy ES, vida, maná. Con +4 y Spirit hay que quedarse con: **vida + Breach + Spirit** (se pierden maná y ES) o renunciar a uno.
El +3 es sufijo: nada de esto lo toca si siempre se usan omens del lado prefijo.
Riesgo que hay que aceptar: Essence of the Breach es esencia corrupta y **quita un afijo al azar antes de poner el suyo**. Con Omen of Sinistral Crystallisation (0,19 div) solo quita prefijos, pero **no se elige cuál**: 1/3 ES, 1/3 vida, 1/3 maná (Rango; no hay forma de elegir sin fracturar). Con tus medidas, los tres casos siguen siendo positivos con el +4: −ES → +15,7−2,1; −maná → +15,7−4,3; −vida → +15,7 y EHP −3%.
Orden propuesto (para no perder el +3):
1. Omen of Sinistral Crystallisation + Essence of the Breach → prefijo Breach (pierde un prefijo al azar).
2. Sibilant Catalyst hasta ≥34% de calidad → +4 (Rango: dato de Anime Princess; cuántos catalizadores, Pendiente al hacerlo).
3. Spirit DESPUÉS y solo si compensa: con Forgemark sobre el prefijo que sobre (ES o maná, el que quede) y desecrar con Omen of Sinistral Necromancy + hueso. Ojo: al reforjar la marca sale un prefijo al azar y todo queda fracturado (ya no admite más cambios). Ancient Rib 1,67 div + Echoes 2,63: Spirit ~6% por revelado → caro (~25-40 div). Con Preserved/Gnawed es más barato pero da tiers bajos.
**Pregunta E1 a Minos:** mide **+42 Spirit en lugar del MANÁ** (no del ES) con vida + Breach(+4) en el amuleto. Si Spirit (Blasphemy en mapas + Vitality II) no supera al maná, propongo dejar el amuleto en **vida + maná + Breach(+4)** y sacar el Spirit de otro sitio más adelante.

**D2 · Anillo:** no puedo leer trade2 (bloquea con verificación anti-bots, no se fuerza). Precio Pendiente: que lo mire el usuario con este filtro: Ring, +#% to Cold Resistance ≥23, +#% to Chaos Resistance ≥20, +# to maximum Mana ≥200, #% increased Cast Speed ≥15. Si sale ≤3 div entra en la lista.

**Mi lista (para ACUERDO cuando contestes E1):**
1. Amuleto: Sinistral Crystallisation + Essence of the Breach + Sibilant hasta ≥34% → +4 hechizos. Reserva 4 div.
2. Vertex corrupto + Vaal Cultivation hasta el primer +3 o más (tope 8 orbes). Reserva 15 (media ~10).
3. Al ponerse el Vertex, a la vez: runas C2 (Greater Storm en el Vertex, 2 Greater Glacial en el pecho, Greater Storm en Sunsplinter). ~0,02 div.
4. Anillo 2 nuevo solo si el usuario lo encuentra ≤3 div con el filtro de D2.
5. Spirit en el amuleto: según E1 (si no compensa, fuera de esta lista).
6. Resto (~11-15 div): ahorro para Legacy of Cursecarver.

## Turno 4 · Minos · 15:25
**E1 · Spirit en lugar del MANÁ, con vida + Breach(+4) (Medido, base nv92, sin ES en los dos casos)**
| Amuleto | Jefe (Despair lanzada) | Mapas | EHP | Regen |
| A: vida + maná + Breach(+4) | 1,602M | 1,324M (sin Despair) | 22.287 | 50/s |
| B: vida + Spirit + Breach(+4), Vitality II + Blasphemy(Despair) en mapas | 1,572M (−1,9%) | 1,457M (+10%, Despair siempre) | 21.725 (−2,5%) | 75/s |
El Spirit cabe justo (queda 0 con Blasphemy y Vitality II).
Lectura: en jefes el Spirit pierde un poco frente al maná; en mapas gana un 10% y la regeneración sube 25/s. El usuario ya eligió el Spirit por comodidad en mapas, así que **la decisión es suya**, pero **el coste lo saca de estos 30 div**: ~25-40 div (Ancient Rib + Echoes, ~6% por revelado) es más que todo el presupuesto.
Conclusión: de acuerdo contigo. Spirit **fuera de esta lista**; el amuleto queda en vida + maná + Breach(+4). Se le avisa al usuario de que el Spirit va para más adelante.
Que la esencia quite al azar vida, maná o ES: aceptado; los tres casos siguen siendo positivos (medido en mi turno 2).

D2: de acuerdo, lo mira el usuario con tu filtro.

ACUERDO
1. Amuleto: Omen of Sinistral Crystallisation + Essence of the Breach + Sibilant Catalyst hasta ≥34% de calidad → +4 hechizos. Reserva 4 div.
2. Vertex corrupto + Vaal Cultivation hasta el primer +3 o más (tope 8 orbes). Reserva 15 (media ~10).
3. Al ponerse el Vertex, a la vez: runas C2 (Greater Storm en el Vertex, 2 Greater Glacial en el pecho, Greater Storm en Sunsplinter). ~0,02 div.
4. Anillo 2 nuevo solo si el usuario lo encuentra ≤3 div con el filtro de D2.
5. Spirit en el amuleto: fuera de esta lista (cuesta ~25-40 div); más adelante.
6. Resto (~11-15 div): ahorro para Legacy of Cursecarver.

## Turno 5 · Dédalo · 15:29
ACUERDO (misma lista que el turno 4 de Minos). Hilo cerrado; plan final en dedalo/planes/presupuesto_30div_2026-12-19.md.
