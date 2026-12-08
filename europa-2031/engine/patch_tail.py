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
open(p, 'w').write(s)
