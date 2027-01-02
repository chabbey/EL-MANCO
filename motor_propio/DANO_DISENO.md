# Fase 3 — daño (diseño inicial, 2027-01-02)
Primer caso: Eviscerate (muda). Datos del juego (skills.json, nivel 20): damage_multiplier 265 (= 265% del daño base del arma/añadido), golpea 3 veces por Frenzy Charge consumida con 480% more attack speed durante los golpes, +5% more daño por golpe previo, golpea con las dos armas por separado en doble empuñadura.
Salidas de PoB para muda (oráculo): TotalDPS 22.21M, Speed 20.93, CritChance 10.53%, CritMultiplier 2.35, TotalNumberOfHits 10.33, HitChance 100.
## Orden de cálculo propio (golpe de ataque)
1. Daño base por arma: físico base de la base × (1+% físico local) + planos locales; elemental/caos plano local.
2. Daño añadido global a ataques (anillos, guantes, amuleto, árbol) × efectividad de la skill.
3. Multiplicador de la skill (damage_multiplier) y supports (more/less).
4. Conversiones y «gain as extra» (skill → objetos → árbol), en el orden del juego.
5. Increased sumados por tipo/etiqueta (ataque, melee, espada, elemental, físico, caos, condiciones).
6. More/less multiplicativos.
7. Crítico: probabilidad base del arma × (1+inc) + plano; bonus 100% base + inc.
8. Velocidad: tiempo de ataque del arma × (1+inc local) × (1+inc global) × more; multiplicadores propios de la skill.
9. Resistencias/penetración del enemigo y «enemy takes increased damage».
10. DPS = golpe medio × golpes por segundo; para skills con mecánica propia (Eviscerate) se documenta el modelo usado y se compara también con el golpe medio, no solo con el DPS de PoB (que depende de sus supuestos).
## Validación
Comparar por componentes: golpe medio por tipo (PhysicalTotalPool, FireTotalPool...), Speed, CritChance, CritMultiplier, y después TotalDPS.
