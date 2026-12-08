import sys
p = sys.argv[1]
s = open(p).read()
a = "            s_ = text_spr(txt, 'mont', int(96 * (0.9 + 0.1 * u)), (255, 255, 255), 900, stroke=9)\n"
b = ("            sz = 96\n"
     "            s_ = text_spr(txt, 'mont', int(sz * (0.9 + 0.1 * u)), (255, 255, 255), 900, stroke=9)\n"
     "            while s_.shape[1] > W - 60 and sz > 48:\n"
     "                sz -= 8\n"
     "                s_ = text_spr(txt, 'mont', int(sz * (0.9 + 0.1 * u)), (255, 255, 255), 900, stroke=9)\n")
if a in s: s = s.replace(a, b)
s = s.replace("        y = y or 520\n", "        y = min(y or 520, 980)\n")

# 9:16: no punch-in jump cuts and no extreme close-up at the start of a part (they read as odd zooms on TikTok)
i = s.find("    if V:\n        n = int(w // SHOT)")
j = s.find("            c = lerp_cam(c, cp, k) if k < 1 else cp\n")
if i != -1 and j != -1:
    j += len("            c = lerp_cam(c, cp, k) if k < 1 else cp\n")
    s = s[:i] + ("    if V:  # 9:16: one smooth, slow push-in per scene\n"
                 "        c = np.array([c[0], c[1], c[2] * (1 + 0.06 * ease(min(u, 1)))])\n") + s[j:]
s = s.replace("    if w < 0.45:  # whip: fast pan settling on the opening frame\n", "    if w < 0.45 and not V:  # whip: fast pan settling on the opening frame (16:9 only)\n")
open(p, 'w').write(s)
