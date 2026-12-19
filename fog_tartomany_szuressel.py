FAJL = "fesu_v8.stl"
HATAR_X = 25.0

osszes = []
fogak = []
with open(FAJL, encoding="utf-8", errors="ignore") as f:
    for sor in f:
        s = sor.strip().split()
        if len(s) == 4 and s[0] == "vertex":
            x, y, z = float(s[1]), float(s[2]), float(s[3])
            osszes.append(y)
            if abs(x) <= HATAR_X:
                fogak.append(y)

print("osszes csucs Y tartomany:", round(max(osszes) - min(osszes), 2))
print("|X| <= 25 csucsok Y tartomany:", round(max(fogak) - min(fogak), 2))
print("|X| <= 25 Y_min:", round(min(fogak), 2), "Y_max:", round(max(fogak), 2))
