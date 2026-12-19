import os

def fut(p):
    fn = p.get("fajl", "")
    if not os.path.exists(fn):
        return "nincs ilyen fájl: " + fn
    db = 0
    with open(fn, encoding="utf-8", errors="ignore") as f:
        for sor in f:
            if sor.strip().startswith("facet"):
                db += 1
    return {"bajt": os.path.getsize(fn), "haromszogek": db}
