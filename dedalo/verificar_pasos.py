#!/usr/bin/env python3
"""Dédalo · verificador de planes de crafteo (obligatorio antes de dar un plan al usuario).

Simula el objeto paso a paso y para en la primera regla rota. Solo usa reglas
CONFIRMADAS para la 1.0 (poe2db / texto del juego / objetos del usuario, 19/12/2026).

Uso:
  python3 dedalo/verificar_pasos.py --clase guantes --rareza magic --ilvl 82 \
      --pre 0 --suf 1 --pasos "greater_essence:suf, greater_essence:suf"
Pasos (lado = pre|suf|cualquiera):
  greater_essence:LADO        Greater Essence (solo mágico → raro; afijo crafteado)
  perfect_essence:LADO        Perfect/Corrupted Essence (raro; quita 1 al azar; crafteado)
  breach                      Essence of the Breach (joyería; quita 1 al azar; deja Fractured Item: marcas ANTES)
  astrid                      Astrid's Creativity (+1 crafteado; ocupa hueco de runa)
  alloy:LADO[:omen]           Verisium Alloy (crafteado; QUITA 1 al azar; con :omen = Crystallisation de ese lado)
  regal                       mágico → raro con 1 afijo
  exalt[:LADO]                Exalted (raro, añade 1). LADO = omen Sinistral/Dextral
  greater_exaltation_exalt    Omen of Greater Exaltation + Exalted (añade 2)
  desecrate:LADO:HUESO        hueso (jawbone/rib/collarbone) con omen de Necromancy del LADO
  forgemark:TIER              normal|greater|perfect sobre un afijo
  reforge                     Forgemaster's Bench: todo queda fracturado
  cultivation                 Vaal Cultivation Orb
  annul[:LADO]                Orb of Annulment (con omen de lado si se indica)
"""
import argparse, sys

HUESO = {"jawbone": {"arma"}, "rib": {"armadura"}, "collarbone": {"joyeria"}}
CLASE = {"varita": "arma", "baston": "arma", "arma": "arma", "guantes": "armadura", "botas": "armadura",
         "casco": "armadura", "pecho": "armadura", "escudo": "armadura", "anillo": "joyeria",
         "amuleto": "joyeria", "cinturon": "joyeria"}


class Obj:
    def __init__(s, a):
        s.clase = CLASE[a.clase]; s.rareza = a.rareza; s.ilvl = a.ilvl
        s.pre = a.pre; s.suf = a.suf; s.crafteado = a.crafteado; s.desecrado = a.desecrado
        s.fracturado = a.fracturado; s.vaal = a.vaal; s.marcas = 0; s.reforjado = False
        s.astrid = False; s.n_craft = 1 if a.crafteado else 0
        s.unico = a.rareza == "unique"

    def max(s):
        return (1, 1) if s.rareza == "magic" else (3, 3)

    def libre(s, lado):
        mp, ms = s.max()
        return {"pre": mp - s.pre, "suf": ms - s.suf}[lado]

    def estado(s):
        return f"{s.rareza}, prefijos {s.pre}, sufijos {s.suf}, crafteado={s.crafteado}, desecrado={s.desecrado}, fracturado={s.fracturado}, marcas={s.marcas}"


def poner(o, lado, n=1):
    if lado == "cualquiera":
        lado = "pre" if o.libre("pre") >= o.libre("suf") else "suf"
    if o.libre(lado) < n:
        raise ValueError(f"no hay hueco de {'prefijo' if lado=='pre' else 'sufijo'} libre")
    setattr(o, lado, getattr(o, lado) + n)
    return lado


def paso(o, p):
    t = p.split(":"); op = t[0]; aviso = []
    if op == "greater_essence":
        if o.rareza != "magic": raise ValueError("Greater Essence solo sobre objeto MÁGICO (lo pasa a raro)")
        if o.crafteado: raise ValueError("ya tiene afijo crafteado (solo 1 por objeto; esencias cuentan)")
        o.rareza = "rare"; poner(o, t[1] if len(t) > 1 else "cualquiera"); o.crafteado = True; o.n_craft += 1
    elif op == "perfect_essence":
        if o.rareza != "rare": raise ValueError("Perfect/Corrupted Essence solo sobre RARO")
        if o.crafteado: raise ValueError("ya tiene afijo crafteado (solo 1 por objeto)")
        aviso.append("quita un afijo AL AZAR antes de poner el suyo (usa Omen of Crystallisation para elegir lado)")
        o.crafteado = True
    elif op == "breach":
        # Essence of the Breach (joyería): quita 1 al azar, pone +20% Maximum Quality FRACTURADO -> Fractured Item
        if o.rareza != "rare": raise ValueError("Essence of the Breach solo sobre RARO")
        if o.crafteado: raise ValueError("ya tiene afijo crafteado (solo 1 por objeto)")
        aviso.append("quita un prefijo AL AZAR (Omen of Sinistral Crystallisation); deja el objeto como Fractured Item: YA NO ADMITE MARCAS. Haz antes todas las Forgemarks y su reforja.")
        o.crafteado = True; o.fracturado = True
    elif op == "alloy":
        # Verisium Alloy (crafteado, en RARO): como una Perfect Essence, QUITA UN AFIJO AL AZAR (de cualquier lado)
        # y pone el suyo. Para proteger el otro lado: Omen of Sinistral/Dextral Crystallisation (alloy:LADO:omen).
        lado = t[1]; omen = len(t) > 2 and t[2] == "omen"
        if o.rareza != "rare": raise ValueError("Alloy solo sobre RARO")
        if o.n_craft >= (2 if o.astrid else 1): raise ValueError("no caben más crafteados (1 por objeto; 2 con Astrid's Creativity)")
        if omen:
            if getattr(o, lado) == 0: raise ValueError("el omen de Crystallisation necesita un afijo de ese lado que quitar")
            aviso.append(f"quita un {'prefijo' if lado=='pre' else 'sufijo'} AL AZAR (omen de Crystallisation de ese lado)")
        else:
            aviso.append("SIN OMEN quita un afijo AL AZAR DE CUALQUIER LADO (puede llevarse el crafteado de la esencia u otro bueno). Usa Omen of Sinistral/Dextral Crystallisation → alloy:LADO:omen")
        o.crafteado = True; o.n_craft += 1
    elif op == "astrid":
        # Astrid's Creativity (runa socket-bound): permite 1 afijo crafteado más. Necesita hueco de runa.
        if o.astrid: raise ValueError("Astrid's ya puesta (limitada a 1)")
        o.astrid = True
        aviso.append("ocupa un hueco de runa (Artificer's Orb si no hay)")
    elif op == "regal":
        if o.rareza != "magic": raise ValueError("Regal solo sobre mágico")
        o.rareza = "rare"; poner(o, "cualquiera")
    elif op in ("exalt", "greater_exaltation_exalt"):
        if o.rareza != "rare": raise ValueError("Exalted solo sobre RARO")
        n = 2 if op == "greater_exaltation_exalt" else 1
        lado = t[1] if len(t) > 1 else "cualquiera"
        if lado in ("pre", "suf"):
            otro = "suf" if lado == "pre" else "pre"
            if o.libre(otro) == 0: aviso.append(f"omen de lado SOBRA: el otro lado ya está lleno")
        if lado == "cualquiera" and o.libre("pre") + o.libre("suf") < n:
            raise ValueError("no caben más afijos")
        if lado == "cualquiera":
            for _ in range(n): poner(o, "cualquiera")
        else:
            poner(o, lado, n)
    elif op == "desecrate":
        lado, hueso = t[1], t[2]
        if o.rareza != "rare": raise ValueError("los huesos solo desecran objetos RAROS")
        if o.clase not in HUESO[hueso]: raise ValueError(f"{hueso} no sirve para {o.clase} (jawbone=arma, rib=armadura, collarbone=joyería)")
        if o.desecrado: aviso.append("ya tiene un desecrado: Condicional, no confirmado que admita otro")
        if o.libre(lado) == 0: aviso.append("lado lleno: el hueso quitaría un afijo al azar de ese lado (Condicional)")
        else: poner(o, lado)
        o.desecrado = True
    elif op == "forgemark":
        tier = t[1] if len(t) > 1 else "normal"
        if o.fracturado or o.reforjado: raise ValueError("no se puede marcar un objeto con afijo fracturado")
        if tier == "normal" and o.ilvl > 64: raise ValueError("Forgemark normal solo hasta ilvl 64 (usa Greater/Perfect)")
        o.marcas += 1
    elif op == "reforge":
        if o.marcas == 0: raise ValueError("no hay marcas que reforjar")
        o.reforjado = True; o.fracturado = True
        aviso.append("el afijo reforjado queda FRACTURADO y el objeto pasa a «Fractured Item»: ya no admite marcas (los demás afijos NO se fracturan)")
    elif op == "cultivation":
        if not o.unico: aviso.append("sobre una única NO Vaal o sin corromper la convierte en otra única")
        if o.vaal: raise ValueError("ya tiene un afijo Vaal (mutated): el orbe es de UN solo uso por objeto")
        o.vaal = True
    elif op == "annul":
        if o.pre + o.suf == 0: raise ValueError("no hay afijos")
        lado = t[1] if len(t) > 1 else ("suf" if o.suf > o.pre else "pre")
        if getattr(o, lado) == 0: raise ValueError(f"no hay {'prefijos' if lado=='pre' else 'sufijos'} que quitar")
        setattr(o, lado, getattr(o, lado) - 1)
        aviso.append("quita uno AL AZAR (del lado del omen si lo hay); puede quitar uno que quieres")
    else:
        raise ValueError(f"paso desconocido: {op}")
    return aviso


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--clase", required=True, choices=sorted(CLASE))
    ap.add_argument("--rareza", required=True, choices=["normal", "magic", "rare", "unique"])
    ap.add_argument("--ilvl", type=int, required=True)
    ap.add_argument("--pre", type=int, default=0); ap.add_argument("--suf", type=int, default=0)
    ap.add_argument("--crafteado", action="store_true"); ap.add_argument("--desecrado", action="store_true")
    ap.add_argument("--fracturado", action="store_true"); ap.add_argument("--vaal", action="store_true")
    ap.add_argument("--pasos", required=True)
    a = ap.parse_args(); o = Obj(a); ok = True
    print("Inicio:", o.estado())
    for i, p in enumerate([x.strip() for x in a.pasos.split(",") if x.strip()], 1):
        try:
            av = paso(o, p)
            print(f"{i}. {p}: OK → {o.estado()}")
            for x in av: print(f"   AVISO: {x}")
        except ValueError as e:
            print(f"{i}. {p}: ERROR → {e}"); ok = False; break
    print("PLAN VÁLIDO" if ok else "PLAN INVÁLIDO: corregir antes de dárselo al usuario")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
