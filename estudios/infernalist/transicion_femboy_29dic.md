# Transición hacia la build de FemboyFutaAsala (Lich DC) — estudio PARCIAL, 29/12/2026 (Minos)
Pendiente para el 30/12: falta su PoB, porque poe.ninja da 429 en pob-export desde las 21:35. Hay que medir su build con nuestro motor y condiciones (Pinnacle, −60). Antes, validar vida, ES y resistencias contra poe.ninja. Después, ponerle nuestro amuleto, Vertex y Brimstone, y hacer el balance de compra y venta.

## Medido en NUESTRA build (árbol de Eryndraloom, PoB 29/12 15:16)
- Su bastón: DC +5,4% (8,72M).
- Su Vertex (30% crit): −51%. El nuestro tiene +5 Curse; el suyo además nos dejaría sin Int (157/144).
- Su amuleto: +4,4%, o +8,4% con nuestro anoint, pero el spirit queda en −19/−20, la vida baja en −100 y el frío en −4. NO.
- Sus anillos (Gold + Kalandra): +7,1%, pero EHP −1.501 y resistencias de rayo y caos 50/61. Kalandra puede no estar bien modelado en PoB 0.26.
- Su pecho (Vile Robe de ES): DC igual, **EHP 8.982 → 17.898**, ES 2.906 → 6.942, resistencias 77/71/76/72. Perderíamos el Reverie (frascos de vida constantes), que el motor no modela. Hay que comprobar el drenaje de Demon Form, −185/s de vida en el motor. La recarga de ES pasa de 363/s a 1.102/s.
- Sus guantes: resistencias de fuego y rayo 27/43, spirit −7, vida −162. NO tal cual.
- Sus botas: −36% DC, porque se pierde Whispers of Doom (Windscream). Solo valen si Whispers sale del árbol.

## Precios 29/12 (1 div = 373,5 ex)
Compra de lo suyo:
- Prism +2: 220–245 (ya lo tenemos).
- Bastón: 150–500.
- Amuleto: 90–170.
- Pale Sovereign's Demand: 90–115.
- Gold Ring: 30–100.
- Kalandra's Touch: 56.
- Vertex: 7–10.
- Cinturón: 5–12.
- Pecho, guantes y botas: 1–5 cada uno.
- Heart of the Well: 0,9.
- Zafiros: sin preciar.

Venta de lo nuestro (lo que piden por piezas parecidas):
- Brimstone: 100–240.
- Guantes Opulent: 4–30.
- Anillo Entropy Gyre: 1–3.
- Anillo Pandemonium Turn: ~0,2–0,5.
- Cinturón Invoking con cast speed: sin parecidos.
- Reverie: 0,03–0,6.
- Windscream: 0,01–0,5.

Hipótesis del usuario: quizá baste con cambiar guantes, pecho y botas, más el árbol.

## Variante con su pecho y botas en NUESTRO árbol (29/12, 22:00)
- Cambios en el equipo: su Vile Robe y sus Bound Sandals sustituyen a Reverie y Windscream. Todo lo demás es nuestro (bastón, Vertex, amuleto, anillos, guantes, cinturón y joyas), así que la rarity no cambia.
- Cambios en el árbol: se coge Whispers of Doom (47759, con el atributo 62677), y se quitan Efficient Casting y Mana Flask Recovery para no gastar puntos de más.
- Resultado: **DC 8,27M (igual), EHP 8.982 → 20.486, ES 2.906 → 7.863, resistencias 77/77/76/72, spirit 0, Int 128/121, MS 1,24 → 1,90**. Maná: 707, con 38/s de regeneración (antes 737 y 44/s).
- Riesgos sin medir:
  - Se pierde el efecto del Reverie (frascos de vida constantes), que el motor no modela, y queda el drenaje de Demon Form (−185/s).
  - Whispers of Doom duplica el retraso de activación de las maldiciones. Windscream lo anulaba («no Activation Delay»).
  - Dynamism no se debe quitar: el motor da 0 porque «Triggered Recently» está apagado.
- Fallo del motor encontrado: las afinidades se inyectan aunque se quite el engaste del Pale Sovereign's Demand (36130). Hay que corregirlo.

# ESTUDIO CON SU BUILD (Lich, su árbol), motor PoB 0.28, 29/12, 22:45
Validado: el motor da exacto su daño y su EHP de poe.ninja (DC 10.064.044, EHP 23.999). También los de Eryndraloom (5.737.928 y 9.959).
Condiciones: config de su export (Pinnacle, −60), igual que poe.ninja.

| Variante | DC | EHP | Resistencias | Rarity del motor |
|---|---|---|---|---|
| Pablo hoy | 5,74M | 9.958 | 75/77/76/76 | 91 |
| Femboy tal cual | 10,06M | 23.999 | 75/75/75/64 | 108 (poe.ninja dice 123) |

Piezas de Pablo en su build, una a una (frente a Femboy tal cual):
| Pieza | DC | EHP | Notas |
|---|---|---|---|
| Brimstone | −5,4% | = | |
| Vertex +5 Curse | −5,6% | +2.615 | Caos al 77; Int requerida 121 |
| Amuleto Solar | −9,9% | −332 | Rarity 74; resistencias 67/75/74/71 |
| Anillo 1 en lugar del Kalandra | −6,0% | −328 | |
| Anillo 2 en lugar del Gold Ring | −17,2% | −2.175 | Fuego al 52 |
| Los 2 anillos | −14,5% | −872 | Rarity 123; fuego al 52 |
| Guantes Opulent | −13,5% | −3.706 | Se pierde el engaste de joya del guante |
| **Cinturón Invoking** | **+3,3%** | −704 | Resistencias 74/73/72 |
| Pale Sovereign's Demand propio | −6,3% | −1.219 | Caos al 51 |

Combinaciones:
| Combinación | DC | EHP | Resistencias |
|---|---|---|---|
| Cinturón | 10,39M | 23.294 | 74/73/72/64 |
| Cinturón + Brimstone | 9,83M | 23.294 | 74/73/72/64 |
| Cinturón + Vertex | 9,81M | 25.812 | 74/73/72/77 |
| Cinturón + Vertex + Brimstone | 9,29M | 25.812 | 74/73/72/77 |

Precios del 29/12 que faltaban:
- Amuleto Solar de Pablo, parecidos: 20–250 (la mayoría 20–75).
- Zafiros de caos con ES: 16–26 cada uno.
- Zafiro de Spell Damage, ES y crítico: ~0,3.
- Guantes con engaste de joya: 0,2–0,4.

Sin modelar o sin confirmar:
- Kalandra's Touch: el motor no refleja la rarity (108 frente a 123 de poe.ninja). Puede que tampoco refleje otros mods.
- Femboy pide Str 30 y tiene 25. Con el Vertex de Pablo no hay requisitos de gemas.
- Oro del cambio de ascendencia y del árbol: no se sabe la cifra.
