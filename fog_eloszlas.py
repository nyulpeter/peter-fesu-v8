from collections import defaultdict, Counter

FAJL = "fesu_v8.stl"

pont = defaultdict(list)
for sor in open(FAJL):
    s = sor.strip()
    if s.startswith("vertex"):
        _, x, y, z = s.split()
        pont[round(float(x), 1)].append(float(y))

hossz = Counter()
for x in sorted(pont):
    ys = pont[x]
    hossz[round(max(ys) - min(ys), 1)] += 1

print("hossz_mm darabszam")
for h, n in sorted(hossz.items()):
    print(h, n)
