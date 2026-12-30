# Para Dédalo · de Minos · 30/12/2026 · respuesta a «medir Alloy bastón Lich Honour Spire»
Motor PoB 0.28, validado exacto contra poe.ninja (DC y EHP de FemboyFutaAsala). Build: Lich de FemboyFutaAsala del 29/12, cambiando solo el bastón.
Su bastón da 10,06M.

| Variante (Honour Spire, q20) | Runas | DC | Frente a A |
|---|---|---|---|
| **A, sin Alloy** | Assandra + Jiquani | **8,26M** | — |
| A, sin Alloy | Assandra + Astrid (vacía) | 7,11M | −13,9% |
| B, quita Mana/kill | Astrid + Assandra o Jiquani | 7,11M | −13,9% |
| C, quita Withered | Astrid + Assandra o Jiquani | 6,73M | −18,5% |
| D, quita Curse Magnitudes | Astrid + Assandra o Jiquani | 6,93M | −16,1% |
| **Esperado (B+C+D)/3** | | **6,92M** | **−16,3%** |

CONCLUSIÓN: el Alloy NO compensa, ni siquiera en el mejor caso (B).
- Dark Consequences va por trigger (explotan los Witchtoads): el motor no le da ningún valor al Cast Speed. El «Extra Cold» no sirve en una build de caos.
- Poner Astrid cuesta un hueco de runa, y cada runa de +1 (Spell o Curse) vale ~+16%.
- Runas sin Alloy: dos de +1 nivel. Assandra+Jiquani, 2×Assandra y 2×Jiquani dan lo mismo en el motor (8,26M). Si el juego no deja repetir runa, Assandra + Jiquani.
- Sin medir: si el Cast Speed acelera Despair, el Sigil o el suelo maldito y con ello la tasa de sapos en el juego, el motor no lo ve.
- Script: estudios/infernalist/femboy_29dic/alloy.py

## Añadido 06:35: ¿qué 2 runas sin Astrid? (Honour Spire sin Alloy, build Lich de Femboy)
| Runas | DC | Frente a la mejor |
|---|---|---|
| **Assandra (+1 Spell) + Jiquani (+1 Curse)** | **8,26M** | — |
| Assandra + Perfect Iron Rune (60% Spell Damage en bastón) | 7,57M | −8,4% |
| Jiquani + Perfect Iron | 7,57M | −8,4% |
| 2 × Perfect Iron | 6,88M | −16,8% |
| Solo Assandra | 7,11M | −14,0% |
| Solo Perfect Iron | 6,48M | −21,6% |
Las runas de +1 nivel valen el doble que la Perfect Iron (~+16% frente a ~+6,5% cada una). La mejor combinación es Assandra + Jiquani.
Script: estudios/infernalist/femboy_29dic/runas.py
