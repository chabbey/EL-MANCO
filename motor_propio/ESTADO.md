# Estado del motor propio (se actualiza en cada avance)
## 2027-01-02 09:00
- Datos: RePoE PoE2 1.0.1.2.3 (mods, bases, pasivos con ids de stat, gemas, skills), árbol GGG 1.0.1 (clases, overridePairs), 516 únicos (poe2db), 97 afinidades (poe2db), stats por defecto del personaje (poe2db, datos del juego).
- Traductor propio texto→stat (inverso de las traducciones del juego): 86% de líneas de únicos.
- Lector de builds (formato XML de PoB solo como intercambio): objetos, árbol, variantes de nodos, atributos elegidos, jewels, gemas, config, set de armas activo.
- Oráculo: 223 builds con ~900 estadísticas de salida de PoB cada una (oraculo_pob.json, no se sube por tamaño).
- Cálculo v0 contra muda (Lich): Str, Dex, Int(±1), res fuego/frío/caos COINCIDEN. Vida 2040 vs 1940 (falta conversión vida→ES 5%). Pendiente: ES, evasión (Spectral Ward, evasión por Int y por ES de casco, flat local), spirit (+60 de misiones?), rayo (aura Purity of Lightning del cinturón), maná.
## Mecánicas implementadas
- Defensa local: (base+plano)×(1+inc%)×(1+calidad%) — comprobado con casco de muda (539 = PoB).
- Penalización de resistencias −60 (final del juego).
- Magnitud de prefijos/sufijos en jewels; magnitud de resistencias explícitas (cinturón).
- Megalomaniac (Allocates X). Afinidades (Pale) contando objetos equipados con el tag.
- Nodos de atributo: elección str/dex/int; variantes (tatuajes).
## 2027-01-02 09:35 — primera medición sobre 223 builds (oráculo sin skills; ±1% o ±1)
| Stat | Coinciden |
|---|---|
| Str | 92.4% |
| Dex | 91.9% |
| Int | 84.3% |
| Life | 82.5% |
| Armour | 93.3% |
| Spirit | 79.8% |
| Fire / Cold / Lightning res | 79.8% / 78.5% / 65.0% |
| Chaos res | 54.7% |
| Mana | 43.9% |
| EnergyShield | 46.2% |
| Evasion | 23.3% |
- muda (Lich), sin skills: Str/Dex/Int/Life/Mana/Spirit exactos; ES 8547 vs 8448 (+1.2%); Evasión 6286 vs 6304 (−0.3%).
- Hallazgo: la Phylactery del Lich dice «100% increased Effect of bonuses gained from Socketed Jewel», pero PoB NO duplica el jewel. El motor propio sigue el texto del juego (modo «pob» solo para comparar). A comprobar en el juego.
- Skills que tocan defensas (p. ej. Charge Regulation: +20% ES y evasión en muda; Purity of Lightning: +22% res rayo) → fase de gemas.
## 2027-01-02 10:10 — medición 223 builds (sin skills)
```
builds 223 fallos 0
Str                    206/223 =  92.4% 
Dex                    205/223 =  91.9% 
Int                    188/223 =  84.3% 
Life                   185/223 =  83.0% 
Mana                   122/223 =  54.7% 
EnergyShield           183/223 =  82.1% 
Evasion                193/223 =  86.5% 
Armour                 209/223 =  93.7% 
Spirit                 194/223 =  87.0% 
FireResistTotal        178/223 =  79.8% 
ColdResistTotal        175/223 =  78.5% 
LightningResistTotal   145/223 =  65.0% 
ChaosResistTotal       142/223 =  63.7% 
```
- Añadido: Beidat's Hand/Will (Infernalist), keystones (Eldritch Battery, Iron Reflexes, CI, Blood Magic, Giant's Blood, Embrace the Night, Lord of the Wilds), % de defensas del pecho, charms (buff de la base, límite de huecos del cinturón), evasión base 7 (PoB; los datos del juego dicen 27: sin confirmar), spirit local del pecho.
## 2027-01-02 10:45
```
builds 223 fallos 0
Str                    206/223 =  92.4% [(
Dex                    205/223 =  91.9% [(
Int                    188/223 =  84.3% [(
Life                   185/223 =  83.0% [(
Mana                   122/223 =  54.7% [(
EnergyShield           183/223 =  82.1% [(
Evasion                194/223 =  87.0% [(
Armour                 209/223 =  93.7% [(
Spirit                 194/223 =  87.0% [(
FireResistTotal        185/223 =  83.0% [(
ColdResistTotal        182/223 =  81.6% [(
LightningResistTotal   152/223 =  68.2% [(
ChaosResistTotal       142/223 =  63.7% [(
```
- Añadido: nodos específicos de clase (overridePairs del árbol GGG, p. ej. Witch Raw Power→Raw Destruction). Conectividad del árbol implementada pero desactivada (empeora: revisar inicio de clase/ascendancia).
- Abierto: Lich_98 Int 204 vs 193 (sobran 10 de base, sin localizar); maná de Blood Mage −4%; builds nivel 88 maná +2.5%.
- Lich_98: PoB no cuenta los nodos 31950 y 59093 (atributo), aunque están en la lista y conectados. Hipótesis sin confirmar: diferencia de versión de árbol (PoB 1_0 vs GGG 1.0.1).
- 10:55 Kalandra's Touch (refleja el otro anillo), resistencias híbridas (p. ej. Fire and Chaos), caos doblado (Chayula's Gift), jewels engastadas en piezas no son locales → res fuego 89%, frío 90%, rayo 90%, caos 85%.
## 2027-01-02 11:05
```
builds 223 fallos 0
Str                    207/223 =  92.8% [(
Dex                    207/223 =  92.8% [(
Int                    188/223 =  84.3% [(
Life                   186/223 =  83.4% [(
Mana                   178/223 =  79.8% [(
EnergyShield           183/223 =  82.1% [(
Evasion                194/223 =  87.0% [(
Armour                 209/223 =  93.7% [(
Spirit                 194/223 =  87.0% [(
FireResistTotal        199/223 =  89.2% [(
ColdResistTotal        200/223 =  89.7% [(
LightningResistTotal   200/223 =  89.7% [(
ChaosResistTotal       189/223 =  84.8% [(
```
- Eldritch Battery: el ES convertido se suma a la BASE de maná y lo escalan los modificadores de maná (no los de ES). Maná 55% → 80%.
- 11:15 Crimson Power (Blood Mage): vida + 100% del ES del pecho → Life 93%.
## 2027-01-02 11:30 — módulo de gemas v0 (buffs persistentes: Purity, Charge Regulation)
Medición CON skills (oráculo completo):
```
builds 223 fallos 2
Str                    205/221 =  92.8% 
Dex                    205/221 =  92.8% 
Int                    186/221 =  84.2% 
Life                   205/221 =  92.8% 
Mana                   175/221 =  79.2% 
EnergyShield           181/221 =  81.9% 
Evasion                188/221 =  85.1% 
Armour                 206/221 =  93.2% 
Spirit                 192/221 =  86.9% 
FireResistTotal        197/221 =  89.1% 
ColdResistTotal        198/221 =  89.6% 
LightningResistTotal   199/221 =  90.0% 
ChaosResistTotal       184/221 =  83.3% 
```
- Ojo: Purity of Lightning del cinturón «Level 17» → el juego daría +38%; PoB aplica +22% (nivel 1 guardado en el XML). Uso el nivel del XML para comparar; discrepancia anotada.
- 11:45 Spirit base de los Sceptres (100, poe2db) → Spirit 96%. Arreglados los 2 builds que fallaban.
- Int −10 en 17 builds (sobre todo Lich): comprobado que el árbol de PoB (1_0) NO tiene algunas conexiones que sí tiene el árbol oficial GGG 1.0.1 (p. ej. 59093↔23382). PoB deja esos nodos sin conectar; el motor propio usa el árbol oficial actual. Probablemente el motor propio es el correcto para el juego actual; a confirmar.
## 2027-01-02 12:00 — fase 3 (daño) empezada: mp/dano.py
- Daño local de armas de muda: EXACTO contra PoB (Dark Blade físico 40–83, caos 141–232; Commander Sword físico 48–65, caos 175–374). Fórmula: (base + plano local) × (1 + % físico local) × (1 + calidad).
- Multiplicador de crítico 2.35: EXACTO (100% base + 35).
- Probabilidad de crítico: 10.5% (media de las dos armas 5% y 16%) vs PoB 10.53%: PoB no redondea el «+11.06%» del arma; el juego muestra enteros. Diferencia anotada.
- Velocidad (PoB 20.93) depende del modelo de golpes encadenados de Eviscerate: pendiente.
- 12:15 Velocidad (caja negra, muda, Sword Slash del set 2 como skill principal, demás skills apagadas): 2.92175 golpes/s con doble empuñadura; solo Dark Blade 2.2475; sin árbol 2.356; sin jewels 2.714. Charge Regulation +12.3% y War Banner +16% de velocidad. Base del arma 1.449 (690 ms). Mis «increased» suman 39% (+5% condicional) → con una sola arma faltan ~11% sin localizar; la doble empuñadura aporta ×1.30 (a investigar: ¿«more» por doble empuñadura o media de dos armas?).
- Eviscerate: PoB Speed 20.93, TotalNumberOfHits 10.33, AverageBurstHits 40 → modelo de golpes encadenados propio pendiente.
- 12:35 Velocidad resuelta: Sword Slash 2.9203 vs PoB 2.92175 (−0.05%: PoB redondea los ataques por segundo del arma a 1.45; el juego usa 690 ms).
  - Fallaban: (1) implícito «8% increased Attack Speed» de guantes se trataba como local de arma → en armaduras solo las defensas son locales; (2) catalizadores (Reaver +40% en mods de ataque del anillo: 9→12%). Tabla de catalizadores de poe2db. También sube maná 82% y caos 86%.
  - Condición «consumiste una Frenzy Charge en los últimos 8 s»: PoB la da por activa (Megalomaniac The Frenzied Bear +5% velocidad de skill).
  - Doble empuñadura: ×1.30 more (stat del juego 'dual_wield_inherent_attack_speed_+%_final'; valor 30 deducido del oráculo, sin fuente primaria todavía).
- 13:00 Daño base del golpe (Sword Slash, muda, mano principal) EXACTO contra PoB: fuego 163.0–344.7 y caos 2207.8–4669.7 antes de increased/more.
  - Nivel de la skill 31 = gema 20 + 10 (+Melee) + 1 (+Strike) → damage_multiplier 533% (datos del juego por nivel).
  - Daño añadido global a ataques con catalizador (anillos Reaver 40%).
  - Conversión «Chaos Incarnate» (keywords.json del juego: 100% del daño de ataque a caos).
  - «Gain as extra»: Heart of the Well + árbol + Unholy Might (keywords.json: 30% del daño como caos extra), calculados sobre el total antes de convertir.
  - Pendiente: increased por tipo (PoB usa 249% genérico + 268% caos), Rage (×1.30 more), efectividad contra el enemigo (caos ×1.8, fuego ×0.5) y crítico.
## 2027-01-02 13:20 — primer DPS completo de un ataque
Sword Slash de muda (skills de apoyo apagadas): golpe medio 63,197 vs PoB 63,221 (−0.04%), velocidad 2.9203 vs 2.92175, **DPS 184,552 vs 184,716 (−0.09%)**. Golpe de caos MH 31,876–67,420 = PoB exacto.
- Escalado: (1 + increased genéricos + del tipo) × Rage (keywords.json: 1% more de ataque por Rage) × (1 − res. del enemigo) × (1 + daño recibido).
- Withered con Withering Disintegration: 5% por stack (keywords.json) × 10 stacks × (1 + 60% de magnitud) = +80% daño de caos recibido.
- Enemigo por defecto: res. elementales 50%, caos 0% (mismo supuesto que PoB; configurable).
- Crítico: media × (1 + prob. × (multiplicador − 1)).
- AVISO: el glosario del juego (keywords.json) dice que la doble empuñadura «no da beneficios pasivos», pero PoB aplica ×1.30 de velocidad. Uso ×1.30 solo para comparar; hay que comprobarlo en el juego.
- 13:40 Buffs de otras skills (dano.dps): War Banner (+25% attack speed, 25% more daño de ataque), Charge Regulation (+19% velocidad de skill con Frenzy), Berserk (efecto de Rage), maldiciones vía Blasphemy (Despair: −res. caos). Sword Slash con todo activo: velocidad 3.749 vs PoB 3.751; golpe medio 132,955 vs 142,437 (−6.7%).
  - Diferencias localizadas: Berserk en PoB da +73% de efecto de Rage (yo 58% con nivel 19 → faltan supports/niveles: Dialla's Desire, Uhtred's Augury, Direstrike); Despair en PoB quita −17% de res. caos (yo −49%): reducción del efecto de maldición (¿jefes?/supports Blasphemy) por confirmar con fuentes. El árbol suma −3% (Void, con enemigo maldito).
  - Cargas de poder: PoB NO las da por activas (crítico sin cambios); las de Frenzy sí.
- 14:00 Sword Slash de muda CON TODAS las skills: DPS propio ≈ PoB (ver cifra en el commit). Añadido:
  - Gemas de soporte sobre buffs: niveles (Dialla's Desire +1, Uhtred's Augury +2 con otros dos supports), calidad (stats de calidad del juego: p. ej. Berserk 0.5% de efecto de Rage por 1%), Direstrike (daño de ataque en Low Life mientras reserva spirit).
  - Maldiciones por Blasphemy: efecto × (1 + calidad + árbol) × (1 − 41% de Blasphemy) × (1 − 50% contra jefe: supuesto de PoB, SIN fuente primaria para PoE2).
  - Low Life calculado: Atziri's Communion reserva 0.66% de vida por spirit → Blasphemy con 2 maldiciones (120 spirit) = 79% de vida reservada → Low Life (Killer Instinct +60%).
## 2027-01-02 14:20 — Eviscerate (skill principal de muda)
Propio: DPS 20.27M vs PoB 22.21M (−8.7%); golpe medio 522,450 vs 530,522 (−1.5%); velocidad 19.40 vs 20.93 (−7.3%); golpes por uso 20 = PoB.
Modelo propio (documentado):
- Nivel 32 = gema 20 + 1 (gema corrupta, corruptLevel del XML) + 11 de objetos → damage_multiplier 648%. Daño base = PoB exacto.
- Golpes por uso N = Frenzy máx (4) × (3 + 1 por calidad 20%) × (1 + 25% Heightened Charges) = 20.
- Rampa: +5% more por golpe previo → media 5% × (N−1)/2 = 47.5%.
- Velocidad: un uso = 1 acción a velocidad normal + N golpes a 580% → multiplicador efectivo N / (N/5.8 + 1) = 4.496 (= PoB).
- Supports: Close Combat (30% «según distancia»; se usa 60% = 18% como PoB, supuesto), Execute III 30% en Low Life, Rageforged II 35% (enfurecido), Medved's Felling +5% attack speed por 5 Rage.
- DPS = (golpe medio mano principal + mano secundaria) × usos… (las dos armas golpean por separado).
Pendiente: PoB usa velocidad base 2.03 = 1.45 × 1.40 con doble empuñadura en Eviscerate (en Sword Slash ×1.30); el glosario del juego dice que la doble empuñadura no da bonos pasivos → comprobar en el juego. Golpe −1.5% sin localizar.
- 14:40 Eviscerate: golpe medio 531,204 vs PoB 530,522 (+0.13%) tras corregir el orden del efecto de maldición. Con el factor de doble empuñadura del oráculo (×1.40) el DPS cuadra con PoB (ver commit).
- DOBLE EMPUÑADURA — fuentes contradictorias, SIN resolver:
  - poe2wiki (Dual wielding): «no da bonos de stats inherentes»; las skills que golpean con las dos armas usan la velocidad media de ambas.
  - Notas del parche 1.0 (recogidas por varias webs): los ataques que golpean con ambas armas usan siempre la velocidad media.
  - mgn.gg: «dos espadas dan 1.3× de golpes de arma a igual velocidad base (0.65 × 2)» → sugiere 35% menos daño por mano.
  - Datos del juego de Sword Slash y Eviscerate: solo «Both weapons Hit separately»; ningún stat de velocidad por doble empuñadura.
  - PoB: ×1.30 (Sword Slash) y ×1.40 (Eviscerate).
  → Prueba en el juego propuesta a Pablo antes de dar por buena una regla.
## 2027-01-02 14:55 — primera medición de DAÑO en el oráculo (skills de ataque principales)
- 19 builds con ataque principal medidas; 4 dentro de ±2% (las 4 Lich Eviscerate: muda, ruta1, ruta2, version_dedalo → −0.0%).
- Fallan (esperado, mecánicas sin implementar): Eviscerate de Blood Mage/Master at Arms (otra configuración de cargas/armas), Oil Grenade, Falling Thunder, Tasalio's Charge, Engulf in Darkness, Molten Shower, Charged Slash, Rampage, Explosive Spear; errores con Ice Shot/Leap Slam/Sword Slash (arma sin base: arcos, ¿desarmado?).
- Hechizos y skills activadas (Cast on Elemental Ailment, Elemental Weakness como grupo principal, Exsanguinate, Comet, Arc…) pendientes: PoB elige la skill activa dentro del grupo (mainActiveSkill) → añadir al lector.
- 15:10 Hechizos v0 (dano.hechizo): Comet (base-frostbolt-comet, Infernalist, activado por Cast on Elemental Ailment): nivel 32 (= PoB), daño base 4216–6324 de frío (= PoB, datos del juego por nivel), crítico 25.87% (= PoB: 13% base de la skill × 1.99), multiplicador 4.0 (= PoB: 100 + 115 de hechizo + 45 + 40 contra únicos). Lector: mainActiveSkill (skill activa dentro del grupo).
  Pendiente: «gain as extra» (PoB: 29% como fuego, 8% como rayo; yo solo 5% de fuego → buscar fuentes: ¿consumo de infusión de fuego?, ¿condición «shapeshifted» de Electrified Claw?), increased/more de hechizo (Sol Spire 55% more), efectividad contra el enemigo, velocidad de lanzamiento activada.
- 15:25 Comet: daño base final EXACTO a PoB (frío 4216–6324, fuego 1222.6–1834.0, rayo 337.3–505.9). Fuentes encontradas con Tabulate (solo salida): Pyromantic Pact = «4% como fuego extra por cada 100 de maná actual» (datos del juego; 649 de maná → 24%; doble con High Mana, no activado por defecto) + nodo 34419 5%; rayo 8% del nodo Electrified Claw, que dice «while shapeshifted»: PoB lo aplica sin estar transformado [Sin confirmar si es correcto; en mi motor va tras la opción _shapeshift='pob' o cond transformado].
  Siguiente: multiplicadores de impacto (PoB: frío ×16.30, fuego ×13.64, rayo ×13.01 antes del modificador efectivo 1.075/0.846), Sol Spire 55% more, resistencias del enemigo, velocidad de Cast on Elemental Ailment.
- 15:45 Comet: impacto medio 212,048.4 vs PoB 212,048.9 (0.0002%). Rangos por tipo exactos (frío 73,881–110,822; fuego 17,921–26,881; rayo 3,710–5,565).
  · increased: damage + spell + (while shapeshifted si Demon Form está activa: es una transformación) + «with spells that cost life» (si hay spells_cost_life_instead_of_mana o Blood Magic) + elemental (+shapeshifted) + tipo → frío ×8.07, fuego ×6.75, rayo ×6.44 (= PoB).
  · more: Sol Spire 55% final × Demon Form 3% por Demonflame (datos del juego) × stacks de la config (PoB por defecto 10: se lee de <Placeholder>) → 2.015. PoB redondea el more total a 2.02 (observado en salida; opción _redondeo='pob'; el juego probablemente no redondea) [Sin confirmar].
  · enemigo: resistencia 50, penetración (por tipo + base_penetrate_elemental) no baja de 0; Dimensional Weakspot «treat resistances as negated» 15%: PoB lo aplica como resistencia invertida (−50%) → ×1.075 frío/fuego, ×0.8455 rayo (= PoB). «Negated» ¿0 o invertida? [Sin confirmar: el texto del juego dice negated].
  · build.py ahora lee <Placeholder> de la config (valores por defecto de PoB) además de <Input>.
  Siguiente: velocidad de hechizos (cast time × cast speed) y la tasa de disparo de Cast on Elemental Ailment (PoB 0.071/s), luego meter hechizos en comparar_dano.py.
- 16:20 Hechizos v1 (dano.dps_hechizo): supports del grupo (niveles por tipo, more final de hechizo, cast speed final, cooldown con repeticiones de Zarokh's Refrain), velocidad = 1/cast_time × (1+cast speed) × more, y mínimo con la tasa del cooldown (PoB redondea el cooldown a ticks de 33 ms y la tasa a 2 decimales: observado en salida, opción _redondeo='pob').
  · Resistencias del enemigo por maldiciones (grupos con Blasphemy o gema Meta como Demon Magus) y exposición (Frost Bomb, Potent Exposure). Regla de jefes ahora CONFIRMADA con datos del juego (keywords.json): 50% less Curse effect y 50% less Exposure effect en monstruos Unique.
  · Arcane Intensity (3% spell damage por 100 de maná máximo); gain as extra de daño elemental (Cremation).
  · PoB da «crit recently» por hecho en hechizos lanzados a mano y no en los activados (observado, Sin confirmar); Zenith (maná >90%) desactivado por defecto como PoB.
  · Comet Infernalist (compare/…Comet_Infernalist): con el motor +4.6%; quitando la joya del zócalo 11184 (PoB 1_0 no la cuenta: diferencia de versión del árbol, como Lich_98) queda impacto 26,209.8 vs 26,170.6 (+0.15%). Resto: maldición −28 vs −29 de PoB (redondeo, Sin confirmar).
  · comparar_dano.py ahora usa mainActiveSkill e incluye hechizos lanzados a mano: 32 medidas, 4 dentro de ±2% (las Lich Eviscerate). Los demás hechizos (Arc, Spark, Chaos Bolt, Ice Nova, Exsanguinate, Essence Drain) fallan por mecánicas propias (proyectiles, cadenas, DoT, supports aún no leídos). Siguiente: esas mecánicas una a una.
- 17:00 Hechizos v2. Arreglados: errores de armas sin daño (carcaj/escudo/foco ya no cuentan como arma) y de gemas sin datos. Nuevo: niveles por tipo de la skill (Projectile, etc.) y «+N to Level of all <Skill> Skills» (Prism of Belief); cada línea «more» de un objeto multiplica aparte (Mind Goad 74% × 32%); Archmage (4% como rayo por 100 de maná máximo, datos del juego); Sigil of Power (14%/etapa × etapas de config); Pain Attunement (20% more en Low Life tras golpe, texto GGG); Execute III (en Low Life propio); vida reservada incluye Beidat's Will (33%) y supports que reservan espíritu (Clarity II) → Low Life = reserva ≥ 65%.
  · build.py: las opciones <Input> de PoB se leen en cualquier orden de atributos (antes se perdían las booleanas como conditionCritRecently).
  · comparar_dano: 61 medidas, 5 dentro de ±2% (4 Lich Eviscerate + Comet ref_217d66d6 +0.2%).
  · Arc (Lippe): nivel 39 y daño base exactos a PoB (rayo 1051–19979, fuego 745–14163, frío 101–1916). Queda +15%: PoB no aplica Elemental Weakness (solo exposición −19 → resistencia 31) y yo sí (−53); en Comet Infernalist PoB sí la aplica con el mismo grupo. Causa sin encontrar (¿límite de maldiciones o tope de nivel de la maldición?) [Sin confirmar]. Sigil 16% mío vs 15% PoB (nivel de la gema otorgada).
- 17:40 Maldiciones: límite por enemigo = 1 (keywords.json) + Whispers of Doom (keystone_hex_master, PoB lo confirma: EnemyCurseLimit 2) + adicionales. Mi motor elige las maldiciones que más bajan resistencias (como haría el jugador) o la lista de config '_maldiciones'. PoB elige por su prioridad interna: en Lippe (límite 1) pone Temporal Chains y no Elemental Weakness → para comparar uso su elección (MALD_POB en comparar_dano.py). Nota para Pablo: con EW en vez de TC, esa build haría +50% de DPS en mi motor.
  · Increased condicionales nuevos: contra Rare/Unique (objetivo jefe), «while using charm» (si hay charms), «hit vs enemies affected by ailments» (config de PoB con enemigo ignited/chilled…), spell damage por Rage (config multiplierRage), cast speed «if crit recently».
  · Daño «Lucky» (chance_for_extra_damage_roll_with_<tipo>): media = min + (max−min)·(0.5 + p/6) (tirar dos veces y quedarse el mayor, reparto uniforme).
  · Arc Lippe: impacto 1,274,366 vs 1,265,933 (+0.67%), velocidad 2.040 vs 2.036, DPS +0.9%.
- 18:20 Herramientas: oraculo/pob_diag.py (desglose de SALIDA de PoB: base, INC/MORE/gain por fuente, enemigo, maldiciones) y oraculo/mio_diag.py (lo mismo en mi motor) para comparar lado a lado.
  · Maldiciones lanzadas a mano también cuentan (SKYRAY: Elemental Weakness con Cursed Ground + Heightened Curse 25%); redondeo de maldición como PoB (28.5→29, 55.65→56); exposición +5% de Stripped Defences (exposure_you_inflict_lowers_affected_resistance_by_extra_%). SKYRAY: enemigo −97 vs −98 PoB.
  · Gain as extra «with Spells» (anillos). Beidat's Gaze: +1 maná por cada 6 de vida (texto GGG) → Mana en el oráculo 82% → 83.0%, Life 92.4% → 93.3%.
  · Probé aplicar las líneas «Bonded:» de runas siempre: Life y Mana caían al 15% → PoB solo las aplica en casos concretos. Revertido; hay que averiguar la condición real de Bonded [Pendiente].
  · Arc SKYRAY: −50% → −14.2%. Lo que falta: maná (PoB 6674 vs 6069 mío: Eldritch Battery convierte 1475 de ES, que incluye la línea Bonded «8% of Maximum Life Converted to Energy Shield») y joyas de radio («Notable Passive Skills in Radius also grant…», Armageddon Heart: +11% crit damage bonus ×3 notables, +1% maná ×3) [Pendiente: joyas de radio].
  · comparar_dano: 61 medidas, 6 dentro de ±2%.
- 19:00 Joyas de radio (calc.joyas_radio): posiciones x,y del árbol GGG; radio del objeto («Radius: Small», «Upgrades Radius to …»); cuenta notables/pequeños asignados en el radio (sin zócalos, keystones ni ascendencia); «Notable/Small Passive Skills in Radius also grant X» × nº de nodos, con «increased Effect of … in Radius» redondeado hacia abajo por nodo (PoB: 9×1.23→11). Radios: valores de PoE1 (Small 800, Medium 1200, Large 1500) [Sin confirmar en PoE2; el oráculo SKYRAY cuadra: 3 notables a ≤598, el siguiente a 1816]. Evasion 86.5%→87.0%, Armour 93.3%→93.7%.
  · Catalizador también sobre implícitos con el tag (PoB lo hace; anillo Neural 6%→7%): Dex 91.9→92.8%, Fire res 89.2→90.1%, Chaos res 83.9→87.9%, ES 82.1→82.5%.
  · Gem Enthusiast: «if you have at least 10 Red/Blue/Green Support Gems Socketed» contando soportes activos por color (skill_gems.json). Mana 83.0→83.4%. Life 93.3→92.4%: en maa/ref1 y sotsunaku PoB no lo aplica (probable diferencia de versión del árbol) [Sin confirmar].
  · Bonded (fuentes: conquestcapped, metabot/juego): las líneas Bonded de runas e ídolos solo se activan con «Wisdom of the Maji» (ascendencia Shaman) o dentro de un objeto con Fox Idol. Mi motor ya las ignora (no se traducen) → correcto para no-Shaman; pendiente activarlas con esas dos condiciones.
  · Kalandra's Touch: PoB copia también el implícito del anillo opuesto (7%,7%); mi motor copia solo explícitos (como PoE1) [Sin confirmar en PoE2]. SKYRAY: maná 6419 vs 6674 PoB por eso.
- 19:40 Spark (Oracle, val/x_BABYROSHAN_COM.xml): −54% → −0.2% (DPS 83,374 vs 83,502; impacto 22,057 = PoB). Nuevo:
  · Inevitable Critical Hits (Forced Outcome; keywords.json: se repite la tirada hasta criticar, −50% de Critical Damage Bonus por repetición). Mi motor usa la esperanza exacta p/(1−0.5·(1−p)) (Spark: 0.408); PoB aplica −65% fijo (0.35). Para comparar: opción _inevitable='pob'. DIFERENCIA DOCUMENTADA: creo que mi cálculo es el correcto del juego [Sin confirmar].
  · Gain de un tipo a otro (Esh's Radiance: 40% del rayo como caos), «random element» (1/3 a cada elemento, como PoB), «Extra Damage of all Elements».
  · Arcane Surge (keywords: 15% cast speed) × efecto; PoB solo lo da activo con fuentes «on crit» (observado); spell damage «while you have Arcane Surge».
  · Increased por tipo de skill: projectile_damage (Projectile), area_damage (Area). Pure Power: +10% more al daño MÁXIMO de rayo. Cast speed de supports (Rapid Casting II) y «cannot crit» (Controlled Destruction). Velocidad +x% «with Lightning Skills».
  · comparar_dano: 61 medidas, 7 dentro de ±2% (Spark nuevo). Arc SKYRAY −3.6% (Kalandra/implícito). Ice Nova −56%: faltan Pinnacle of Power (15% more por carga de poder), condicionales por ailments del enemigo (Stormbreaker ×2), «vs chilled» de Ice Nova.
- 20:10 Ice Nova (Stormweaver, video/storm.xml): −56% → +2.1% (resto: maná 2316 vs 2271 de PoB).
  · Pinnacle of Power (datos del juego: X% more elemental por carga de poder consumida) × cargas máximas (3 base en characters.json + «+1 Maximum Power Charges») × 1.25 con Heightened Charges (25% de doblar el efecto). PoB usa 3 cargas (no cuenta Overflowing Power: diferencia de árbol) → para comparar se usa el máximo de PoB (PowerChargesMax de su salida).
  · Stats propios de la skill con calidad: Ice Nova «more vs Chilled» (calidad 20 → 20%). CORREGIDO un fallo: la calidad se sumaba una vez por cada stat set de la skill (Ice Nova tiene 3 → 60%); ahora una vez por skill.
  · Stormbreaker: daño por cada ailment elemental del enemigo (config de PoB: chilled + ignited = 2); Roil (spell area damage); Arcane Surge por stat fijo (Constant Gale); cast speed de skills de frío.
  · comparar_dano: 61 medidas, 7 dentro de ±2% (Ice Nova justo fuera: +2.1%).
- 20:40 Chaos Bolt (Lich, val/x_嘉哥的三角是只小阿比.xml): −55% → −1.0%.
  · Unholy Might (keywords.json: 30% de todo el daño como caos extra), activo con «grant Unholy Might to self while not on Low Mana» (Necromantic Conduit).
  · Gain «all damage as X» desde supports (Extraction 35% como caos).
  · Resistencia al caos del enemigo: maldiciones de caos (Despair), «enemies you Curse have −X% chaos res» (Void), config enemyChaosResist. Blasphemy reduce el efecto de sus maldiciones (support_blasphemy_curse_effect_+%_final) → Despair −21 = PoB.
  · Cast speed en Low Life (Final Barrage).
  · comparar_dano: 61 medidas, 8 dentro de ±2%.
- 21:10 Exsanguinate (Blood Mage): −29/−45% → Exsang_88 +0.0%, CON_TU_EQUIPO +0.3%, kaid −2.5%. PoB: TotalDPS = solo golpe (el DoT va aparte en CombinedDPS) → mi DPS de hechizo sigue siendo solo golpe; DoT pendiente.
  · Gemas renombradas (p. ej. «Brutality III» = skill SupportBrutalityPlayerThree): alias nombre→skill id al leer la build (gemas.alias). Antes esos supports no daban nada.
  · More de supports por tipo: físico (Brutality), «more maximum physical» (Heft), −50% elemental (Brutality I/II).
  · «with Spells that cost Life»: Exsanguinate cuesta % de vida (skills.json: costs LifePercent 5). Mi motor lo cuenta (cuesta vida); PoB solo cuenta coste de vida plano → opción _coste_vida='pob' para comparar [Sin confirmar cuál es la regla del juego].
  · Pendiente: mitigación por armadura del enemigo en golpes físicos (PoB 0.983 en kaid: enemyArmour 8063 − Vulnerability).
  · comparar_dano: 61 medidas, 11 dentro de ±2%.
- 21:30 Armadura del enemigo en golpes físicos de hechizo: DR = A / (A + 10·daño del golpe) (fórmula PoE2 publicada por mobalytics/vulkk; keywords.json: «proporcional al daño, más eficaz contra golpes pequeños»). A = enemyArmour de la config − reducción de maldiciones (Vulnerability: base_skill_buff_total_armour_-_to_grant × efecto × 50% en Unique × Blasphemy). Se evalúa con el golpe físico medio (con crítico).
  · Exsanguinate CON_TU_EQUIPO +0.3% → +0.0%; Exsang_88 +0.0%; kaid −3.8% (armadura 1.3% mía vs 1.7% PoB; y PoB suma +20% spell damage del arma Screamcatcher que no aparece en el texto del objeto [Pendiente]). Lich Eviscerate sin cambios.
  · comparar_dano: 61 medidas, 11 dentro de ±2%.
- 21:50 Essence Drain (Lich): +45% → +0.0% / −0.4%. La causa era Low Life: calculaba 66% de vida reservada (Archmage 100 de espíritu × Atziri 0.66%) y PoB 60.01%: falta la eficiencia de reserva (reservation_efficiency_+%_of_non_minion_skills 10 → 100/1.1 = 91 de espíritu, redondeo hacia arriba). Con 60% no hay Low Life y Execute III no aplica.
  · PoB: el TotalDPS de Essence Drain es solo el golpe; su DoT de caos (skills.json: EssenceDrainDotPlayer, base_chaos_damage_to_deal_per_minute 27288 a nivel 20 = 454.8/s, 4 s, los modificadores de spell aplican al DoT) no entra en TotalDPS ni en CombinedDPS de esta salida → el DoT lo tendré que validar por otra vía [Pendiente].
  · comparar_dano: 61 medidas, 13 dentro de ±2%.
- 22:10 Ice Shot (Acolyte of Chayula, 22 de las 61 medidas): análisis con pob_diag (ahora también lee el desglose MainHand de ataques). Cadena en PoB (monk/mazz.xml):
  · Físico del arco 238–347 + añadido 20–38, × 4.75 (multiplicador de daño base del ataque) → 80% a frío (skills.json IceShotPlayer: active_skill_base_physical_damage_%_to_convert_to_cold 80).
  · Gain as extra total 179% (Into the Breach 150% como caos + Heart of the Well 12% caos y 12% frío + nodo 32683 5% frío), y el caos ganado acaba como frío (hay una conversión caos→frío; fuente por localizar) → frío 4041–7704.
  · Into the Breach: breach_flame_chaos_addition_% 7 por llama (skills.json); PoB usa 150% → nº de llamas de su config [Pendiente].
  · DPS = golpe medio 95,402 × 2.33 ataques/s × 2.1 («DPS multiplier for this skill»: 2 proyectiles + ¿Surpassing 50%? [Pendiente]); Ignite 1,688/s aparte.
  · Mi motor: 23,233 (−95%): faltan el multiplicador de daño base del ataque, la conversión de la skill, el gain de Into the Breach, la conversión caos→frío y el multiplicador de proyectiles.
- 22:50 Ataques genéricos (dano.golpe/escalar/velocidad/dps; Eviscerate conserva su modelo validado). Ice Shot monk/mazz.xml: −95% → −2.0% (437k/457k vs 466,697).
  · golpe: daño base exacto a PoB (arma + añadido × damage_multiplier de la skill, 475% a nivel 25; nivel con +Attack/+Projectile/etc.); conversión propia de la skill (80% físico→frío) aplicada SOLO al físico (antes convertía todo); Into the Breach: llamas moradas 7%/carga (keywords) × (1+efecto de Remnants), hacia abajo por carga, × 10 cargas → 150% = PoB; Embitter: todo el gain pasa a frío.
  · escalar: projectile/bow/area damage por tipo, daño por ailment del enemigo, heraldos («while affected by a Herald», Herald of Ice +frío), «elemental damage with attacks», supports (Elemental Armament +25% elemental, Execute en Low Life, físico), penetración (Ice Shot: 33 de frío), maldiciones/exposición (enemigo_elemental), «Enemies take X% increased Damage per Elemental Ailment» (Yoke of Suffering, línea partida en dos), armadura en el físico.
  · velocidad: attack_speed_multiplier de la skill (Ice Shot −10%), supports de velocidad (Rapid Attacks II), carcaj/foco ya no son «locales» (sus mods son globales: +10% attack speed del carcaj) → 2.327 vs 2.329.
  · Barrage: repeticiones (2 + 1 por frenesí) × (1 − 45% de less con calidad 20) → ×2.1 = PoB.
  · Resto Ice Shot: −15% a −80% (niveles bajos, otras configuraciones); Lich Eviscerate intactas. comparar_dano: 13 dentro de ±2%.
- 23:20 Ice Shot (22 builds): de −40…−80% a −2…−12% casi todas (mazz −2.0, trapik −4.6, limbo −4.7, tolomea −9.6, antenora/caina/giudecca −12); quedan raras las de nivel bajo (monk_nv50/65 −42%) y tree_68/88 (+48%/+14%).
  · «+N to Level of all <Skill> Skills» (Prism of Belief) también en ataques; Low Life por config de PoB (conditionLowLife); supports «…_damage_+%_final» genéricos (Deliberation 20%); Ballistics (la velocidad de proyectil aumenta también el daño del proyectil); Freezing Mark (30% como frío extra); gain «with Attacks» del carcaj; velocidad «while not on Low Mana» y «if Hit Recently»; carcaj Asphyxia's Wrath: el enemigo con Chill recibe + daño igual a la magnitud del Chill (PoB usa 50) [Sin confirmar].
  · Herramienta: oraculo/mio_diag_ataque.py (desglose de mi motor para ataques).
  · comparar_dano: 61 medidas, 13 dentro de ±2% (ninguna Ice Shot entra aún; mazz en −2.0%).
- 23:35 Ballistics: PoB suma dos veces los modificadores de velocidad de proyectil convertidos en daño (INC Damage: support +40, nodos 8/15/8 aparecen dos veces). Opción _ballistics='pob' para comparar; por defecto mi motor los suma una vez (lo que dice el texto del juego) [¿fallo de PoB? Sin confirmar].
  · Con ello 9 Ice Shot quedan EXACTAS (tolomea, giudecca, antenora, caina, gr_ice, rl_ice: ±0.0%).
  · comparar_dano: 61 medidas, 22 dentro de ±2% (antes 13).
  · Quedan Ice Shot: limbo/limbo_cadiro/trapik −4.6…−4.8%, mazz −2.0%, ResurrectEndlessFlame −10%, hitandrun −29% (velocidad 2.23 vs 3.13), tree_68 +48%, tree_88 +14%, nv50/65 −40%.
- 23:55 CORRECCIÓN de la nota de las 23:35: NO era un fallo de PoB. La «duplicación» venía de dos fuentes distintas: el nodo Feathered Fletching («Increases and Reductions to Projectile Speed also apply to Damage with Bows», arrow_speed_additive_modifiers_also_apply_to_bow_damage) y el support Ballistics. Implementadas las dos por separado; quitada la opción _ballistics.
  · 17 Ice Shot dentro de ±0.4% (mazz +0.1, trapik −0.1, limbo +0.1, limbo_cadiro −0.1, ResurrectEndlessFlame +0.4, tolomea/giudecca/antenora/caina/gr_ice/rl_ice ±0.0).
  · comparar_dano: 61 medidas, 29 dentro de ±2% (antes 22).
  · Quedan Ice Shot: hitandrun −29% (velocidad), tree_68 +48%, tree_88 +14%, nv50/65 −40%.
- 00:20 (03/01) Hit and Run: more de velocidad de skill de supports (support_mobile_assault_skill_speed_+%_final 40%) → hitandrun +0.0%.
  · Joyas: solo cuentan si su zócalo está asignado en el árbol, o si es un zócalo especial sin conexiones que da un objeto (Sinister Jewel Sockets, Zarokh's Gift) → tree_68 +48%→+0.0%, tree_88 +14%→−0.0% (eran árboles de progresión con joyas en zócalos sin asignar). Core sin pérdidas.
  · Arreglo: el foco vuelve a tener defensas locales (solo el carcaj tiene mods globales); había bajado Mana/ES al haberlo incluido.
  · comparar_dano: 61 medidas, 32 dentro de ±2%. Ice Shot: 20 de 22 exactas; quedan monk_nv50/65 (−40%).
- 00:45 Lectura de objetos: los únicos sin línea «Implicits:» (p. ej. Slivertongue en monk_nv50) perdían todas sus líneas; ahora se leen. Core sin cambios.
  · Probabilidad de impactar en ataques: hit = A·1.25·100/(A + E·0.3), entre 5% y 100% (fórmula publicada por mobalytics; poe2wiki). A = base por nivel + 6 por Destreza (keywords.json: «+6 to Accuracy Rating per 1 Dexterity») + planos, × increased (incl. bow accuracy). Base por nivel: PoB usa 294 a nivel 50 (= 6·(nivel−1)); poe2db dice 3 por nivel → [Sin confirmar]. Evasión del enemigo: config enemyEvasion (1175).
  · monk_nv50 +39.9%→+1.9%, nv65 +31%→+2.1% (PoB: 73% de impacto). Arreglo: Barrage ahora multiplica (antes sobrescribía el multiplicador).
  · comparar_dano: 61 medidas, 33 dentro de ±2%.
- 01:10 Sword Slash (Ritualist, rit/gao.xml): −42% → +32%. Añadido a ataques genéricos: «while moving» (config conditionMoving), contra enemigos Bleeding (config), «per 5 of your lowest Attribute» (Jack of all Trades), attack area damage, resistencia al caos del enemigo por maldiciones (Despair); el cetro ya no cuenta como arma de ataque.
  · Diferencias que quedan (documentadas): PoB no aplica el attack_speed_multiplier +30 de la skill (skills.json MeleeSwordSwordPlayer) — en Ice Shot sí aplica el −10 → probable otro stat set elegido por PoB [Pendiente]; PoB no cuenta 36% attack damage y 55% chaos de nodos (diferencia de árbol); Mageblood +104% crit chance (efecto de frasco permanente) [Pendiente].
  · comparar_dano: 61 medidas, 33 dentro de ±2%.
- 01:30 DESCUBRIMIENTO: los «factores de doble arma» sin confirmar (Sword Slash ×1.30, Eviscerate ×1.40) eran en realidad el attack_speed_multiplier propio de cada skill (skills.json: MeleeSwordSwordPlayer +30, EvisceratePlayer +40; Ice Shot −10). Quitados DUAL_MORE/DUAL_EVISC; la velocidad usa el multiplicador de la skill en todos los ataques. Las 4 Lich Eviscerate siguen exactas. Se cierra la duda del doble arma: no hay bonus inherente (coincide con keywords.json y poe2wiki).
  · Blood Mage Eviscerate: −64/−60% → −50/−44/−35%. Falta: daño físico añadido «% of Life Cost» (casco: 20% del coste de vida como físico añadido; PoB 98–114 de añadido), Heavy Swing (−10% velocidad, +35% físico), Close Combat 18%, Rage 48% (efecto de Rage), rampa de 35% por golpe; Master at Arms (+40%, velocidad 10.7 vs 1.96: PoB no usa el modelo de flickers) [Pendiente].
- 01:55 Eviscerate no-Lich: dps_eviscerate usa ahora los increased genéricos de escalar (tipos de skill, condicionales de config, armadura…) sin tocar su modelo de supports (cond _sin_sup); Heavy Swing (+35% físico en el golpe, −10% velocidad vía velocidad()). Lich intactas.
  · yharnam −50%→−40%, out1 −35%→−24%, out2/3 −44%→−37%. Queda el físico añadido «20% del coste de vida» (casco): PoB LifeCost 408 con Eviscerate nivel 24 (skills.json: coste 114 de maná; Sanguimancy = coste de vida igual al de maná; supports ×1.2×1.15×1.2; eficiencia 20%) → mi cálculo da 157, falta un ×2.6 que no localizo [Pendiente]. Con eso yharnam quedaría ≈ −4%.
  · Master at Arms Eviscerate +59% (PoB velocidad 1.96: no usa flickers) [Pendiente].
- 02:15 Coste de skills (dano.coste_skill): coste base por nivel (skills.json) × cost_multiplier de cada support (por nivel; Perpetual Charge 130% está en per_level, no en static) / (1 + base_skill_cost_efficiency). Sanguimancy (texto GGG: «Skills gain a Base Life Cost equal to Base Mana Cost») + Blood Magic del casco Blood Price (keywords: el coste de maná pasa a vida) → yharnam: 114 × 2.1528 × 2 / 1.2 = 409 (PoB 408).
  · «Attacks gain added Physical damage equal to X% of their Life Cost» → físico añadido 81.8.
  · Blood Mage Eviscerate: yharnam −40%→−18%, out2/3 −37%→−5.4%, out1 −24%→+15.8% (velocidad 8.79 vs 5.65: nº de cargas de frenesí distinto) [Pendiente].
- 02:40 Config del enemigo de PoB: enemyIsBoss «None» = monstruo normal → sin el 50% less de maldición/exposición y resistencias elementales base 0 (si la build no fija enemy<Tipo>Resist); res_enemigo() lee enemyFireResist etc. de la config. overrideFrenzyCharges (cargas fijadas) en Eviscerate. Gain de supports (Brutality: X% de todo el daño como físico extra) y Brutality −50% elemental en Eviscerate.
  · Blood Mage Eviscerate: out1 +15.8%→−9.2% (velocidad exacta 5.640/5.654), out2/3 −5.4%→−9.8% (velocidad exacta), yharnam −18.1%. Lich intactas.
- 03:00 Increased cuerpo a cuerpo: melee_damage (skills Melee) y «Melee Damage with Hits on targets within 2 metres» (config enemyDistance 20 = 2 m, valor por defecto de PoB); attack_area_damage no se aplica a Strikes (PoB no lo cuenta en Eviscerate) [observado].
  · Blood Mage Eviscerate: out1 −1.3%, out2/3 −0.5% → dentro. yharnam −21.6% (config distinta) [Pendiente]. Lich intactas.
  · comparar_dano: 61 medidas, 36 dentro de ±2%.
- 03:20 Más condicionales de ataque (PoB «modo efectivo»): «if you've dealt a Critical Hit in the past 8 seconds» (con conditionCritRecently), «if you've used a Life Flask / a Flask in the past 8 seconds» (daño y velocidad; PoB los da por usados), daño por tipo de arma (Sword/Axe/Mace/Claw/Dagger/Spear/Flail/Staff/Crossbow), gain entre tipos en ataques (físico → caos de nodos).
  · yharnam −21.6%→−2.3% (velocidad 10.152/10.167). Lich e Ice Shot intactas. comparar_dano: 36 dentro de ±2% (yharnam justo fuera).
- 03:40 Eviscerate sin cargas: si la config de PoB no activa useFrenzyCharges, Eviscerate no consume cargas → 1 golpe, sin rampa ni velocidad de flickers (PoB: FrenzyCharges 0 en maa/ref1.xml). Las Lich y Blood Mage sí lo activan (sin cambios).
  · maa/ref1.xml +99% → −64.8%: esta build tiene diferencia de árbol con PoB (PoB solo cuenta 32% de velocidad de ataque frente a 46% de nodos + 17% de doble arma; ya fallaba en Str/Dex del oráculo) → la aparto como build con árbol distinto [no comparable hasta resolver la versión del árbol].
- 03:50 Flameblast (Lich, lich/ref.xml +11%) analizado, sin implementar aún: hechizo canalizado por etapas (skills.json: «75% more damage per Stage», máximo 10 etapas, cast 250 ms). PoB: velocidad de canalización 4.00 × 2.04 × 1.20 (more propio) = 9.8/s; golpe medio 62,551 con 1 etapa de more (+75%); TotalDPS 127,655 = golpe × 2.04 liberaciones/s. Además: conversión 100% fuego→caos (Lich), Unholy Might 90% (efecto aumentado), Deadly Ignites III −40%, crítico con Critical Weakness (+10 plano). Modelo de canalización [Pendiente].
- 04:05 Skill id desde el XML (dano.skill_de): se usa el skillId de la gema si existe en los datos del juego; antes se buscaba por nombre y «Sword Slash» del ataque por defecto del arma (Melee1HSwordPlayer) se confundía con la gema Sword Slash (MeleeSwordSwordPlayer, attack_speed_multiplier +30). Sword Slash gao +26% → +3.2% (velocidad 1.841/1.899).
  · Pendientes grandes (−85…−98%): Charged Slash, Rampage, Explosive Spear, Infernal Step, Molten Shower; Engulf in Darkness −26%; Living Bomb −17%; Comet de Blood Mage −77% y de Assassin −97%; Oil Grenade +351%.
  · comparar_dano: 61 medidas, 36 dentro de ±2%.

## 2027-01-02 · Charged Slash −87% → −1.4% (37/61 dentro de ±2%)
- Pasivos de set de armas (PoE2): los nodos de `<WeaponSetN>` del set inactivo ya no cuentan. Stats base mejoran: Str 92.8→97.3%, Dex 93.3→96.9%, Int 84.3→97.3%, Life 92.4→93.7%, Mana 83.4→96.4%.
- «Extra Damage of all Elements» (non_skill_base_all_damage_%_to_gain_as_cold_fire_lightning) ahora en ataques.
- Área de ataque solo si la skill tiene `is_area_damage` (skills.json). Rodeado, mató reciente, 2H y 2H melee en genéricos.
- Velocidad: attack_speed while surrounded; velocidad final propia de la skill (supplementary_stat_container_attack_speed_+%_final).
- Rakiata's Flow: «treat resistances as negated» = PoB invierte la resistencia [Sin confirmar en juego].
- Marcas: Sniper's Mark suma multiplicador de crítico (stat del enemigo, sin reducción por rareza [Sin confirmar]); 2H melee crit multiplier.
- Atalui's Bloodletting: coste en vida + gain físico 2% por 20 de coste de vida (tope 40).
- maa/ref1 empeora a −47% (la velocidad ya cuadra 1.968/1.961; el hueco de daño es otro). Pendiente.

## 2027-01-02 (2) · Rampage −85% → −0.2%; Chaos Bolt −6.6% → +0.1% (39/61 dentro de ±2%)
- Titan Hulking Form: «increased effect of Small Passive Skills» se aplica a nodos pequeños (no notables, keystones, ascendencia, zócalos, maestrías, atributos genéricos ni nodos de misión isFree), redondeo hacia abajo (PoB 25→37). Con atributos incluidos Str salía 252 vs 217: excluidos.
- Conversión de equipo: «Bear Skills Convert 70% of Physical to Fire» y conversión global.
- «Enemies in your Presence have Exposure» (−30 por defecto, con reducción por rareza), penetración mientras transformado, daño mientras transformado, «Every Rage grants 1% increased Fire Damage».
- Close Combat en ataques genéricos (30→18, igual que PoB).
- Tectonic Slams: 1 réplica con 35% less → ×1.65 en DPS; PoB no muestra el −15% de velocidad en «Speed» pero el DPS total cuadra con él.
- Precisión: −30% mientras rodeado (Frantic Fighter); War Banner da +50% de precisión.
- Chaos Bolt: «40% increased Damage with Hits against Ignited Enemies» (Fulmination vía Megalomaniac): PoB lo cuenta si la skill hace daño de fuego [observado, Sin confirmar].

## 2027-01-02 (3) · Explosive Spear −95% → +0.5% (41/62 dentro de ±2%)
- Set de armas: si la skill principal no puede usarse con el set activo (weapon_restrictions de skills.json), se usa el otro set (PoB lo hace). Los pasivos del set se quitan después de elegir.
- «+N to Level of all Dexterity/Strength/Intelligence Skill Gems»: por color de gema (skill_gems.json), en ataques y hechizos.
- Gemling «Advanced Thaumaturgy»: calidad alternativa. RePoE no trae estos datos; se exportan a `datos/alt_quality.json` desde las tablas de datos del juego que incluye PoB (Data/Skills, campo altQualityStats). Son datos del juego, no lógica. Explosive Spear +1.5% fuego por calidad; Herald of Ash +1% daño de fuego por calidad.
- Bloqueo del escudo (base × increased local × increased global, tope 50) y «Gain 1% of damage as Fire per 1% Chance to Block» (Chernobog's Pillar).
- Mageblood: «Legacy of X» desde keywords.json del juego; el efecto por duplicado sube TODOS los legados (PoB: Diamond 75→104 con un Jade repetido).
- Velocidad: «if rare or unique enemy nearby» con la config de PoB.
- Ignite: si la skill hace fuego, PoB cuenta «vs Ignited / Burning / affected by Ailments» [observado, Sin confirmar].
- Withered: el juego dice «Damage Over Time Taken»; PoB lo aplica a golpes elementales/caos (no físico). Solo con la opción `_wither_golpes='pob'` del comparador; el motor por defecto sigue al juego.
- gao (+33%): sus nodos «Critical Damage» (4157, 55088) dan +30% en mi árbol GGG 1.0.1 y PoB no los cuenta: diferencia de versión de árbol.
- Stats base: Str 97.8%, Dex 97.3%, Int 97.3%, Mana 96.4%, Spirit 97.3%.

## 2027-01-02 (4) · Infernal Step −97% → +1.8% (42/62 dentro de ±2%)
- Ranuras «Weapon N Set 3» (tercer set de armas) y «Weapon 1 Jewel Socket N» (joya engastada en el arma: stats globales si el set de su arma está activo).
- Infernal Step (datos del juego): golpes = 2 + 3 por Sacrificial Flame; las repeticiones van a +113% de velocidad final → factor N/(1+(N−1)/2.13) = 1.93 con 3 llamas; daño +15% final por llama. Llamas: máximo 3 (keywords.json), PoB usa el máximo. Oro's Sacrifice: +12% de fuego por llama.
- «Hits ignore enemy Fire Resistance» (Greater Molten Affinity).
- Concentrated Area (+30% more de área) en ataques.
- Auras y estandartes: × (1 + increased Aura Magnitudes [+ Banner Aura Magnitudes]) × finales de supports (Enduring Legacy −50%). Transience da velocidad de skill. Elemental Conflux: 1/3 de su more a cada elemento (como PoB).
- Joyas con «increased Effect of Notable/Small Passive Skills in Radius»: ahora también aumentan los stats de esos nodos (PoB: Knight of Izaro 15→18).
- Velocidad por tipo de arma (sword_attack_speed_+%, etc.).
- PoB cuenta dos veces los nodos de Banner Aura Magnitudes (mod del jugador sin el aumento de la joya + mod de la skill): War Banner 25 → 77 en vez de 63. El motor usa una vez; opción `_banner_doble='pob'` solo en el comparador [observado, Sin confirmar en juego].

## 2027-01-02 (5) · Comet Blood Mage −74% → −1.7%; Comet Assassin −97% → −1.2% (44/62 dentro de ±2%)
- Gemas corruptas: «+N to Level of all Corrupted Skill Gems» (el XML marca corrupted="true").
- Hechizos con Atalui's Bloodletting: cuestan vida → «more Spell Damage with Spells that cost Life» (Abyss) y gain físico 2%/20 de coste (tope 40).
- Concentrated Area en hechizos. «Spells have a Base Critical Hit Chance of 15%» (Sunder the Flesh).
- Invocaciones (Spellslinger): «Invocated Spells deal X% increased Damage», «Triggered Spells…», y PoB sí da «crit recently».
- Spirit: «Spell Damage per 10 Spirit», «Cast Speed per 20 Spirit»; ranuras de charm = cinturón + «+N Charm Slot» (objetos y árbol) → Prospero's Coin «+Spirit por ranura vacía»; Grand Spectrum «2% increased Spirit per socketed Grand Spectrum» (valor × nº de joyas, por joya). Spirit 98.2% de builds.
- Reaper's Touch (Assassin): 15% more contra raros y únicos.
- «X to Y Added Attack Fire Damage per 25 Strength» (Brutus' Lead Sprinkler).
- Molten Shower (wev −48%): PoB usa el daño base del arma sin sus mods locales y 100% de conversión (mis datos dan 80%); parece diferencia de versión/único. Pendiente.

## 2027-01-02 (6) · Engulf/Grasp −13% → −0.3%; Leap Slam −24% → +5.8% (45/62 dentro de ±2%)
- «Attacks with this Weapon have Added Cold Damage equal to X% to Y% of maximum Mana» (local del arma).
- Leap Slam: skill_added_attack_time_by_distance_ms (+500 ms al tiempo de ataque; PoB base 0.67 con arma de 1.0).
- Crown of Eyes: «Increases and Reductions to Spell damage also apply to Attacks» (spell damage, por maná, con arma marcial).
- Crítico en ataques: «Critical Damage Bonus vs Unique», «with Daggers», «+1% per X Accuracy Rating».
- «increased Damage with Hits against Unique enemies» si el objetivo es jefe (config por defecto).
- Diferencias de versión de datos con PoB (no se copian): Runemastered Aberrant Sledge (mis datos 138–288 físico, PoB usa 68–141); Tasalio's Charge (PoB −20% de velocidad de skill que mis datos no tienen) → Shadow-Assassin pasa a +21% solo por velocidad. Leap Slam: PoB cuenta a la vez «on Full Life» y «on Low Life» (Killer Instinct).

## 2027-01-02 (7) · Living Bomb −8.7% → 0.0% (45/62 dentro de ±2%; p3112b entra, Lippe sale)
- «increased Damage against Enemies affected by Ailments» (status ailments) cuando la skill puede prender o la config marca ailments; en hechizos también «Hits vs enemies affected by Ailments».
- Lippe (Arc) pasa de +0.9% a +4.8%: la config marca al enemigo con Ignite y tiene Wasting por Megalomaniac (+30%); PoB no lo cuenta (su Megalomaniac/árbol difiere). El motor sigue al juego.
- maa/ref1 (−20%): el daño base coincide y el increased también (PoB 361, yo 371), pero PoB hace que el golpe máximo sea ×1.3 sin fuente visible en sus listas (no es Pit Fighter: esa opción da Blood of the Arena, sin daño). Queda como diferencia de árbol de Master at Arms. Pendiente.
- Comet Infernalist (+4.5%): la joya del zócalo especial 11184 (Zarokh's Gift) que PoB no cuenta (diferencia de árbol ya conocida).

## 2027-01-02 (8) · Flameblast +20% → +12% (diferencia de árbol) · 45/62
- Modelo de etapas (datos del juego: cast_time 0.25 s por etapa, +75% final por etapa, máx. 10, animación final 0.6 s): por defecto el motor calcula canalizar N etapas (config `_etapas_n`, por defecto 10) y soltar → DPS = golpe×(1+0.75N)/(N/vel + 0.6) [Sin confirmar en juego].
- PoB usa otro modelo: suelta al tiempo mínimo de canalización (base_minimum_channel_time 0.49 s) con 1 etapa (HitSpeed 2.04, MORE 75). Opción `_etapas='pob'` solo en el comparador.
- Calidad de Flameblast: +1% more cast speed por calidad.
- Blackflame Covenant: hechizos de fuego convierten 100% fuego → caos (antes de los gains).
- Unholy Might: magnitud +X% por 100 de maná (Blackened Heart; PoB 30→90).
- Searing Flame: −40% final al daño de golpe (ataques y hechizos).
- Crítico: «+X% to Fire Spell Critical Hit Chance» se suma a la base; Critical Weakness de Malice +1% total por stack (PoB usa 10).
- Lo que queda (+12%): lich/ref es build con diferencia de árbol (Event Horizon y Spaghettification: PoB no los cuenta; Str/Dex/Int también fallan en esta build).

## 2027-01-02 (9) · 47/63 dentro de ±2% (nueva medida de DoT)
- Armadura del enemigo en ataques: se evalúa con el golpe FINAL (después de los more que se aplican fuera de escalar: War Banner, Eviscerate, Heavy Swing). Eviscerate Blood Mage ×3 pasan a −0.1%, yharnam de −2.3% a +0.7%.
- DoT propio de skills (`dano.dps_dot`): stat set con base_X_damage_to_deal_per_minute (datos del juego), increased y more del hechizo (spell_damage_modifiers_apply_to_skill_dot), resistencia efectiva sin penetración, Withered = +5% daño en el tiempo recibido por stack (keywords.json). Essence Drain Lich_98: 164 922 vs PoB 164 902 (+0.0%). El comparador mide el DoT cuando PoB lo muestra.
- kaid (−3.8%): PoB da a Screamcatcher «50% increased Spell Damage» (mis datos del objeto: runa 30%); versión del único. SKYRAY: Kalandra's Touch copia también el implícito en PoB [Sin confirmar en juego].
- Ignite (pendiente, estudio empezado): juego (keywords.json) = 20% del daño de fuego del golpe por segundo, no le afectan modificadores de daño, sí la mitigación sin penetración. PoB usa «tirada media del más fuerte» (P−(N−1)/2)/(P+1) con P = hits durante la duración / máx. stacks; magnitud = (1+ignite+ailment magnitude)×finales; ritmo = 1+faster burn. Queda un factor 1.17 sin explicar en Explosive Spear; 47 builds con IgniteDPS en el oráculo para validarlo.

## 2027-01-02 (10) · Ignite, primera versión (golpes 47/63; Ignite 2/33 dentro de ±2%)
- `dano.ignite` (se devuelve en dps() y dps_hechizo() como r['ignite']): 20% por segundo del daño de fuego del golpe antes de la mitigación (keywords.json); un solo Ignite activo, el más fuerte: P = golpes en la duración/máx. stacks, tirada media (P−(N−1)/2)/(P+1), parte de Ignites por crítico 1−(1−c)^P (c = crítico × acierto). Magnitud = (1 + increased Ignite/Ailment Magnitude) × finales de supports (Scouring/Searing Flame). Ritmo = 1 + faster burn + damaging ailments faster. Duración 5 s × duración / ritmo; Temporal Chains la alarga. Mitigación: resistencia base − maldiciones/exposición, sin penetración ni inversión; Withered y «Enemies take increased Damage». Blackflame (anillo): Ignite de caos.
- Validado: Explosive Spear −0.3% (el factor 1.17 era el peso de crítico 1−(1−c)^P), Ice Shot mazz +1.2%, SKYRAY −2.7%.
- Falta (siguiente): probabilidad de Ignite por golpe (Flammability vs umbral de ailments del enemigo; PoB: 24% en Ice Shot, 67% en Charged Slash, umbral 71 303) y duraciones reducidas; el grupo de Ice Shot sale +28–42% por eso (P demasiado alto). Builds con Ignite casi nulo (Spark, Oil Grenade, Falling Thunder) salen inflados por lo mismo.

## 2027-01-02 (11) · Ignite 20/33 dentro de ±2% (golpes 47/63)
- Probabilidad de Ignite (poe2wiki/keywords.json): cada golpe de fuego deja Flammability = 1% por cada 5% del umbral de ailments del enemigo hecho como fuego (× increased Flammability Magnitude); cada instancia dura 8 s y se suman hasta 100%. Modelo estacionario: prob = min(1, p_golpe × golpes en 8 s), con el daño medio de fuego con crítico. Cuadra con PoB sin ajustar nada: Charged Slash 67% (yo 67.1%), Ice Shot 24.2% (yo 24.1%, con «golpes por uso» 2.1).
- Umbral de ailments del enemigo: 71 303 a nivel 82 (salida de PoB); en los datos del juego no encuentro de dónde sale (default_monster_stats: vida 32 956 a nivel 82; ×2.16 no es un multiplicador conocido). Config `_umbral_ailments`. [Sin confirmar]
- Duración: también «Ignite, Shock and Chill duration» (Yoke of Suffering −39%).
- Fuentes: https://poe2wiki.net/wiki/Ignite , https://poe2db.tw/Flammability , https://mobalytics.gg/poe-2/guides/ignite
- Fuera aún: Leap Slam +9.6%, Living Bomb −40%, Infernal Step −20%, Lippe −19%, Spark −56%, Comet (ref, Infernalist), Flameblast, Ice Nova y builds de Ignite casi nulo (Oil Grenade, Falling Thunder).

## 2027-01-02 (12) · Ignite 20/33 (reparto mejor: Lippe −19→+5.6, Infernal Step −20→+5.2, Falling Thunder dentro)
- Magnitud propia de la skill (active_skill_ignite_effect_+%_final, p. ej. Living Bomb +30%); Explosive Spear la tiene solo para su Ignite «falso» y no se aplica (igual que PoB).
- «Damaging Ailments from Critical Hits have X% increased Magnitude»: el juego lo limita a los Ignites de crítico; PoB lo suma a todos (opción `_ailment_crit_global='pob'` solo en el comparador).
- P < 1 (golpes raros respecto a la duración): tirada media 50%, parte de crítico = c, y el Ignite solo está activo una fracción P del tiempo. Con cooldown, el ritmo de golpes es el del cooldown.
- Sacred Flame: el Ignite usa la resistencia elemental más baja del enemigo. Infernal Step: su more por llama sí sube el golpe que causa el Ignite.
- Siguen fuera: Living Bomb −22% (PoB suma el frío y rayo ganados del fuego al daño que causa el Ignite), Leap Slam +9.6% (viene del golpe), Comet ref +13.6%, Comet Infernalist −59%, Spark −68%, Ice Nova, Flameblast, Oil Grenade.

## 2027-01-02 (13) · Ignite 20/33, golpes 47/63
- Con cooldown, PoB acumula Flammability al ritmo de lanzamiento (no al del cooldown) y usa el cooldown para el solapamiento de Ignites; el motor usa el ritmo real de golpes en ambos. Opción `_flam_vel='pob'` solo en el comparador. Comet Infernalist: −59% → +24% (la magnitud aún difiere).
- Stormweaver (Ice Nova en video/storm, Living Bomb): PoB suma el frío (y rayo) al daño que causa el Ignite; no encuentro en el juego qué lo permite (no hay «contributes» en sus objetos ni ascendencia; posiblemente las Infusiones elementales). Pendiente de buscar.
- Bleed/Poison: el oráculo no tiene builds con Bleed ni Poison (WithBleedDPS = WithPoisonDPS = TotalDPS en las 223), así que no se pueden validar todavía.

## 2027-01-02 (14) · Ignite 21/33 · evaluador para el optimizador
- Pinnacle of Power: el texto del juego dice «Buff causes all Elemental Damage to Contribute to Flammability and Ignite Magnitudes, Shock chance, and Freeze buildup» (poe2wiki Freeze, poebuilds.cc). Con el buff activo, frío y rayo también causan Ignite. Living Bomb −22% → −0.2%.
- Nuevo `mp/evaluar.py`: evaluar(xml, {ranura: texto del objeto}) → DPS (golpe + Ignite), Life, ES, Mana, Spirit, atributos, resistencias, rarity. Sin PoB. Build de Pablo (dedalo_evis/version_dedalo.xml): 15.08 M de golpe (modo juego; con las opciones de PoB 14.76 M = PoB), Ignite 0. 0.07 s por evaluación tras la primera (3.9 s).
- El optimizador actual (motor_combinaciones/opt.py) mide con el motor viejo (study/motor) y pide EHP ≥ 43 876 (TotalEHP de PoB). Falta calcular EHP propio para poder conectarlo.

## 2027-01-02 (15) · Defensa v1: Runic Ward 217/223, pools 165/223
- Runic Ward: base de la pieza (datos del juego) + plano local, × increased local × calidad; total × increased global. 217/223 builds dentro de ±2% de PoB.
- `mp/defensa.py` pools(): vida sin reservar + ES (el caos quita el doble de ES) + maná por «damage taken from mana before life» (Mind Over Matter = 100%, keywords.json) + Runic Ward. Vida reservada 211/223; pool físico 165/223 y de caos 162/223 dentro de ±2%.
- Falta: Eternal Life (Lich: «your life cannot change while you have energy shield»; PoB añade «Life change prevented» ≈ 11–33% del ES), monjes (PoB da pools menores), ward 50 de las builds f1 (posible recompensa de misión), y después multiplicadores de daño recibido, golpe máximo por tipo y TotalEHP (PoB: nº medio de golpes × daño entrante, con evasión/deflect/bloqueo).

## 2027-01-02 (16) · Defensa v2: multiplicadores y golpe máximo (primer paso)
- `defensa.multiplicadores`: elementales 1 − (resistencia con tope − 3)/100 (PoB resta 3 puntos; observado en 65→0.38, 61→0.42, 55→0.48; [Sin confirmar en juego], config `_pen_enemiga`); caos 1 − resistencia; físico 1 − reducción plana. Coincidencia con PoB: caos 209/223, elementales ~140/223 (arrastra los errores de resistencias totales), físico 77/223 (PoB usa una reducción por armadura contra un golpe de referencia).
- `defensa.golpe_maximo`: pool / multiplicador; el físico resuelve la armadura DR = A/(A+10·daño). «X% of Life Loss is lost over 4 seconds instead» (Blood Mage) amplía la vida. Enfeeble (maldición) reduce el daño del enemigo (PoB «modifiers to enemy damage» 0.91; yo 0.899).
- Coincidencia del golpe máximo todavía baja (físico 41/223, caos 94/223): faltan Eternal Life (Lich), la reducción física por armadura como la aplica PoB, y corregir resistencias totales (p. ej. tu build: rayo 77 en el motor vs 55 en PoB).

## 2027-01-02 (17) · Resistencias: grupos de objetos y magnitudes
- Grupos de gemas concedidos por un objeto («source="Item:…"»): solo cuentan si el objeto equipado en esa ranura tiene la línea «Grants Skill: <gema>». Tu build (version_dedalo): el cinturón Dedalo ya no da Purity of Lightning → rayo 77 → 55 (= PoB).
- «increased Explicit Resistance Modifier magnitudes» / «Effect of Prefixes/Suffixes»: solo se reescala una línea que trae su rango ({range:…}); un texto sin rango ya es el valor final (PoB: Dedalo Belt 42 de fuego, no 52).
- Stats con skills (oraculo_pob): fuego/frío 92.8%, rayo 93.3% (antes 91/91/92), vida 95.5%.

## 2027-01-02 (18) · Defensa v3: pools 175/223, golpe máximo ~75/223 (caos 132)
- Eternal Life (Lich, «your life cannot change while you have energy shield»): con «X% of damage bypasses Energy Shield», el ES aguanta ES/(1−X) de daño; PoB lo llama «Life change prevented» y cuadra exacto (10% → 628 sobre 5657; 25% → 1927 sobre 5781; 15% → 1099 sobre 6228).
- «Life loss over 4 seconds» y el Guard de charm (charm_gain_X_guard_for_duration) cuentan solo en el golpe máximo, no en el pool (como PoB).
- Pool físico 175/223 y de caos 172/223 dentro de ±2%; golpe máximo físico 75, fuego 79, frío 71, rayo 78, caos 132 de 223.
- ES de ruta1: increased idéntico a PoB (445%); la diferencia (1.5%) está en la vida convertida/ganada como ES.

## 2027-01-02 (19) · Defensa v4: ES 97.8%, Evasión 95.1%, pools 204/223
- «increased X from Equipped <pieza>» (Beastial Skin cuerpo, casco, guantes/botas, focus, escudo): PoB lo suma al increased global solo para esa pieza, no como local (trapik: cuerpo 2831 × (1+3.22+1.00)). Spectral Ward usa la evasión local del cuerpo (2831/12=235).
- Conversión y «gain as» de vida a ES sobre la vida BASE, antes de increased (ruta1: 1917 × 12% = 230) [observado en PoB; Sin confirmar en juego].
- «Evasion if not hit recently» cuenta por defecto; Wind Dancer 10% more por stage (máx 3), 0 si la config dice «hit recently».
- Objetos mágicos: la base se saca del nombre con prefijo/sufijo (la base más larga contenida).
- Low Life: PoB limita la vida recuperable del pool al 35% si cuentas como Low Life (opción _lowlife_pool='pob'; en el juego no baja tu vida).
- Resultados (±2%, 223 builds): ES 218, Evasión 212, pool físico 204, pool caos 199; golpe máximo físico 78, fuego 102, frío 91, rayo 99, caos 160. Daño sin cambios (47/63; Ignite 21/33).

## 2027-01-02 (20) · Golpe máximo: físico 163/223, fuego 152, frío 150, rayo 155, caos 160
- Penetración del enemigo contra tus resistencias: PoB usa la config enemyXPen (3 en 170 builds, ausente = 0 en 53). Antes restaba 3 siempre.
- «X% of <tipo> damage taken as <otro>» (físico→fuego/caos, frío/rayo→fuego, físico→elemento aleatorio): el golpe se reparte y cada parte usa su multiplicador; la parte física pasa por la armadura; la parte de caos gasta el ES doble. Cuadra exacto (Lippe 6503/6504, plan 4581/4583, w3 8191/8191).
- Armadura 94.2% (antes 92.8%): Heavy Armour (+150% del requisito de Str de casco/guantes/botas como armadura base; eviscerate 117+152+89) y «Armour if not hit recently» por defecto.
- Golpe máximo ~80% (físico 187, fuego 176, frío 174, rayo 179, caos 184 de 223): el Guard de charm no se acumula (PoB «Shared Guard charge» = el mayor) y solo cuenta si el charm está en una ranura activa del cinturón.
- TotalEHP: primeras observaciones en notas/ehp_pob.md.

## 2027-01-02 (21) · EHP v1 y golpe máximo ~86%
- Guard de charm: las líneas con rango «(205-260) Guard» se resuelven con su valor → golpe máximo físico 197, fuego 186, frío 184, rayo 189, caos 194 de 223.
- mp/ehp.py: daño enemigo por tipo (config), golpes hasta morir (Guard → Ward → ES con caos doble → maná/vida). NumberOfDamagingHits: 145/223 con el daño de PoB, 106/223 con el mío. Detalle y pendientes en notas/ehp_pob.md.

## 2027-01-02 (22) · EHP v2: TotalEHP ±10% en 192/223 (±2% en 99)
- mp/ehp.py: simulación golpe a golpe (caos primero contra ES ×2; Guard → ES → Ward → maná/vida; fracción del último golpe), evasión ajustada a PoB, bloqueo, deflect aproximado.
- Evasión ±1 punto en 216/223. Tu build (version_dedalo): 17.307 vs PoB 17.327.
- Pendientes: deflect (curva propia + mods), bloqueo 25%, golpes «enteros» de PoB (49, 29…), mi daño por golpe vs TakenHit de PoB.
- EHP v3: daño por golpe con «taken as» y armadura de PoE2 (TakenHit ±2% en 187–206/223 según tipo), deflect ajustado (±1 en 200/223). TotalEHP ±10% en 192/223.

## 2027-01-02 (23) · Optimizador conectado al motor propio (primer paso)
- motor_combinaciones/ctx_mp.py: mismo interfaz que ctx.py (item, BARE, ev) pero con el motor propio + EHP propio (sin PoB). 0.38 s por evaluación.
- Comparación con PoB en la build de Pablo (Doom, Embroidered, Bloodstone): base DPS 6.45M vs 6.31M (+2.3%), EHP 16.947 vs 17.166 (con relleno) y 7.795 vs 7.734 (sin relleno).
- measure_mp.py → efectos_mp.json: efecto de 155 grupos de mods. Correlación con las medidas de PoB: DPS 0.9997, EHP 0.996. Diferencias: «+# to Level of all Spell Skills» (PoB +52k, yo 0) y Curse Effectiveness (yo la mitad).
- Falta para correr opt.py con el motor propio: requisitos de atributos (objetos + gemas) y Spirit reservado; revisar rayo en la base desnuda (+22 frente a PoB).

## 2027-01-02 (24) · Optimizador con motor propio: primera pasada
- Grupos de gemas dados por objetos se revalidan al cambiar piezas (el Purity of Lightning del amuleto viejo daba +22 de rayo; ahora −18 = PoB).
- Requisitos (147/147/157) y Spirit reservado (210) de la build: medidos en PoB como oráculo; reserva de Spirit propia pendiente (77/223).
- run4_mp (fijas Doom/Embroidered/Bloodstone, piezas libres anillos/casco/guantes/cinturón/amuleto): perfección 20.18M / EHP 14.689; con EHP ≥ 43.876: 16.53M / EHP 40.619 (no llega). Pendiente: Pablo ha vendido equipo → rehacer con su equipo actual.
- Afinidades de Pale Sovereign's Demand: los tags se deducen del texto cuando el objeto no trae {tags:} (texto del juego o piezas del optimizador); el «70% increased ES from Equipped Body Armour» de Greater Aegis se aplica a la pechera. Optimizador: variables de conteo de objetos con mod de ES (Doom ya cuenta 1; +1 → +1309 EHP; 6 en total → +904 EHP). Con afinidades: 12.49M / EHP 21.763 (rarity 108).
