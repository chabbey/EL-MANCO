# TotalEHP de PoB (observado en version_dedalo, 2027-01-02)
- TotalEHP = TotalNumberOfHits × totalEnemyDamageIn (4.08 × 4246 = 17327).
- TotalNumberOfHits = NumberOfMitigatedDamagingHits / chance de ser golpeado (2.69 / 0.66; 0.66 = 1 − evasión 34%).
- Daño enemigo por tipo (nivel 82, sin config): físico/fuego/frío/rayo 974.553, caos 389.821.
- Daño recibido por golpe = Σ tipo × TakenHitMult (físico 974.6, fuego 370.3, frío 409.3, rayo 467.8, caos 257.3).
- NumberOfDamagingHits 2.501; NumberOfMitigatedDamagingHits 2.693 (factor 0.9287: deflect 16% × 40%? no cuadra exacto → pendiente).
- Evasión: precisión media del enemigo 2114 → 34%; deflect 16% (DeflectionRating 2041, DeflectEffect 40).

## Avance 2027-01-02 (mp/ehp.py)
- totalEnemyDamageIn = config: 4×enemyXDamage + enemyChaosDamage (965×4+386=4246; nivel 87 → 131×4+52=576). EnemyDamage por tipo ≈ config × (1 + crit enemigo 5% × 30%), con ±0.5% según la build (pendiente).
- Golpes hasta morir = simulación Guard → Ward → ES (caos quita doble, bypass a la vida salvo Eternal Life) → maná (MoM) / vida (life loss over 4 s). Con el daño por golpe de PoB: 145/223 builds ±2%; con mi daño: 106/223.
- Sin ES cuadra exacto (sotsunaku, Toads: pool/daño = golpes). Con ES hay un desfase 0.85–0.95 en algunas (f1, minos-demo, desnudo, C05): la regla del caos contra ES en PoB no es ni ×2 puro ni ×1 (C05 cuadra ~×1.5). Pendiente.
- Builds con golpes «enteros» (49.0, 29.001, 24.001, 13.003, 8.002): PoB usa otra cosa (¿regeneración/recuperación entre golpes?). Pendiente.

## Avance 2 (2027-01-02)
- Cada golpe: el caos se aplica primero y quita el ES doble; luego el resto. Orden: Guard → ES → Ward → maná (MoM) / vida. El último golpe cuenta la fracción absorbida (minos-demo 1478.9/5563.6 = 0.2658; Duelist 1220/5667; desnudo 2303).
- TotalNumberOfHits = NumberOfMitigatedDamagingHits / (1 − evasión) exacto. Bloqueo: ÷ (1 − bloqueo) (20% → 1.25 exacto; 25% varía 1.28–1.33, pendiente). Deflect: reduce el daño un 40% en la fracción desviada (aprox., pendiente).
- Evasión: ajuste a PoB 1 − 0.9987·A/(A + (0.3406·E)^0.9508), A = 2114 (nivel 82). La fórmula publicada 1 − 1.25A/(A+0.3E) no cuadra con PoB 1.0.1. El deflect no sigue esta curva (otros mods): pendiente.
- Resultado: TotalEHP ±2% en 99/223, ±10% en 192/223; EvadeChance ±1 en 216/223. version_dedalo 17.307 vs PoB 17.327.

## Avance 3 (2027-01-02)
- Daño por golpe: se aplica el reparto «taken as» antes de resistencias (fuego recibe lo convertido de físico/frío/rayo). Armadura: DR = A/(A+10·daño físico que entra), redondeada al %, + reducción plana, tope 90%. Armadura aplicada: «defend with X% while not on Low ES» (con ES) y charm de armadura doble (eviscerate ×1.2, lich/ref ×2).
- TakenHit por tipo ±2%: físico 206, caos 204, rayo 193, fuego 188, frío 187 de 223. Golpes con mi daño: 138/223.
- Deflect: ajuste 1 − exp(−(R/12397)^0.976) redondeado; ±1 punto en 200/223.
- TotalEHP ±10% 192/223. Errores restantes: la evasión alta se desvía 1 punto (ice/monk: 69 vs 68) y eso pesa ×1/(1−ev); bloqueo 25%.
