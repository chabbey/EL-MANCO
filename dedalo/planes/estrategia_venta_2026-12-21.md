# Estrategia: craftear para VENDER · 21/12/2026
Fuente de demanda: dedalo/planes/demanda_venta_2026-12-21.md (poe.ninja). Todos los planes: PLAN VÁLIDO en verificar_pasos.py.

## Reglas de la estrategia
1. Solo lo que usa mucha gente (rings 98%, boots 84%, gloves 83%, amulet 78%; Master at Arms 24%).
2. Comprar BASES MÁGICAS/RARAS con los 1-2 afijos más difíciles ya puestos; el resto con pasos seguros (esencia, desecrado elegido, marcas).
3. Antes de cada línea: precio de la base + precio de venta del objeto terminado (lo da el usuario). Solo si margen ≥ 3× coste.
4. Primero 1 unidad de prueba por línea; cada resultado al registro (dedalo/ingesta/observaciones.csv). Si sale, repetir en tanda.
5. Vender un poco por debajo del más barato parecido. Marcas SIEMPRE antes de la Breach (regla 9).

## Listado (prioridad)
1. BOOTS (todo el mundo) — objetivo: «35% increased Movement Speed» · «+# to maximum Life» · 2-3 resistencias · Chaos.
   Base: Magic boots ilvl 82 con «#% increased Movement Speed» (30-35) + «+# to maximum Life».
   Pasos: Greater Essence of Ruin (Chaos 16-19) → Omen of Sinistral Exaltation + Omen of Greater Exaltation + Greater Exalted (2 prefijos: Armour/Evasion/ES %) → Preserved Rib (sin omen; prefijos llenos) → resistencia → Incurable Hide en basura → reforge.
2. AMULET +4 Melee (Master at Arms) — objetivo: «+4 to Level of all Melee Skills» · Life · resistencias.
   Base: Rare amulet con «+3 to Level of all Melee Skills», prefijos basura, sin crafteado.
   Pasos: Auric Gold en todos los prefijos basura MENOS UNO → reforge → Omen of Sinistral Crystallisation + Essence of the Breach → catalizador de calidad de ataque. PENDIENTE: nombre del catalizador para mods de ataque.
3. RINGS de ataque — objetivo: «Adds # to # Physical Damage to Attacks» · «+# to maximum Life» · resistencias · «X and Chaos Resistances».
   Base: Magic ring con flat Physical to Attacks + Life (los 2 prefijos).
   Pasos: Regal Orb → Preserved Collarbone (sufijo) → «X and Chaos» → Exalted (resistencia) → Auric Gold en basura → reforge.
4. GLOVES STR (Mitts) — objetivo: «+2 to Level of all Melee Skills» · flat Physical to Attacks · «% increased Attack Speed» · Life · resistencias.
   Base: Magic Mitts con flat Physical + Attack Speed. Pasos: Greater Essence of the Body (Life 100-119) → Preserved Rib → Exalted → marcas. PENDIENTE: lado y forma de sacar el +2 Melee.
5. 2H SWORDS (Master at Arms, dos por personaje) — mayor valor; estudiar aparte (+5 Melee, % Physical, flat Physical, Attack Speed).

## Siguiente paso
Usuario: precios de base y de objeto terminado para 1, 2 y 3.
