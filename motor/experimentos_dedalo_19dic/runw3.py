import sys; sys.path.insert(0,'/home/claude/study/dedalo_enc')
exec(open('/home/claude/study/dedalo_enc/runw.py').read().split("run('Sorrow")[0])
B=['+4 to Level of all Cold Spell Skills','23% increased Cast Speed','49% increased Critical Hit Chance for Spells','{crafted}45% more Spell Damage']
run('base plan (+4, cast, crit, 45% more)',set_item(N,14,wand(B)))
run('E1 +46% more with spells cost life',set_item(N,14,wand(B+['{desecrated}46% more Spell Damage with Spells that cost Life'])))
run('E2 +31% cast on full mana',set_item(N,14,wand(B+['{desecrated}31% increased Cast Speed while on Full Mana'])))
run('E3 +12% spell AoE',set_item(N,14,wand(B+['{desecrated}Spell Skills have 12% increased Area of Effect'])))
run('comparar: 13% more spell (viejo)',set_item(N,14,wand(B+['{desecrated}13% more Spell Damage'])))
