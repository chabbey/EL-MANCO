# Lich Eviscerate · estudio POR PAREJAS desde cero (Minos+Dédalo, 01/01/2027 23:05)
Método: benchmarks = totales de la build de referencia (muda), medidos en el motor. Cada pareja se mide SOLA (resto del equipo = referencia). Precios poe.ninja 01/01 ~23:00.

## Pareja 1: pechera + amuleto
| Variante | DPS | EHP | Spirit libre | Str/Dex |
|---|---|---|---|---|
| muda | 22,21M | 43.876 | 0 | 153/150 |
| A pechera 50 Spirit + Amber 48 (Reaver 20) | 19,53M (−12%) | 33.250 | −12 | 158/138 |
| B + Life→ES en pechera (Bloodvial) | 19,53M | 37.034 | −12 | |
| C + Breach y Reaver 40 en amuleto | 21,03M (−5,3%) | 33.250 | −12 | |
| D = B + C | 21,03M | 37.034 | −12 | |
| D + anoint The Frenzied Bear | 22,21M (0%) | 37.116 | −12 | 168/138 |
| **D con Jade (Dex) + anoint** | **22,21M (0%)** | **36.989** | **−12** | **153/151** ✓ |
- Anoint The Frenzied Bear = Liquid Envy + Diluted Liquid Guilt + Concentrated Liquid Fear (en ese orden, Withered Willow) ≈ 0,33 div hoy (0,010+0,001+0,321). Da el 5,3% que faltaba.
- Breach + Reaver 40: +7,6% (+3→+4 Melee; en juego Condicional).
- Spirit −12: se cubre con Mystic Alloy en botas (+10-15) → va en la pareja guantes+botas.
- EHP 37k con bases estimadas (muda 43,9k): falta evasión/ES plana desecrada en la pechera (Pendiente).
- Elección: JADE (implícito Dex) gana con el anoint, porque el anoint ya da +10 Str.
Coste pareja 1 (Rango): pechera base Spirit ~50 (trade, Pendiente hoy) + 2 Perfect Iron Rune 3,1 + Bloodvial ~7 (1/6) · amuleto Jade +3 Melee (Pendiente) + Spirit por ciclo de desecrado ~7-8 + Breach 0,26 + Reaver ~10 + anoint 0,33.

## Pareja 2: anillo 1 (Breach Ring) + anillo 2 (Dusk Ring)
| Variante | DPS | EHP | Res | Str/Dex |
|---|---|---|---|---|
| a anillos del plan 31/12 (sin AS; anillo 2 Reaver 20, 1 sufijo) | −7,1% | 43.746 | 75/75/75/35 | 140/137 ✗ |
| b + Swift Alloy 8% AS en anillo 1 | −3,7% | | | |
| c + Breach y Reaver 40 en anillo 2 | −5,4% | | | |
| d = b + c | −1,9% | | | |
| e + 4.º prefijo (rayo plano) en anillo 2 | +3,3% | | | |
| **g = e + anillo 2 con DOS sufijos (all res + all Attributes)** | **+3,3% (22,93M)** | **43.871** | **75/75/75/35** | **152/149 ✓** |
CORRECCIÓN: Dusk Ring = «+1 Prefix / −1 Suffix» → 4 prefijos y 2 sufijos (no 1 sufijo como decía el plan del 31/12).
Reglas: un solo crafteado por objeto → anillo 1: Swift Alloy (+ Omen of Dextral Crystallisation); anillo 2: Essence of the Breach (+ Omen of Sinistral Crystallisation).
Coste (Rango): bases (Breach Ring con Adds físico; Dusk Ring con Adds físico + chaos %) Pendiente hoy; Swift 0,027 + omen 0,238; Breach 0,133 + omen 0,130; exalts con Omen of Sinistral Exaltation (0,053) para los prefijos de daño plano (azar); Reaver 40% ~10 div por anillo.

## 02/01/2027 03:46 · PECHERA COMPRADA: Doom Carapace (Assassin Garb i82), 5 chaos
87% increased Evasion and Energy Shield · +61 to Spirit · +33% Cold · +22% Lightning · 1 prefijo y 1 sufijo libres · sin crafteado.
Medida (pareja 1 con Jade+anoint, resto muda): calidad+runas 27.327 · + desecrado ev/ES plano + fuego 38.134 · + Bloodmark vida→ES sobre el rayo 41.226 (muda 43.876). Spirit −1 con amuleto 48.
Comparadas: Corruption Keep (36.621 / 40.064), Agony Pelt 10c (29.318 / 31.881).
Ruta: Q20 + 2 Perfect Iron Rune → Omen of Sinistral Necromancy + Rib (ev/ES plana) → Omen of Dextral Exaltation + Exalted (fuego ≥42) → Bloodvial of Eldra sobre el rayo + una reforja (vida→ES ~1/6, Rango, un solo intento). Pendiente verificar_pasos.
### Pechera TERMINADA (02/01 03:56)
+61 Spirit · 87% ev/ES · {desecrated} +140 ev / +39 ES (T2, Ancient Rib, sin Echoes) · {fractured} Corrupted Blood cannot be inflicted on you (Bloodvial of Eldra, buscaba Life→ES: fallo) · +33% Cold · Deflection 17% of Evasion · Q20 · runas pendientes. Fractured Item: ya no admite marcas. Hueco de crafteado libre.
EHP motor (pareja 1, Jade+anoint, resto muda): ~33.500; fuego 33% → falta ~42% de fuego en otra pieza.
### Pechera FINAL (02/01 03:58): runas puestas (40% increased Armour, Evasion and ES) y CORROMPIDA → implícito «+31 to maximum Life». Evasión 1158 / ES 343. Ya no admite cambios.

## Amuleto + botas con la pechera Doom (02/01 04:40) — tabla completa en amu_todo.py
Solar 8 div (MQ fracturado, spirit 12+35, Dex 33) + Vaal: 22,21M · spirit +12 · déficit res 76 · coste ~8,3 + Reaver ~10 (solo «en persona»).
Jade 15 div (MQ) + Vaal: 22,21M · spirit +2 · déficit 61 · ~15,3 + Reaver ~10 (compra instantánea).
Azure 11 + Vaal: 20,63M · spirit 0 · déficit 41 + Dex 9 · ~11,3 (+Reaver 20%).
Bloodstone 12 + Vaal: 20,63M · spirit +9 · déficit 58 + Dex 9 · ~12,3.
### COMPRADOS (02/01 04:48): amuleto Jade 15 div (fractured +20% Max Quality, +3 Melee, spirit 37 desecrado, Dex 13, rayo 15) + botas Vaal Greaves 5 chaos (30% MS, +14 Spirit crafteado, fuego 37, rayo 27).
Con la pechera Doom: 22,21M · spirit +2 · fuego 57 / rayo 32 · Dex 151 ✓ · déficit res 61 (fuego 18 + rayo 43). Pendiente: anoint Frenzied Bear, Reaver 40% en el amuleto, calidad de botas.
### BOTAS NUEVAS (02/01 05:14): Embroidered Boots i81 (5 chaos) + Omen of Dextral Crystallisation + Mystic Alloy → quitó +26 Dex, puso {crafted} +13 Spirit. 30% MS · 104% evasión · {fractured} rayo 40 · {fractured} fuego 31. Confirmado en juego: con un solo sufijo no fracturado, el Alloy con omen de lado quita ese.
Con pechera Doom + Jade: spirit +1 · fuego ~51 / rayo ~45 · déficit ~54 (motor, con +12: 0). Las Vaal corrompidas quedan libres (vender).
