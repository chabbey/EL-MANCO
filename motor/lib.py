import re, json, base64, zlib, pathlib
exec(open('/home/claude/study/video/calib.py').read().split('out = {}')[0])
def items_of(x):
    return {m.group(1): m.group(2) for m in re.finditer(r'<Item id="(\d+)"[^>]*>(.*?)</Item>', x, re.S)}
def slot_item(x, slot):
    m = re.search(r'<Slot (?:active="true" )?itemId="(\d+)" itemPbURL="" name="%s"/>' % re.escape(slot), x); return m.group(1)
def set_item(x, slot, text):
    """put item text into the slot (new item id)"""
    ids = [int(i) for i in items_of(x)]; nid = str(max(ids) + 1)
    x = x.replace('</Items>', '<Item id="%s">\n%s\n</Item>\n</Items>' % (nid, text.strip()), 1)
    return re.sub(r'(<Slot (?:active="true" )?itemId=")\d+(" itemPbURL="" name="%s"/>)' % re.escape(slot), r'\g<1>%s\2' % nid, x, count=1)
def metrics(x, main=None, presets=(("pinnacle","Pinnacle"),("mapping","None"))):
    r = ev(x, [list(p) for p in presets]); out = {}
    for k, v in r.items():
        d = {s['name']: s['dps'] for s in v['skills']}
        out[k] = dict(full=round(v['FullDPS'] or 0), main=round(d.get(main, 0)) if main else None, ehp=round(v['TotalEHP']), life=v['Life'], es=v['EnergyShield'],
                      res=(v['FireResist'], v['ColdResist'], v['LightningResist'], v['ChaosResist']), phys_hit=v['PhysicalMaximumHitTaken'], spirit=v['SpiritUnreserved'])
    return out
def code_of(x): return base64.urlsafe_b64encode(zlib.compress(x.encode(), 9)).decode()
