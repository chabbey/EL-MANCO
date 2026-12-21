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

## Barrido de la red (buscar crafteos nuevos)
Cuándo: al empezar cada sesión de Dédalo, al salir un parche o hotfix, y cuando el usuario lo pida.

1. **Qué buscar**
   - Las mecánicas de la liga: Forgemark, Bloodvial, Bloodforged, desecración, Cultivation, esencias.
   - Los slots que más se venden (poe.ninja/poe2/builds: anillos, botas, guantes, amuleto, casco ES).
   - Los objetos de las builds del usuario.
2. **Dónde, por orden**
   - **Guías escritas:** Mobalytics (perfiles de creadores), Maxroll, poe-vault, game8. Se leen enteras en el navegador integrado.
   - **YouTube:** buscar «poe2 1.0 craft <slot/mecánica>» con filtro de esta semana. Creadores ya seguidos: Anime Princess, Lolcohol, NomadXXxuu. De cada vídeo: descripción (suele enlazar la guía escrita), y subtítulos si hace falta.
   - **China (servidor propio de Tencent, «流放之路：降临», economía separada):** bilibili es su YouTube y se puede leer. Buscar en `search.bilibili.com/all?keyword=<términos>&order=pubdate` con «流放之路2 1.0 做装», «流放之路2 制作», «降临 做装». Muchos vídeos chinos son traducciones de creadores ingleses («AI熟肉»): se cuentan como fuente original, no como dato nuevo. Su web de comercio (poe.game.qq.com/trade2) pide QQ o WeChat: no se usa. Otras webs: 17173, 18183, NGA.
   - **Corea (Kakao) y Taiwán:** Inven (inven.co.kr/board/poe) y poe2db.tw (en chino tradicional); vocus.cc para Taiwán.
   - **poe.ninja builds:** ver qué llevan los mejores personajes y de dónde sale (mods Bloodforged, fracturados, desecrados).
   - **Oficial:** notas de parche y hotfix (poe2db.tw/us/Version_X.Y.Z como espejo, el foro con WebSearch).
   - **Reddit, trade2 y poe2wiki:** suelen bloquear. Si bloquean, no se busca otra vía: se usa lo que salga en buscadores o se pide al usuario que pegue el post.
3. **Consultas tipo (WebSearch, modo estándar; extended si sale poco o viejo)**
   - `poe2 1.0 <mecánica> craft guide`
   - `poe2 <objeto o mod> craft`
   - `"Conquerors of Wraeclast" craft profit`
   - `poe2 <mecánica> odds attempts` (para encontrar intentos y aciertos)
   Las de mecánicas o slots distintos se lanzan por separado y en el mismo turno.
4. **Filtrar:** solo fuentes con fecha y versión 1.0 (o anteriores que el barrido histórico confirme vigentes). Se descartan las que repiten otra sin datos nuevos.
5. **No repetir:** cada URL ingerida va a `fuentes.csv` (fecha, url, autor, ficha, estado). Antes de estudiar algo, se mira ahí.
6. **Ingerir:** cada fuente nueva pasa por los pasos 1-8 de arriba. Las que solo traen números (intentos, aciertos) van directas a `observaciones.csv`.
7. **Informe al usuario:** lista corta de lo nuevo, qué receta es y si le sirve a sus builds o para sacar beneficio.

## Vídeos de bilibili sin subtítulos aparte
Casi todos llevan los subtítulos quemados en la imagen. Técnica: en el navegador integrado, saltar el vídeo cada 2,5 s, copiar a un canvas la franja de abajo (subtítulo) de cada fotograma, apilarlas con su segundo y hacer zoom a la imagen. Comentarios con `api.bilibili.com/x/v2/reply/main?type=1&oid=<aid>`. Sin sesión el vídeo sale a 360p: los textos de los objetos no se leen, solo los subtítulos.

## Subtítulos de YouTube (navegador integrado, 21/12/2026)
El enlace `captionTracks[].baseUrl` de la página devuelve vacío sin el token del reproductor. Lo que funciona: `performance.clearResourceTimings()`, reproducir en silencio, saltar el anuncio (esperar a que no haya `.ad-showing`), pulsar `.ytp-subtitles-button` (apagar y encender), esperar 5 s, coger de `performance.getEntriesByType('resource')` la URL `timedtext?v=<id>` que pidió el propio reproductor, cambiar `fmt=json3`, quitar `tlang` y hacer `fetch`. Ojo: si sale texto de un anuncio, la URL era de otro `v=`.
