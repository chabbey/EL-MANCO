# Método de ingesta de crafteos de la comunidad (Dédalo)

Pedido por el usuario el 19/12/2026. Sirve para convertir cualquier crafteo que publique la gente (vídeo, guía, post, stream, mensaje del usuario) en datos que el motor pueda usar. Se aplica siempre, junto con la regla de barrido histórico de PROTOCOLO.md.

## Pasos

1. **Captura de la fuente**
   - Guardar URL, autor, fecha de publicación, versión del juego en esa fecha y tipo (vídeo, guía, post, stream).
   - Si hay guía escrita, se lee primero. Del vídeo se sacan los subtítulos (reproduciendo en silencio a 2x y leyendo `.ytp-caption-segment`) y la descripción.
   - Lo que más vale está en lo que se dice de pasada: intentos hechos, aciertos, precios, fallos.

2. **Barrido histórico** (regla de PROTOCOLO.md)
   - Ver cuándo salieron las mecánicas que usa la receta.
   - Revisar los parches desde entonces hasta hoy: ¿la receta sigue funcionando en la versión actual?

3. **Ficha de receta** (`recetas/<id>.json`, formato abajo)
   - Objetivo y uso (qué build, qué slot).
   - Base: tipo, ilvl, rareza y afijos de entrada.
   - Pasos ordenados. Cada paso lleva la acción, los materiales, qué se busca, qué hacer si falla y si es «de suerte».
   - Resultado final y lo que hace bueno al objeto.
   - Mods con el texto en inglés exacto del juego.

4. **Observaciones** (`observaciones.csv`)
   - Cada número de intentos y aciertos que dé la fuente va a una línea: mecánica, objeto, resultado, intentos, aciertos, versión y fuente.
   - También los resultados que salieron sin ser el buscado (sirven para conocer el pool).
   - Nunca se inventa: si la fuente dice «unos 10», se apunta 10 y se marca `aprox`.

5. **Verificación**
   - Comparar los resultados vistos con el pool de poe2db y del motor (`dedalo_craft.py pool`).
   - Si salen resultados que el motor no conoce, o el motor da otra probabilidad, se anota la contradicción.

6. **Estimación**
   - `python3 dedalo/ingesta/ingesta.py estimar` junta todas las observaciones de la misma mecánica y resultado.
   - Da la probabilidad, un intervalo del 90% (Wilson), los intentos medios y el p90.
   - Con menos de 30 intentos la estimación se marca como **Rango**, no como Calculado.

7. **Coste y valor**
   - Precios de materiales y de venta a Minos (Pluto está cerrado).
   - Coste por acierto = intentos medios × coste por intento + coste de acabado.
   - El precio que dice el autor es «pedido», no venta, hasta que se confirme.

8. **Guardar**
   - Ficha y observaciones en `dedalo/ingesta/`.
   - Resumen en `dedalo/CONOCIMIENTO.md` y una línea al Registro común (BITACORA.md).
   - Si la receta le sirve al usuario, se hace un plan en `dedalo/planes/`.

## Formato de la ficha (JSON)

```json
{
  "id": "pecho_es_heart_of_ice",
  "nombre": "Pecho ES con Heart of Ice",
  "fuente": {"url": "", "autor": "", "fecha": "AAAA-MM-DD", "version": "1.0.0c", "tipo": "video|guia|post|stream|usuario"},
  "barrido": "mecánicas y desde qué parche; cambios posteriores",
  "uso": "build / slot",
  "base": {"tipo": "", "ilvl_min": 0, "rareza": "magic", "afijos_entrada": []},
  "pasos": [
    {"n": 1, "accion": "", "materiales": [""], "busca": "", "si_falla": "", "suerte": false, "mecanica": ""}
  ],
  "resultado": {"prefijos": [], "sufijos": [], "otros": []},
  "valor_declarado_div": null,
  "estado": "Confirmado|Calculado|Rango|Condicional|Pendiente",
  "notas": ""
}
```

`mecanica` en un paso de suerte enlaza con `observaciones.csv` (p. ej. `bloodvial_eldra:body_es`).

## Uso del script

```
python3 dedalo/ingesta/ingesta.py validar                 # revisa todas las fichas
python3 dedalo/ingesta/ingesta.py observar --mecanica bloodvial_eldra:body_es \
    --resultado "Grants Skill: Heart of Ice" --intentos 24 --aciertos 1 \
    --version 1.0.0c --fuente "URL" [--aprox] [--fecha AAAA-MM-DD]
python3 dedalo/ingesta/ingesta.py estimar [--mecanica X]   # probabilidades e intentos
python3 dedalo/ingesta/ingesta.py ficha <id>               # receta + estimación de sus pasos de suerte
```
