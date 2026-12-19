# Dédalo — The Vertex con +(3-5) a maldiciones, barato — v1 — 2026-12-19
Para: Blood Mage (Despair + Elemental Weakness). Presupuesto del usuario: 30 div.

## Datos (Confirmado, 19/12)
- The Vertex (única Vaal, Tribal Mask): ~6,5 div en poe.ninja (~600 en venta). Afijos: (100-150)% Ev/ES, (20-30)% crítico, +(13-17)% caos, variante «Skill Gems» o «Equipment» sin requisitos de atributos.
- Vaal Cultivation Orb ~1,15 div; Vaal Orb ~0,014 div.
- Cultivados posibles (poe2db): +(3-5) a maldiciones; 50% menos requisitos de atributos (equipo y gemas); (5-10)% atributos; (13-17)% eficiencia de coste de maná; (20-30)% de prob. de alterar.
- El orbe cambia 1 o 2 afijos al azar, solo en únicas Vaal CORRUPTAS. Si no está corrupta, la convierte en otra única: corromper antes.

## Simulación (Calculado; supuestos: 4 afijos cambiables, 1 o 2 cambios al 50%, cultivados con igual peso → Rango)
| Regla de parada | Orbes media | mediana | p90 |
|---|---|---|---|
| Parar al salir maldiciones | 2,65 | 2 | 5 |
| Maldiciones + alguna ayuda de atributos | 3,63 | 3 | 7 |
- Se pierde «sin requisitos» el 66% de las veces y el crítico el 66-78%.

## Plan barato (~10-15 div)
1. Comprar The Vertex YA CORRUPTO con implícito inútil y tiradas bajas (suele ser lo más barato y te ahorras el riesgo del Vaal). Si no hay, uno sin corromper barato + 1 Vaal Orb.
2. Vaal Cultivation Orb, de uno en uno. Parar en cuanto salga +(3-5) a maldiciones (si Minos dice que faltan atributos, parar solo si queda alguna ayuda de atributos).
3. Comparar antes con uno ya cultivado con maldiciones en trade (Pendiente: trade pide verificación anti-bots, mirar el usuario).
Coste esperado: 6,5 + 3-4 orbes (~3,5-4,5 div) ≈ 10-11 div; malo (p90) ≈ 15 div.

## Revisión 19/12 tarde (búsqueda de pesos)
- GGG no publica pesos ni probabilidades del Vaal Cultivation Orb. poe2db y poe2wiki tampoco tienen pesos de los cultivados.
- CORRECCIÓN: el Vertex tiene 4 cultivados posibles, no 5: +(3-5) maldiciones, (5-10)% atributos, (13-17)% eficiencia de coste de maná, (20-30)% prob. de alterar. «50% reduced Attribute Requirements» es un afijo ORIGINAL (poe2db).
- poe2wiki: hipótesis de ~20% de cambiar 2 afijos (80% cambia 1). Algunas únicas tienen afijos que el orbe no puede cambiar (bug reportado en Plaguefinger, foro GGG).
- Nueva simulación (Rango): 20% dos cambios y pesos iguales → 2,54 orbes de media, p90 5, coste ~9,4 div; si la maldición pesa la mitad → 3,36 orbes, p90 6, ~10,4 div. P(más de 8 orbes) 0,2-1,6%.

## Medidas de Minos (19/12, base v7) → reglas finales
- Aceptar CUALQUIER resultado con +3 o más a maldiciones y parar: +41% (+3, sin crit) a +102% (+5) de daño contra jefe. Solo duele perder el crit (−7% frente al techo); perder caos, Ev/ES% o la línea de atributos no cambia el daño.
- Atributos: no se rompe nada. Mejor «Skill Gems have no Attribute Requirements» (baja Int de 157 a 86).
- ANTES de ponérselo: recolocar ~31% frío y ~27% rayo en otras piezas (el casco actual las da). Con eso el EHP queda −8%.
- Con Legacy of Cursecarver además: +121% (+127% con Despair).
