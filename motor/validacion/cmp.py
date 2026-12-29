import json,sys,base64,zlib
sys.path.insert(0,'/home/claude/study/plus25')
from sess import Sess,eng
eng.rt.execute(r'''
local dkjson=require "dkjson"
function v_out() local o=build.calcsTab.mainOutput
 local K={'Life','EnergyShield','Mana','Spirit','SpiritUnreserved','Str','Dex','Int','FireResist','ColdResist','LightningResist','ChaosResist','FireResistMax','Armour','Evasion','TotalEHP','MovementSpeedMod','EffectiveMovementSpeedMod','LootRarity','Ward'}
 local r={} for _,k in ipairs(K) do r[k]=o[k] end return dkjson.encode(r) end''')
G=eng.rt.globals()
def dec(code):
    c=code.replace('-','+').replace('_','/'); c+='='*(-len(c)%4)
    return zlib.decompress(base64.b64decode(c)).decode('utf-8')
MAP=[('life','Life'),('energyShield','EnergyShield'),('mana','Mana'),('spirit','Spirit'),('strength','Str'),('dexterity','Dex'),('intelligence','Int'),
 ('fireResistance','FireResist'),('coldResistance','ColdResist'),('lightningResistance','LightningResist'),('chaosResistance','ChaosResist'),
 ('armour','Armour'),('evasionRating','Evasion'),('itemRarity','LootRarity'),('movementSpeed','EffectiveMovementSpeedMod')]
def run(data,quser):
    S=Sess(); S.usar_quest_usuario=quser; res=[]
    for c in data:
        x=dec(c['pob']); S.load(x); S.calc('')
        o=json.loads(G.v_out()); row={'name':c['name'],'cls':c['cls'],'afin':getattr(S,'afin_rep',None),'cmp':{}}
        for nk,ek in MAP:
            g=c['d'].get(nk); e=o.get(ek)
            if ek=='EffectiveMovementSpeedMod' and e: e=round(e*100)
            row['cmp'][nk]=(g,e)
        res.append(row)
    return res
if __name__=='__main__':
    data=json.load(open(sys.argv[1])); q=sys.argv[2]=='1'
    res=run(data,q); json.dump(res,open(sys.argv[3],'w'),ensure_ascii=False)
    for r in res:
        bad=['%s %s/%s'%(k,g,e if not isinstance(e,float) else round(e)) for k,(g,e) in r['cmp'].items() if g is not None and e is not None and abs(g-e)>max(1,0.01*abs(g))]
        print('%-22s %-20s | %s'%(r['name'][:22],r['cls'][:20],' ; '.join(bad) or 'OK'))
