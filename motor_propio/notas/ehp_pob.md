# TotalEHP de PoB (observado en version_dedalo, 2027-01-02)
- TotalEHP = TotalNumberOfHits × totalEnemyDamageIn (4.08 × 4246 = 17327).
- TotalNumberOfHits = NumberOfMitigatedDamagingHits / chance de ser golpeado (2.69 / 0.66; 0.66 = 1 − evasión 34%).
- Daño enemigo por tipo (nivel 82, sin config): físico/fuego/frío/rayo 974.553, caos 389.821.
- Daño recibido por golpe = Σ tipo × TakenHitMult (físico 974.6, fuego 370.3, frío 409.3, rayo 467.8, caos 257.3).
- NumberOfDamagingHits 2.501; NumberOfMitigatedDamagingHits 2.693 (factor 0.9287: deflect 16% × 40%? no cuadra exacto → pendiente).
- Evasión: precisión media del enemigo 2114 → 34%; deflect 16% (DeflectionRating 2041, DeflectEffect 40).
