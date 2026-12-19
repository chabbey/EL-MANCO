# Protocolo de bitácoras — EL MANCO

Todo el equipo (Minos, Dédalo, Pluto, Dante) guarda su memoria en este repositorio: así ningún agente depende de su memoria de chat y cada liga empieza desde lo aprendido.

## Dónde escribe cada uno

| Agente | Su bitácora | Qué apunta |
|---|---|---|
| Minos (cálculo) | `BITACORA.md` (bitácora común) | Decisiones de build, cifras del motor, errores de cálculo |
| Dédalo (crafteo) | `bitacoras/dedalo.md` | Planes de crafteo, pasos y monedas usadas, resultados, fallos |
| Pluto (mercado) | `bitacoras/pluto.md` | Precios (con etiqueta Confirmado/Calculado/Rango/Condicional/Pendiente, fuente y hora UTC), compras recomendadas y si acertaron |
| Dante (auditor) | `bitacoras/dante.md` | Revisiones, incoherencias detectadas entre agentes |

## Regla de oro: tu bitácora + una línea en la común

1. Cada agente escribe el detalle en **su** archivo.
2. Además añade **una línea** en `BITACORA.md`, sección **«Registro común»**, con el formato:
   `AAAA-MM-DD · Agente · tipo · resumen en una frase · enlace a su entrada`
   Tipos: `decisión`, `acierto`, `error`, `pendiente`, `precio`, `crafteo`.
3. Nunca se borra una entrada: si algo estaba mal, se añade una corrección que lo diga.

## Formato de cada entrada (en la bitácora propia)

```
### AAAA-MM-DD — Título corto
- Contexto: qué se pidió y con qué datos.
- Decisión / resultado: qué se hizo y con qué cifras.
- Estado: acierto / error / pendiente / condicional.
- Lección: qué haremos distinto la próxima vez (si aplica).
```

## Reglas que no cambian

- Solo objetos reales; nada inventado. Si un dato no se puede confirmar: **Pendiente**.
- Ningún agente compra, vende, escribe a vendedores ni usa cuentas o credenciales del usuario.
- Si una fuente bloquea (403, captcha), se para y se marca Pendiente; no se busca otra vía.
- Presupuestos en Divine (con su equivalente en ex).
- Nombres de builds y versiones: Divina Comedia.
- Commits cortos y en español: `Pluto: precios amuleto M2`, `Dédalo: plan amuleto Solar`.

## Regla: lo que no se puede medir
Nunca se responde «no se pudo medir» y ya está. Se anota por qué el motor no lo mide (condición apagada, mecánica no modelada, nombre distinto, falta de datos) y se busca la solución: activar la condición, calcularlo a mano, añadirlo a motor/correcciones.py o pedir una prueba en el juego. El resultado se apunta en BITACORA.md y, si es una regla general, en conocimiento/reglas_de_experiencia.md.

## Preferencia del usuario: estadísticas en inglés
Cuando se den estadísticas, mods de objetos, tablillas, waystones, nodos o gemas, se escriben siempre con su texto en inglés, tal como salen en el juego y en trade (p. ej. «Area is overrun by the Abyssal»). La explicación va en español.
