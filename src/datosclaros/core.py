"""DatosClaros: perfil determinista de un CSV, sin framework."""
import csv, io, re, statistics
from collections import Counter
from datetime import datetime

def parse_numero(s):
    s = s.strip().replace("€", "").replace("$", "").strip()
    if not s:
        return None
    if re.fullmatch(r"-?\d{1,3}(\.\d{3})+(,\d+)?", s):
        s = s.replace(".", "").replace(",", ".")
    elif re.fullmatch(r"-?\d+,\d+", s):
        s = s.replace(",", ".")
    try:
        return float(s)
    except ValueError:
        return None

def es_fecha(s):
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y"):
        try:
            datetime.strptime(s.strip(), fmt); return True
        except ValueError:
            pass
    return False

def _outliers(valores):
    if len(valores) < 4:
        return []
    q = statistics.quantiles(valores, n=4)
    iqr = q[2] - q[0]
    if iqr == 0:
        return []
    lo, hi = q[0] - 1.5 * iqr, q[2] + 1.5 * iqr
    return sorted(v for v in valores if v < lo or v > hi)

def profile_csv(texto):
    filas = [f for f in csv.reader(io.StringIO(texto)) if any(c.strip() for c in f)]
    if not filas:
        return {"filas": 0, "columnas": [], "duplicados": 0}
    cabecera, datos = filas[0], filas[1:]
    duplicados = len(datos) - len({tuple(f) for f in datos})
    columnas = []
    for i, nombre in enumerate(cabecera):
        vals = [(f[i] if i < len(f) else "").strip() for f in datos]
        nulos = sum(1 for v in vals if not v)
        presentes = [v for v in vals if v]
        nums = [parse_numero(v) for v in presentes]
        if presentes and all(n is not None for n in nums):
            tipo = "numero"
        elif presentes and all(es_fecha(v) for v in presentes):
            tipo = "fecha"
        elif not presentes:
            tipo = "vacia"
        else:
            tipo = "texto"
        col = {"nombre": nombre, "tipo": tipo, "nulos": nulos,
               "unicos": len(set(presentes)),
               "ejemplos": list(dict.fromkeys(presentes))[:3]}
        if tipo == "numero" and nums:
            col.update(min=min(nums), max=max(nums),
                       media=round(statistics.fmean(nums), 4),
                       outliers=_outliers(nums))
        if tipo == "texto" and presentes:
            col["mas_comun"] = Counter(presentes).most_common(1)[0][0]
        columnas.append(col)
    return {"filas": len(datos), "columnas": columnas, "duplicados": duplicados}

def render_markdown(p):
    out = [f"# Perfil del CSV", "", f"- Filas: {p['filas']}  - Columnas: {len(p['columnas'])}  - Filas duplicadas: {p['duplicados']}", ""]
    for c in p["columnas"]:
        linea = f"- **{c['nombre']}** ({c['tipo']}): nulos {c['nulos']}, únicos {c['unicos']}"
        if c["tipo"] == "numero" and "min" in c:
            linea += f", rango {c['min']}–{c['max']}, media {c['media']}"
            if c["outliers"]:
                linea += f", ⚠️ outliers {c['outliers']}"
        if c.get("mas_comun"):
            linea += f", más común: {c['mas_comun']}"
        out.append(linea)
    return "\n".join(out)
