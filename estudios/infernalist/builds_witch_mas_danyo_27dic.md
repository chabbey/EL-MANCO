# Builds de Witch con más daño (poe.ninja, 27/12/2026 14:25)
Fuente: poe.ninja builds, liga Conquerors of Wraeclast, orden por DPS. DPS = cálculo de poe.ninja (no nuestro motor).
Escala: Hnaod (sapos, semana 1) = 3,77M en poe.ninja; en nuestro motor 14,71M. Usuario: 5,98M en nuestro motor (< Hnaod).

## Infernalist (todos Dark Consequences salvo Kwenjana)
1 WitchCraftHC (NikTanZor-4653) DC 20,95M · Doom Pole Chiming Staff · EHP 11k
2 DrStrenghtStack (NeDamaJu-2785) DC 18,01M · Torment Charm Withered Wand · EHP 32k
3 ladymanJames (MR KAMI-8071) DC 15,86M · Brood Post Chiming Staff · EHP 6,7k
4 WraeWichka 15M · 5 uuranaybaba 13M · 6 LarissinhaSixnine 12M
7 Kwenjana: Elemental Discharge 11,7M (otra build)
## Blood Mage
Kimtchi 23M, LOLGGFU 23M, 给我咬一口 22M, TOASTYBONKER 22M, LavGun 21M (Mind Over Matter; habilidad no comprobada)
## Lich
eighteighteight 28M (Eviscerate), Expenguinate 19M (Eviscerate), Vinecromancer 17M (sin Eviscerate), MonchanNau 14M

## Medido en nuestro motor (27/12, PoB de poe.ninja pob-export)
| | DC | EHP | ES | Nivel DC | Crit | Increased |
|---|---|---|---|---|---|---|
| Usuario | 5,98M | 9.143 | 2.748 | 37 | 0% | 783% |
| Hnaod sapos | 14,71M | 10.518 | 3.810 | 39 | – | 939% |
| DrStrenghtStack | 13,76M | 20.861 | 8.074 | 39 | 30,2% ×4,76 | 669% |
| WitchCraftHC | 10,42M | 8.627 | 2.240 | 39 | 16,4% ×2,91 | 971% |
Aviso: WitchCraftHC sale con spirit −146 en nuestro motor → algo no modelado; su medida no es exacta.
More: DrStr varita ×1,56 + foco ×1,20 (=×1,87) sin Controlled Destruction; WitchC bastón Doom Pole ×1,78 + Concentrated Area ×1,30.
Clave DrStr: build de CRÍTICOS (varita crit chance, foco crit multi, anillo crit, joya crit) → factor crit ≈ ×2,1.

### Pieza a pieza en el PoB del usuario (DC 5,98M)
Mejoran: Tempest Twirl (anillo crit DrStr) +13,9% pero −31% chaos res; Dreamer's Benediction +11% pero res fuego/rayo caen a 29/35; Doom Pole +9,6%; Vertex DrStr +3,5%; Loath Paw +4,3% (res caen).
Empeoran: Torment Charm sola −27,6%; varita+foco −3,5%; Mageblood −7,2% (pierde cinturón de spell dmg); amuletos de ellos −5,7/−11,4%.
Morior Invictus (copias de ellos, corrupta 4-5 sockets con runas caras): DC igual, EHP 9,1k → 16,8-18,2k, spirit −30 → −18/−20. Precio poe.ninja: base 4 div, Runemastered 15,1 div. Una de 4 div no tendrá esos sockets/runas: no medida. Se pierde Reverie (Rite of Restoration y frascos de vida constantes).

### Corrección 27/12 14:40 — lo que da Reverie (pecho del usuario)
Modelado por el motor: 15% daño desde maná antes que vida (runa Greatwolf), +40 vida/+40 maná, 8% vida→ES, +36% frío, Rite of Restoration (gema).
NO modelado: "Non-Unique Life Flasks apply their Effects constantly". LifeFlaskRecovery 1.104 igual con Reverie y con Morior → el motor no suma el frasco constante.
El motor marca regeneración de vida −186/s (con Morior −129/s); origen no confirmado (¿Demon Form?). Si el frasco constante es lo que compensa esa pérdida, quitar Reverie puede romper la build. La comparación Morior queda PENDIENTE de prueba en juego.

## Supports (27/12 16:50)
Grupo Despair:
- Usuario: Doedre's Undoing, Imminent Doom, Spell Cascade, Execute III, Controlled Destruction
- DrStrenghtStack: Doedre's, Imminent Doom, Execute III, Spell Cascade, Overabundance II (sin Controlled Destruction: build de crit)
- WitchCraftHC: Doedre's, Concentrated Area, Overabundance II, Spell Cascade, Execute III (sin Imminent Doom ni CD)
- Hnaod: igual que el usuario
Medido en PoB usuario: Imminent Doom → Concentrated Area: DC 5,98 → 7,79M (+30,2%), pierde Doom Blast (0,69M). Concentrated Area = 50% less área, 30% more daño de área (afecta también al área de la maldición Despair).
CD → Concentrated Area +7%; CD → Overabundance −17,7%; ID → Overabundance 0%.
Otros: DrStr Demon Form + Second Wind III; WitchC Demon Form + Reprieve + Helbrym's Hide; WitchC Chayula's Grasp; DrStr Contagion, Chaos Bolt, Skeletal Sniper.

## Vitality en PoB usuario (27/12 17:00)
Degen Demon Form motor 185/s. Vitality II en WP (por Her Declaration) → regen 35/s, spirit −40. Vit II + Vit I → 52/s, spirit −60. DC igual. Poco y cuesta spirit: descartado por ahora.

## Prism of Belief +2 Despair — chequeo completo (27/12 17:00)
En lugar del Sapphire Carrion Wisdom (socket 28544; se pierde 8-12% Chaos Dmg, 2-4% Cast Speed, 8-12% Mana Regen, 2-4% Curse Mag):
- DC 5,98 → 7,91M (+32,2%), nivel DC 37 → 39, Doom 0,69 → 0,91M
- Spirit −30 (igual; Her Declaration), Str 52/50, Dex 7/5, Int 153/102, res 76/77/72/75, maná 965, EHP 9.143: SIN CAMBIOS
- + Concentrated Area por Imminent Doom: 10,30M (+72%), sin Doom Blast
Pendiente usuario: quitar Her Declaration (spirit −30 → 0).

## Mageblood vs Prism (27/12 17:25) — base = usuario + Prism +2 (7,91M)
Motor: legados fijos (Sulphur 60% inc Damage, Bismuth 45% res elem, Amethyst 45% chaos, Diamond 75% crit chance...), +41% por duplicado.
- MB como WitchC (Quick, Diam×2, Bism): 7,34M (−7,2%) EHP 9.631
- MB Sulph×2 + Bism + Amethyst: 8,07M (+2,0%) EHP 9.631
- MB Sulph×3 + Bism: 8,29M (+4,7%) EHP 9.631
- MB Sulph×4: 8,49M (+7,4%) pero res 43/52/44 (el cinturón actual da res) EHP 6.181
Coste: Prism +2 210 div → +32%. Mageblood 465 div (poe.ninja, legados al azar) → −7% a +5%.
Recomendación: Prism primero; Mageblood no compensa por daño; su valor sería liberar resistencias para meter daño en otras piezas (no medido).
