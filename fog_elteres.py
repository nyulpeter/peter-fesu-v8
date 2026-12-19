def fut(p):
    s = p.get("szoveg", "")
    d = {}
    for r in s.split(";"):
        if "=" in r:
            k, v = r.split("=", 1)
            try:
                d[k.strip()] = float(v.strip())
            except ValueError:
                pass
    m = d.get("mert_mm")
    v = d.get("vart_mm")
    if m is None or v is None or v == 0:
        return "hiányzó vagy hibás adat"
    elt = v - m
    return {"elteres_mm": round(elt, 2), "elteres_szazalek": round(100 * elt / v, 1)}
