from collections import defaultdict

# Cel: a fesu_v8.stl fogainak csucsai X szerint, a szelso (elhibas) oszlopok nelkul.
# A Z-ertekeket is kiirjuk, hogy latszodjon, a fogcsucsok es a gerinc kulonbozik-e.

FAJL = "fesu_v8.stl"
SZELSO_HATAR = 25.0  # |X| ennel nagyobb oszlopot kihagyunk

def olvas(nev):
    pontok = []
    with open(nev, encoding="utf-8", errors="ignore") as f:
        for sor in f:
            s = sor.strip().split()
            if len(s) == 4 and s[0] == "vertex":
                pontok.append((float(s[1]), float(s[2]), float(s[3])))
    return pontok

pontok = olvas(FAJL)
print("csucsok szama:", len(pontok))
z_szintek = sorted(set(round(z, 2) for _, _, z in pontok))
print("kulonbozo Z-szintek:", len(z_szintek), z_szintek)

oszlopok = defaultdict(list)
for x, y, z in pontok:
    if abs(x) <= SZELSO_HATAR:
        oszlopok[round(x, 1)].append((y, z))

print("X, csucsok, Ymin, Ymax, tartomany, Zmin, Zmax")
for x in sorted(oszlopok):
    adat = oszlopok[x]
    ys = [a for a, _ in adat]
    zs = [b for _, b in adat]
    ymin, ymax = min(ys), max(ys)
    print(f"{x:8.1f} {len(adat):5d} {ymin:9.3f} {ymax:9.3f} {ymax - ymin:8.3f} {min(zs):7.2f} {max(zs):7.2f}")
