# Minos — Estudio +25 % (Cocito y Flegetonte) — progreso v2 (17/12, 09:30)

Motor: PoB2 0.26.0 sin interfaz. Nivel 95. Enemigo pinnacle, penalización −60, misiones hechas.
Todo diseñado con barridos del motor (soportes, anoints, árbol, joyas, ídolos, ascendencia); nada copiado.
Solo objetos reales; precios de poe.ninja (17/12). Lo que no se pudo confirmar va como Pendiente.

## Cocito — Ice Shot (Acolyte of Chayula)
Hay dos lecturas:
- **Config del personaje de referencia:** supone vida baja ("Low Life").
- **Config realista:** vida llena. Las ganancias relativas son las mismas.

| Versión | Cambio acumulado | Ice Shot ref. | Ice Shot realista | vs Limbo | EHP realista |
|---|---|---|---|---|---|
| Limbo-Cadiro (tu plan) | Brimstone + Yoke + Beast Twirl + Cadiro | 190.8k | 142.0k | −29 % | 45.7k |
| Limbo | carcaj Asphyxia's Wrath (~7 ex) | 268.1k | 199.5k | base | 45.7k |
| **Caina** | Ice Shot: Ballistics + Deliberation (fuera Rapid Attacks II y Dominus' Grasp) | 335.5k | 250.9k | **+25.7 %** | 45.7k |
| **Antenora** | + anoint Chakra of Thought en el Yoke | 366.5k | 274.1k | **+37.4 %** | 47.0k |
| Tolomea | + Prism of Belief (+2 Ice Shot) en lugar de Loath Prism | 396.5k | 296.3k | +48.5 % | 47.0k |
| Giudecca (arriesgada) | + gema Ice Shot nivel 21 (Vaal) | 424.1k | 316.9k | +58.8 % | 47.0k |

**Extras medidos**
- Idol of Sirrius en guantes (2,4 div): +4,5 %, sin perder defensas.
- Hit and Run en vez de Deliberation: +17 % más, pero solo dispara después de moverte. Es muy arriesgado.
- Si el jefe llevara descarga (shock) fiable, el Yoke ganaría un tercer ailment: +24 %. La build no la aplica hoy (1 % de probabilidad). Es una idea para probar.

**Avisos**
- **Asphyxia's Wrath:** el motor usa escalofrío al 50 % (el máximo). Contra jefes grandes puede ser menor, y entonces su ventaja baja.
- **Deliberation:** te mueves más lento mientras disparas.

**Descartados**
- Elemental Focus: sin ailments rompe el Yoke.
- Close Combat: Ice Shot es a distancia.
- Immolate y Ambrosia.
- Direstrike: pide vida baja.
- Cambios de ascendencia: el máximo fue +2 %.

## Flegetonte — Blood Mage Toads (EL MANCO)
| Versión | Cambio acumulado | DPS total pinnacle | vs actual | EHP |
|---|---|---|---|---|
| Dite (actual nv88) | — | 266.7k | base | 19.0k |
| Dite 95 | mismo personaje a nivel 95 | 266.7k | 0 % | 19.5k |
| **Flegetonte** | Elemental Weakness nivel 20 (Uncut 20 = 3 div) + calidad 20 en EW y Despair; grupo EW: Concentrated Area + Fire Mastery en vez de Spell Cascade + Efficiency II | 466.7k | **+75 %** | 19.5k |
| **Nesso** | + 7 puntos de nivel 95 (Intelligence, Mental Alacrity, Potent Port) + anoint Endless Blizzard | 589.8k | **+121 %** | 19.6k |
| Gerione | + Prism of Belief (+2 EW) en el socket 47055 | 767.1k | +188 % | 19.6k |
| Gerione + Egrin | + Idol of Egrin en el casco (en lugar de la Greater Mind Rune) | 797.3k | +199 % | 19.5k (−0,8 %) |

**Avisos**
- Concentrated Area reduce el área de Doedre's Undoing, y sin Spell Cascade los sapos se reparten peor en mapas. Para mapear, vuelve a poner Spell Cascade.
- Las Mastery de fuego, frío y rayo no se suman: el motor solo cuenta una.

**Descartados**
- Bone Shrapnel, Fiery Death e Impending Doom: solo funcionan al matar.
- Snake Idol: pierde un 14 % de resistencia al rayo.
- Quitar nodos de maldición o de los sets de armas: el motor no ve los sets de armas.

## Pendiente (Pluto / Dédalo)
- Precio de Prism of Belief con +2 Ice Shot y con +2 Elemental Weakness (el trade está bloqueado por Cloudflare).
- Coste de los anoints Chakra of Thought y Endless Blizzard.
- Dédalo: arco con "+# to Level of all Projectile Skills" (cada nivel de Ice Shot vale ~+6,7 %).

## Lecciones para el motor (Minos)
- El motor no ve los nodos de los sets de armas: hay que bloquearlos antes de recortar el árbol.
- La configuración importada (vida baja, enemigo ignitado o congelado, marcas) cambia mucho los números: hay que dar también la lectura realista.
- Los soportes que actúan "al matar" puntúan alto contra jefes por error: hay que excluirlos.
