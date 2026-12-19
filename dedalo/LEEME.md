# Dédalo — datos y motor de crafteo de PoE2 1.0

Versión 2 · 18/12/2026 · Dédalo (agente de crafteo de EL MANCO). La versión 1 era del 16/12/2026.

## Qué cambia en la versión 2

- **Pesos de Craft of Exile arreglados.** El importador v1 dejaba sin emparejar 6.555 tramos y los guardaba por nombre de base (con lo que fallaban bases enteras). Ahora empareja por texto + nivel, por grupo y por orden de tier, y guarda los pesos por grupo de base de Craft of Exile. Resultado: **63 de 67 grupos de base completos** (antes casi ninguno). Siguen incompletos Grasping Mail, Belt, Ring (anillos especiales como Dusk Ring) y Crossbow (2 afijos): ahí el programa avisa «SIN PESOS».
- **Forgemark** (`forja`): la liga Conquerors of Wraeclast. Marca uno o varios afijos y calcula qué afijo fracturado puede salir y con qué probabilidad.
- **Bloodvial** (`sangre`): Bloodmark en un sufijo y lista de los Bloodforged posibles de la clase.
- **Desecración** (`desecrar`): huesos Gnawed/Preserved/Ancient, Omens de Necromancy, de facción y Abyssal Echoes. Da dos escenarios porque el juego no publica cómo elige las 3 opciones.
- **Reglas del parche** en `data/reglas_crafteo_1.0.json`, con fuentes (1.0.0, 1.0.0b, 1.0.0c).

## Archivos

| Archivo | Qué es | Fuente | Fiabilidad |
|---|---|---|---|
| `dedalo_craft.py` | El programa | Dédalo | Probado (18/12) |
| `coe_import.py` | Convierte el archivo de Craft of Exile en pesos | Dédalo | Probado con el archivo real del 16/12 |
| `data/ModItem.json`, `Bases.json`, `Essence.json` | Afijos, bases y esencias | Path of Building PoE2 0.26.0 | Datos del juego |
| `data/poe2_craft_data_v1.1_2026-12-17.json` | Por clase: afijos, desecrados, Bloodforged, esencias | poe2db.tw (17/12) | Datos del juego; pesos de poe2db NO oficiales |
| `data/craftofexile_poe2_data_raw_2026-12-16.json` | Archivo de Craft of Exile | craftofexile.com | Pesos estimados por la comunidad |
| `data/coe_weights.json`, `coe_basemap.json`, `desecrated_1.0.json` | Generados por `coe_import.py` | — | Se regeneran con un comando |
| `data/coe_import_report.json` | Informe del emparejamiento | — | — |
| `data/reglas_crafteo_1.0.json` | Reglas de crafteo 1.0 con fuentes | GGG + poe2db | Ver «PENDIENTE» dentro |

## Lo que NO está confirmado (el programa lo marca como CONDICIONAL)

- **Pesos**: el juego no los publica. Los de Craft of Exile son estimaciones.
- **Forgemark**: confirmado (19/12) que el afijo nuevo conserva el lado; `--lado-forja libre` queda solo como comprobación.
- **Bloodforged**: sin pesos; se supone igual probabilidad.
- **Desecración**: no está publicado de dónde salen las 3 opciones ni con qué peso. Escenario A: solo afijos exclusivos de facción. Escenario B: afijos normales (pesos de Craft of Exile) + exclusivos.
- **Empates del Omen of Whittling**: no está verificado cuál quita.

## Preparar los datos (una vez por parche)

```
python3 -I coe_import.py data/craftofexile_poe2_data_raw_2026-12-16.json
```
Para un parche nuevo: abrir `https://www.craftofexile.com/json/poe2/main/poec_data.json` en el navegador, guardarlo en `data/` y repetir el comando con ese archivo.

## Ejemplos

```
python3 -I dedalo_craft.py pool --item objeto.txt --lado prefijo --nivel-min 50
python3 -I dedalo_craft.py paso --item objeto.txt --accion exalt --omen sinistral --orbe perfect
python3 -I dedalo_craft.py paso --item objeto.txt --accion chaos --omen whittling
python3 -I dedalo_craft.py ruta --item objeto.txt --objetivo "maximum Mana" --lado prefijo
python3 -I dedalo_craft.py forja --item objeto.txt --marcar 4 --material perfect --objetivo "Resistance"
python3 -I dedalo_craft.py forja --item objeto.txt --marcar "Strength,Mana" --material greater --objetivo "Spirit"
python3 -I dedalo_craft.py sangre --item objeto.txt --objetivo "Spellslinger"
python3 -I dedalo_craft.py desecrar --item objeto.txt --hueso ancient --omen dextral --echoes --objetivo "Level of all Skills"
python3 -I dedalo_craft.py bucle --p 15 --precio-marca 1 --precio-light 2 --precio-annul 0.27
python3 -I dedalo_craft.py bases --clase Boots --defensa energyshield
```
`objeto.txt` = el texto del objeto copiado en el juego con Ctrl+Alt+C. En `forja`, `--marcar` acepta los números de línea que imprime el programa o un texto.
