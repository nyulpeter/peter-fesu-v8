pontok = set()
with open("fesu_v8.stl", encoding="utf-8", errors="ignore") as f:
    for sor in f:
        s = sor.strip()
        if s.startswith("vertex"):
            _, x, y, z = s.split()
            pontok.add((round(float(x), 1), float(y), float(z)))

print("egyedi csucsok:", len(pontok))
for p in sorted(pontok):
    if abs(abs(p[0]) - 14.0) < 0.05:
        print(p)
