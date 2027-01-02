# Motor propio de estadísticas PoE2 (Minos) — diseño
Petición de Pablo (02-01-2027 08:00): sistema PROPIO (no réplica de PoB) que calcule todas las estadísticas que muestra PoB, para equipo real o ficticio (del optimizador). Cobertura total: todas las piezas, únicos y sus corrupciones, jewels (Pale, Prism...), gemas y lineage, todos los árboles y ascendencias (incluidas las Abyssal y nodos ocultos). Estudiar todo el contenido en cualquier idioma. Sin prisa: tardar lo necesario.
PoB solo se usa como ORÁCULO: sus estadísticas de salida sirven para comprobar las nuestras. No se copia su código de cálculo ni sus tablas.

## Fuentes de datos (jerarquía PROTOCOLO regla 12)
1. Datos del juego: RePoE fork PoE2 (github.com/repoe-fork/poe2), extraído de los archivos del juego, versión 1.0.1.2.3 (commit 02-01-2027). Incluye mods con ids de stat, bases, gemas, skills, ascendencias, traducciones de stats en 11 idiomas.
2. Árbol oficial de GGG: github.com/grindinggear/poe2-skilltree-export, 1.0.1 (24-12-2026). 5630 nodos, 12 clases, ascendencias incluida Abyssal Lich.
3. Notas de parche oficiales y poe2db (mecánicas, fórmulas publicadas).
4. Guías y comunidad (con fecha y versión), en cualquier idioma.
Cada dato guarda fuente, versión y fecha; se revisa con cada parche (tarea «Minos · revisión de parches»).

## Arquitectura
- datos/: cargadores de las fuentes -> modelo interno (stats por id numérico del juego, no por texto).
- texto/: traductor texto <-> stat id (usa stat_translations del juego, todos los idiomas).
- calc/: cálculo propio por capas: atributos -> recursos (vida, ES, maná, spirit) -> defensas (res, armour, evasion, deflection, EHP) -> daño (golpe, velocidad, crítico, conversión, supports) -> mecánicas especiales (afinidades, jewels de radio, únicos).
- oraculo/: banco de pruebas con builds reales; compara cada estadística con la salida de PoB. Informe de % de coincidencia por estadística.
- api/: evaluar(build) rápido para el optimizador.

## Fases (cada una se cierra solo cuando coincide con el oráculo)
1. Datos e inventario completo.
2. Núcleo: atributos, recursos, resistencias, defensas, EHP.
3. Daño.
4. Mecánicas especiales, únicos, jewels, ascendencias.
5. Conexión con el optimizador.

## Reglas
- Lo no implementado se marca; nunca se devuelve un número inventado.
- Tolerancia de validación: se publica por estadística.

## Investigación mundial (aclaración de Pablo 02-01-2027 08:04)
«En cualquier idioma» significa BUSCAR en comunidades de todas las regiones, no solo tener los datos traducidos. Cada mecánica se investiga también en:
- China: bilibili (vídeos y artículos), NGA (bbs.nga.cn), 17173, foro oficial de Tencent, poedb (TW/CN).
- Corea: Inven (inven.co.kr), foro oficial de Kakao, poedb KR.
- Rusia: foro oficial ruso, comunidades rusas de PoE.
- Japón, Brasil, Tailandia, Alemania, Francia: foros oficiales y wikis locales.
- EE. UU./global: foro oficial, notas de parche, poe2db, wiki, vídeos de YouTube.
Reglas que se mantienen: nada de Reddit ni espejos, nada de webs RMT, no saltar bloqueos ni CAPTCHAs, webs privadas solo con permiso y en modo lectura. Cada hallazgo se guarda con fuente, región, idioma, versión y fecha, y se contrasta con pruebas propias antes de usarlo.

## Alcance ampliado (Pablo 02-01-2027 08:21)
Todas las jewels y Timeless Jewels, todos los Diamonds y todos los socketables (runas, soul cores, idols, augments).
- Socketables: augments.json (319, con stats por tipo de pieza) — disponible.
- Bases de jewel: 9 en base_items; mods de jewel en mods.json.
- Únicos de jewel/diamond: en datos/unicos.json (poe2db).
- Timeless Jewels: necesitan las tablas de transformación de nodos por semilla (datos del juego AlternatePassiveSkills / AlternatePassiveAdditions / tablas de semillas). No están en RePoE: buscar fuente propia (poe2db, exportación de los archivos del juego). PENDIENTE.
- Jewels de radio (Controlled Metamorphosis, From Nothing, Megalomaniac, Heart of the Well…) y el hueco de la Phylactery del Lich (+100% efecto).
