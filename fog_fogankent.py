from collections import defaultdict

# Cel: a fesu_v8.stl fogankent egy Ymin-Ymax par, szelso oszlopok nelkul.

FAJL = "fesu_v8.stl"
SZELSO_HATAR = 25.0

pontok = []
with open(FAJL, encoding="utf-8", errors="ignore") as f:
    for sor in f:
        s = sor.strip().split()
        if len(s) == 4 and s[0] == "vertex":
            pontok.append((float(s[1]), float(s[2]), float(s[3])))

oszlopok = defaultdict(list)
for x, y, z in pontok:
    if abs(x) <= SZELSO_HATAR:
        oszlopok[round(x, 1)].append(y)

print("X, Ymin, Ymax, hossz")
for x in sorted(oszlopok):
    ys = oszlopok[x]
    ymin, ymax = min(ys), max(ys)
    print(f"{x:8.1f} {ymin:9.3f} {ymax:9.3f} {ymax - ymin:8.3f}")
