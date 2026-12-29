# Validación del motor contra poe.ninja — 29/12/2026 (Minos)

**Muestra:** 13 personajes de la liga Conquerors of Wraeclast (Softcore): Eryndraloom más 12 del top de poe.ninja, de clases distintas. Archivo: ninja_validacion.json, bajado con el navegador del usuario porque poe.ninja da 403 a la nube.
**Comparado:** 13 stats que el juego muestra: vida, ES, maná, spirit, Str/Dex/Int, las 4 resistencias, armadura y evasión. También el total de resistencia con lo que pasa del tope.
**Referencia:** los stats de poe.ninja. Para Eryndraloom coinciden con lo que el usuario ve en el juego (77/77/76/76 el 28/12).

## Resultado
| | Stats mal (de 169) | Personajes exactos (de 13) |
|---|---|---|
| Motor antiguo, con las misiones del usuario aplicadas a todos | 40 | 3 |
| Motor antiguo, sin misiones de elección | 59 | 1 |
| **Motor nuevo** | **11** | **10** |

## Errores encontrados y arreglos
1. **Las misiones del XML se pisaban.** `s_load` forzaba siempre las 9 misiones fijas a «hechas», aunque el export dijera otra cosa. Por eso BABYROSHAN tenía +72 de vida (Molten Shrine). Ahora con `quest_mode='export'` se respeta el XML.
2. **Las misiones de elección iban como mods sueltos y se aplicaban a todos.** Antes eran el archivo quest_usuario.txt, inyectado como custom mods. Ahora son entradas de configuración nativas de PoB (`quest_usuario.json`, solo en `quest_mode='usuario'`). Las de Pablo, confirmadas otra vez con el ajuste: Ngamahu +5% fuego, Tasalio +5% frío, Tawhoa +5% rayo y Tribal Medicine 30% Armour/Evasion/ES.
   - Las misiones de elección (Halls of the Dead ×3, Tribal Medicine, Seven Pillars, Venom Draught, Goddess of Justice) explicaban la mayoría de las diferencias: ±5 de atributos, ±5% de resistencias y ±30% de defensas.
3. **Afinidades del Pale Sovereign's Demand:** solo había 3 modeladas de 97. Ahora están las 97 (afinidades_1.0.1.json, poe2db 29/12). Acepta los recuentos exactos de poe.ninja (`afin_cuentas`). Si no se pasan, recuenta de forma heurística.
   - El recuento heurístico acierta en 6 de 9 personajes.
   - Falla en Maná (7 frente a 6), Aura (4 frente a 3) y Fuego (4 frente a 5).

## Lo que sigue sin cuadrar (no inventado: NO SÉ la causa)
- **Master at Arms (sotsunaku):** las resistencias salen muy por debajo (fuego 60 frente a 86, frío y rayo −9 frente a 82) y la armadura por encima.
  - PoB 0.26 no lee varios nodos de esta ascendencia nueva de la 1.0: Inspiring Leader (+25% a todas las elementales con banners), Traditions of Combat y Manifold Master.
  - No afecta a nuestra build.
- **Assassin (KingPin):** spirit 689 en el motor frente a 854 en poe.ninja. La causa probable es algo de Prospero's Coins o de un nodo de Assassin no modelado. Sin confirmar.
- **Lich:** spirit 239 frente a 249. Causa desconocida.
- **Dos personajes con Pale Sovereign's Demand engarzado** (ResurrectEndlessFlame y BABYROSHAN): para poe.ninja no tienen ninguna afinidad activa, y sus stats cuadran sin ellas. No sé por qué. Con el recuento heurístico, el motor les daría bonos.
- **EHP:** no se valida. poe.ninja usa otro modelo de enemigo y el juego no muestra el EHP.
  - Eryndraloom: 8.983 en el motor (Pinnacle, −60) frente a 9.958 en poe.ninja.
  - Beidat's Will y Beidat's Hand reservan cada uno un 33% de vida. El motor lo cuenta.
- **DPS:** no se valida. poe.ninja no publica un DPS comparable.

## Aviso de método
poe.ninja no publica las misiones de elección, así que se han deducido por ajuste. Para cada personaje se prueban las opciones de cada misión y se queda la que mejor cuadra; son opciones fijas de +5 o +30%. Por eso no pueden tapar cualquier error, pero sí diferencias de ese tamaño. Vida, ES, maná, armadura y evasión cuadran exactos con las mismas opciones, y eso es la parte fuerte de la prueba.
Eryndraloom no cambia: DC 8,27M, EHP 8.983 y resistencias 75/77/76/76, igual que antes del arreglo.
