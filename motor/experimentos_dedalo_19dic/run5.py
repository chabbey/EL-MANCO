import sys; sys.path.insert(0,'.')
from exp import *
B=BASE
BL='<Gem corruptLevel="0" corrupted="nil" count="1" enableGlobal1="true" enableGlobal2="true" enabled="true" gemId="Metadata/Items/Gems/SkillGemBlasphemy" level="19" nameSpec="Blasphemy" quality="0" skillId="BlasphemyPlayer" variantId="Blasphemy"/>\n'
DES='<Gem corruptLevel="0" corrupted="nil" count="1" enableGlobal1="true" enableGlobal2="true" enabled="true" gemId="Metadata/Items/Gems/SkillGemDespair"'
V1='gemId="Metadata/Items/Gems/SupportGemVitality" level="1" nameSpec="Vitality I" quality="0" skillId="SupportVitalityPlayer" variantId="VitalitySupport"'
V2='gemId="Metadata/Items/Gems/SupportGemVitalityTwo" level="1" nameSpec="Vitality II" quality="0" skillId="SupportVitalityPlayerTwo" variantId="VitalitySupportTwo"'
RG=r'''function rg() local o=build.calcsTab.mainOutput return string.format("regen %.1f/s spiritRes %s", o.LifeRegenRecovery or o.LifeRegen or 0, tostring(o.SpiritReserved)) end'''
def go(n,x):
    run(n,x); eng.rt.execute(RG); print('   ',eng.rt.globals().rg(),flush=True)
amu=sub_in_item(B,AMU,'+36 to maximum Energy Shield','+42 to Spirit')
go('base',B)
go('amuleto +42 Spirit',amu)
x=amu.replace(V1,V2); go('Spirit + Vitality II',x)
y=x.replace(DES,BL+'\t\t\t\t'+DES,1); go('Spirit + Vitality II + Blasphemy(Despair)',y)
z=amu.replace(DES,BL+'\t\t\t\t'+DES,1); go('Spirit + Blasphemy(Despair) sin Vitality II',z)
