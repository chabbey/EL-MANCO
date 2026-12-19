#!/usr/bin/env python3
"""Dédalo · ingesta de crafteos de la comunidad.

Fichas de receta (recetas/*.json) + observaciones (observaciones.csv)
-> probabilidades con intervalo de Wilson al 90% e intentos esperados.
Ver METODO.md.
"""
import argparse, csv, datetime, json, math, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RECETAS = os.path.join(AQUI, "recetas")
OBS = os.path.join(AQUI, "observaciones.csv")
CAMPOS = ["fecha", "mecanica", "objeto", "resultado", "intentos", "aciertos", "aprox", "version", "fuente"]
OBLIGATORIOS = ["id", "nombre", "fuente", "uso", "base", "pasos", "resultado", "estado"]
ESTADOS = {"Confirmado", "Calculado", "Rango", "Condicional", "Pendiente"}
Z90 = 1.6449


def leer_obs():
    if not os.path.exists(OBS):
        return []
    with open(OBS, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def wilson(k, n, z=Z90):
    if n == 0:
        return (0.0, 1.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, c - h), min(1.0, c + h))


def intentos(p):
    """Media y p90 de intentos hasta el primer acierto (geométrica)."""
    if p <= 0:
        return (math.inf, math.inf)
    if p >= 1:
        return (1, 1)
    return (1 / p, math.ceil(math.log(0.1) / math.log(1 - p)))


def agrupar(obs, mecanica=None):
    g = {}
    for o in obs:
        if mecanica and o["mecanica"] != mecanica:
            continue
        clave = (o["mecanica"], o["resultado"])
        e = g.setdefault(clave, {"n": 0, "k": 0, "fuentes": set(), "aprox": False, "versiones": set()})
        e["n"] += int(o["intentos"])
        e["k"] += int(o["aciertos"])
        e["fuentes"].add(o["fuente"])
        e["versiones"].add(o["version"])
        e["aprox"] |= o["aprox"] == "1"
    return g


def fmt_int(x):
    return "∞" if x == math.inf else f"{x:.1f}" if isinstance(x, float) else str(x)


def linea_estimacion(clave, e):
    mec, res = clave
    n, k = e["n"], e["k"]
    p = k / n if n else 0
    lo, hi = wilson(k, n)
    media, p90 = intentos(p)
    _, p90_pes = intentos(lo)
    etiqueta = "Calculado" if n >= 30 and k >= 3 else "Rango"
    return (f"{mec} | {res}\n"
            f"   {k}/{n} = {p:.1%}  (90%: {lo:.1%}-{hi:.1%})  [{etiqueta}{', aprox' if e['aprox'] else ''}]\n"
            f"   intentos: media {fmt_int(media)}, p90 {fmt_int(p90)} (pesimista p90 {fmt_int(p90_pes)})\n"
            f"   versiones {', '.join(sorted(e['versiones']))} · {len(e['fuentes'])} fuente(s)")


def cmd_observar(a):
    if a.aciertos > a.intentos or a.intentos <= 0:
        sys.exit("intentos debe ser > 0 y aciertos <= intentos")
    nuevo = not os.path.exists(OBS)
    with open(OBS, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=CAMPOS)
        if nuevo:
            w.writeheader()
        w.writerow({"fecha": a.fecha or datetime.date.today().isoformat(), "mecanica": a.mecanica,
                    "objeto": a.objeto or "", "resultado": a.resultado, "intentos": a.intentos,
                    "aciertos": a.aciertos, "aprox": "1" if a.aprox else "0",
                    "version": a.version, "fuente": a.fuente})
    print("Observación guardada.")


def cmd_estimar(a):
    g = agrupar(leer_obs(), a.mecanica)
    if not g:
        print("Sin observaciones.")
        return
    for clave in sorted(g):
        print(linea_estimacion(clave, g[clave]))


def cargar_recetas():
    out = {}
    if not os.path.isdir(RECETAS):
        return out
    for fn in sorted(os.listdir(RECETAS)):
        if fn.endswith(".json"):
            with open(os.path.join(RECETAS, fn), encoding="utf-8") as f:
                out[fn] = json.load(f)
    return out


def cmd_validar(a):
    errores = 0
    for fn, r in cargar_recetas().items():
        fallos = [c for c in OBLIGATORIOS if c not in r]
        if r.get("estado") not in ESTADOS:
            fallos.append(f"estado inválido: {r.get('estado')}")
        for c in ("url", "autor", "fecha", "version", "tipo"):
            if not r.get("fuente", {}).get(c):
                fallos.append(f"fuente.{c} vacío")
        for p in r.get("pasos", []):
            if p.get("suerte") and not p.get("mecanica"):
                fallos.append(f"paso {p.get('n')}: de suerte sin 'mecanica'")
        print(f"{fn}: {'OK' if not fallos else '; '.join(fallos)}")
        errores += len(fallos)
    sys.exit(1 if errores else 0)


def cmd_ficha(a):
    for fn, r in cargar_recetas().items():
        if r.get("id") != a.id:
            continue
        print(f"{r['nombre']}  [{r['estado']}]\nFuente: {r['fuente']['autor']} · {r['fuente']['fecha']} · {r['fuente']['version']}\n{r['fuente']['url']}\n")
        obs = leer_obs()
        for p in r["pasos"]:
            print(f"{p['n']}. {p['accion']}" + ("  ← SUERTE" if p.get("suerte") else ""))
            if p.get("busca"):
                print(f"   busca: {p['busca']}")
            if p.get("suerte"):
                g = agrupar(obs, p["mecanica"])
                hit = {k: v for k, v in g.items() if k[1] == p["busca"]}
                for clave, e in hit.items():
                    print("   " + linea_estimacion(clave, e).replace("\n", "\n   "))
                if not hit:
                    print("   sin observaciones para este resultado (Pendiente)")
        return
    sys.exit(f"No hay ficha con id {a.id}")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    sp = ap.add_subparsers(dest="cmd", required=True)
    o = sp.add_parser("observar")
    o.add_argument("--mecanica", required=True)
    o.add_argument("--resultado", required=True)
    o.add_argument("--intentos", type=int, required=True)
    o.add_argument("--aciertos", type=int, required=True)
    o.add_argument("--version", required=True)
    o.add_argument("--fuente", required=True)
    o.add_argument("--objeto")
    o.add_argument("--fecha")
    o.add_argument("--aprox", action="store_true")
    o.set_defaults(f=cmd_observar)
    e = sp.add_parser("estimar")
    e.add_argument("--mecanica")
    e.set_defaults(f=cmd_estimar)
    sp.add_parser("validar").set_defaults(f=cmd_validar)
    fi = sp.add_parser("ficha")
    fi.add_argument("id")
    fi.set_defaults(f=cmd_ficha)
    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
