# Reglas de experiencia (EL MANCO)
Versión comprobada: 1.0.1 Hotfix 10 (02/01/2027, Minos). Revisar en cada parche. Reglas generales: el hotfix 10 no cambia ninguna.

Lista general de lo que saben los buenos creadores y lo que hemos aprendido nosotros.
No es una lista por creador: son reglas para cualquier build. Minos la lee antes de
proponer o comparar nada. Cada regla nueva que se confirme jugando se añade aquí,
con su origen.

Etiquetas: **[C]** confirmada por nosotros (motor + juego) · **[G]** consenso de guías y creadores · **[P]** pendiente de comprobar.

## 1. Método
1. **[G]** Toda build responde a seis preguntas: de qué va (habilidad, arma, tipo de daño o único), cómo limpia, cómo mata jefes, cómo sobrevive, cómo sostiene vida, maná y Spirit, y qué mejoras son obligatorias y cuáles opcionales.
2. **[G]** Se empieza por una restricción (una habilidad, un arma, un tipo de daño, un único o una ascendencia) y se construye hacia fuera leyendo las etiquetas de la habilidad.
3. **[G]** Un cambio cada vez. Si se cambian cinco cosas a la vez no se sabe qué arregló o rompió la build.
4. **[G]** Toda build choca con muros. Se arreglan de uno en uno: maná, defensa, daño a un objetivo, velocidad de limpieza, utilidad.
5. **[C]** Lo que el motor no puede medir no se da por bueno ni por malo: se investiga por qué no lo mide y se busca cómo medirlo (condición de configuración, cálculo a mano, prueba en el juego). «No se pudo medir» nunca es una respuesta final.
6. **[C]** Las combinaciones importan: probar nodo a nodo no ve cómo se suman. Para decidir se usa el optimizador por perfiles (máximo daño, equilibrado, máxima defensa).
7. **[G]** Copiar sin entender no sirve: copiar un árbol sin entender las etiquetas lleva a nodos que no hacen nada. Las ideas de otros se usan, el diseño es nuestro.

## 2. Daño
1. **[G]** Daño de limpieza y daño a jefe se miden por separado: un montaje puede servir para uno y no para el otro.
2. **[G]** No se juzga una build por el daño que pone la descripción. Hay que mirar el daño real que hace.
3. **[C]** Niveles de gema: en hechizos, cada +1 nivel (de su tipo, de maldición o de todos los hechizos) da ≈ +15-16% de daño. Los niveles de un tipo que la habilidad no tiene dan 0.
4. **[C]** «more» multiplica, «increased» suma con todo lo demás «increased». Un 40% increased suena a mucho pero puede dar un 8% real si ya se lleva mucho.
5. **[C]** Velocidad de lanzamiento: 30% ≈ +19% de daño. Crítico de hechizos 50% ≈ +11%.
6. **[C]** Penetración elemental solo vale para la parte elemental del daño, y se satura: con Elemental Weakness puesta, Stormcharged solo ya da +4,3% y los 3 nodos de Elemental Penetration encima solo +0,5%. Penetración de varias fuentes no se suma sin límite: medir siempre el conjunto, no cada nodo suelto.
7. **[C]** Las condiciones que la build cumple siempre (p. ej. «has disparado una habilidad hace poco» con habilidades disparadas) hay que activarlas a mano en el motor, o el motor infravalora nodos como Dynamism.
8. **[C]** «Al menos X% de vida reservada» en el enemigo (Whispers of the Flesh) equivale a 1/(1−X) de daño efectivo: 15% → +17,6%.
9. **[G]** El daño plano rinde mucho al principio, cuando el daño base es bajo.
10. **[C]** Arma primero: si el daño va mal, la mejora más grande casi siempre es el arma.

## 3. Defensa
1. **[G]** Defensas por capas: vida, escudo de energía, armadura, evasión, bloqueo, resistencias, movimiento, recuperación y control de masas. Varias capas medianas valen más que una enorme.
2. **[G]** Si te matan de un golpe: mirar golpe máximo, resistencias y mitigación física. Si te matan poco a poco: mirar recuperación (regeneración, robo, recuperación al matar).
3. **[G]** Resistencias al tope antes de culpar a la build.
4. **[G]** La velocidad de movimiento y el control de masas (congelar, aturdir, ralentizar) cuentan como defensa.
5. **[C]** Con Mind Over Matter el maná es la primera barrera: subir maná es a la vez daño (sapos) y aguante. Nuestro MoM ya está al 100%: más «damage taken from mana before life» no hace nada; lo que cuenta es recuperar maná (al matar, regeneración, robo), que el EHP del motor no mide.
7. **[C]** El daño de los sapos no es elemental: la magnitud de Elemental Weakness no les sube el daño (solo los dispara). La magnitud de maldición solo rinde por Despair (+0,4% por 4%).
6. **[G]** Matar antes es la mejor defensa, pero solo si el daño llega antes que el golpe.

## 4. Recursos (maná, vida, Spirit)
1. **[G]** Sostener el recurso en jefes, no solo limpiando grupos.
2. **[G]** Los soportes suben el coste: contarlo siempre.
3. **[G]** Coste en vida o robo de vida solo funciona si la recuperación es fuerte.
4. **[C]** Calidad de joyería con catalizadores sube tanto el maná plano como el %: barato, pero da poco (≈ +100 de maná con dos anillos).
5. **[C]** Spirit es un presupuesto duro: cada aura o maldición extra hay que pagarla (Blasphemy + Despair = 60).

## 5. Utilidad y sets de armas
1. **[G]** Una capa de utilidad (maldiciones, marcas, movilidad, control, sets de armas, reservas de Spirit) hace la build constante.
2. **[G]** Los puntos de set de armas separan los habilitadores de las habilidades de daño.
3. **[C]** Lo que depende del nivel de gema (p. ej. Elemental Weakness) se lanza con el arma que da los niveles. Lo que no, puede ir en el otro set con sus nodos propios.
4. **[C]** Un arma barata en el set 2 puede servir solo para maná, velocidad de lanzamiento y una runa con habilidad (Sigil of Power).
5. **[G]** Una build fluida suele rendir más que una con más daño pero torpe.

## 6. Equipo y dinero
1. **[G]** Gastar donde más mejora por divino. Las mejoras finales salen cada vez más caras y dan menos.
2. **[G]** No perseguir la pieza perfecta si una barata resuelve el problema.
3. **[C]** Un anuncio no es una venta: medianas y tamaño de muestra.
4. **[C]** Lo que sube mucho en una semana (+100% o más) se vende ya; lo que baja, se vende pronto o se usa.

## 7. Liga 1.0 (Conquerors of Wraeclast)
1. **[G]** 1.0 quitó crítico del árbol, reforzó veneno y sangrado, subió a 6 los huecos de charm y bajó los niveles de gemas de lanzador.
2. **[G]** Builds en las que coinciden al menos dos webs grandes (13/12): Essence Drain + Contagion Lich, Ice Shot Deadeye, Ice Nova Stormweaver, Shield Wall Warrior, Cyclone/Charged Slash Duelist.
3. **[G]** El ránking oficial (top 1.000, 17/12) va por experiencia, no por fuerza de la build: Ritualist 17,9%, Tactician 15,2%, Acolyte of Chayula 12,9%, Pathfinder 9,6%, Lich 9,2%, Titan 8,7%.

## 8. Fuentes: a quién escuchar
**Fiables** (explican el porqué y prueban): Fubgun (leveo y builds de inicio), Zizaran (builds de inicio robustas y guías para empezar), XTheFarmerX (economía: de cero a Mirror, comercio, crafteo, farmeos), OperatorOtter (Sorceress: ArcNova, ChronoNova), Anime Princess (Sorceress, amuletos), Palsteron (teoría y PoB), Angormus (carreras: velocidad y leveo), Farham (crafteo y guías), Ignatius, Ronarray, Lexyu y Ky (guías de poe-vault).

**Con cautela:** tier lists del primer día (antes de conocer los cambios no saben nada), miniaturas clickbait y creadores patrocinados por webs de venta de moneda (RMT). No se usan como fuente.

## Pendiente
- [P] Ver el podcast sobre malos creadores que mencionó el usuario e identificar a quién se refiere.
- [P] Sacar de cada creador fiable sus reglas propias (vídeos de «cómo hago una build») y fusionarlas aquí, sin listarlas por creador.
