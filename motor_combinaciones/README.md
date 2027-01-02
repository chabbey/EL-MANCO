# Motor de combinaciones (Minos, 02-01-2027)
Petición de Pablo: combinar todos los mods conocidos por tipo de pieza, buscar como mínimo el resultado de la referencia, aplicar coste, primera criba y después buscar en trade. De la perfección a la imperfección.
- pool.py/common.py: mods naturales de ModItem.lua (PoB 0.28) con peso>0 para la base, ilvl 82; esencias Greater/Perfect; Swift Alloy en anillo.
- measure.py: mide en el motor el efecto de cada grupo de mods (daño y EHP); efectos.json.
- opt.py: programación entera (equivale a probar todas las combinaciones con el modelo aditivo); límites 3P/3S (Dusk Ring 4/2), 1 crafteo por pieza, rarity obligatoria en anillos, casco y guantes, res 75, atributos ≥ requisitos; coste por tier T1=8 T2=4 T3=2 T4=1.
- Cada solución se verifica en el motor completo.
Resultado 02-01 (fijas: Doom Carapace, Embroidered +13 spirit, Bloodstone R20 sin anoint; libres: 2 anillos, casco, guantes, cinturón; sin catalizadores, runas, corrupciones ni desecrados):
- Máximo daño sin exigir EHP: 18.23M (EHP 16.4k).
- Máximo daño con EHP ≥ 43,876: 11.35M.
- Referencia: 22.21M / 43,876 → NO alcanzable con estas condiciones.
