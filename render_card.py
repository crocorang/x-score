# X Score card renderer: python3 render_card.py card.json out.png
import json, sys, glob, io, urllib.request
from PIL import Image, ImageDraw, ImageFont
COL = {"THE MAIN CHARACTER":"#FACC15","THE GHOST":"#9CA3AF","THE SHILL MERCHANT":"#D97706",
 "THE RISING ROOKIE":"#22C55E","REPLY GUY ROYALTY":"#A855F7","THE VIRAL SNIPER":"#EF4444",
 "THE HYPE ENGINE":"#F97316","THE DATA DROP":"#3B82F6","THE SILENT ALPHA":"#9CA3AF",
 "THE NICHE SENSEI":"#10B981","THE THREAD MACHINE":"#06B6D4","THE GRINDER":"#B45309"}
CATS = ["Profile & authority","Consistency","Reach","Engagement rate","Shares & saves","Content & media","Niche clarity","Community"]
def font(size, bold=True):
    for p in glob.glob("/usr/share/fonts/**/Inter*VariableFont*.ttf", recursive=True) + glob.glob("/usr/share/fonts/**/DejaVuSans-Bold.ttf", recursive=True):
        try:
            f = ImageFont.truetype(p, size)
            try: f.set_variation_by_name("Bold" if bold else "Regular")
            except Exception: pass
            return f
        except Exception: continue
    return ImageFont.load_default()
if len(sys.argv) != 3: sys.exit("usage: python3 render_card.py card.json out.png")
d = json.load(open(sys.argv[1]))
k = d["archetype"].upper(); acc = COL.get(k) or COL.get("THE " + k) or "#A855F7"
W, H = 1200, 675
im = Image.new("RGB", (W, H), "#0E0E13"); g = ImageDraw.Draw(im)
g.rectangle([0, 0, W, 10], fill=acc); g.rectangle([0, H-10, W, H], fill=acc)
ax = 60
if d.get("avatar_url"):
    try:
        if not d["avatar_url"].lower().startswith(("http://", "https://")): raise ValueError("avatar_url must be http(s)")
        raw = None
        for u in (d["avatar_url"].replace("_normal.", "_400x400."), d["avatar_url"]):
            for _ in range(2):
                try: raw = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=10).read(); break
                except Exception: pass
            if raw: break
        av = Image.open(io.BytesIO(raw)).convert("RGB").resize((96, 96))
        m = Image.new("L", (96, 96), 0); ImageDraw.Draw(m).ellipse([0, 0, 95, 95], fill=255)
        g.ellipse([54, 34, 162, 142], fill=acc); im.paste(av, (60, 40), m); ax = 185
    except Exception as e: print("avatar skipped:", e)
g.text((ax, 45), "X SCORE", font=font(24), fill="#8A8A99")
hs = 40
while hs > 20 and g.textlength("@" + d["handle"], font=font(hs)) > 460 - ax: hs -= 2
g.text((ax, 80), "@" + d["handle"], font=font(hs), fill="white")
cx, cy, r = 230, 330, 140
g.ellipse([cx-r, cy-r, cx+r, cy+r], outline="#24242E", width=22)
g.arc([cx-r, cy-r, cx+r, cy+r], -90, -90 + 360*d["overall"]/100, fill=acc, width=22)
s = str(d["overall"]); f = font(110); w = g.textlength(s, font=f)
g.text((cx-w/2, cy-80), s, font=f, fill="white")
f2 = font(28, False); w = g.textlength("/ 100", font=f2); g.text((cx-w/2, cy+45), "/ 100", font=f2, fill="#8A8A99")
f3 = font(34); w = g.textlength(d["archetype"].upper(), font=f3)
g.text((cx-w/2, 505), d["archetype"].upper(), font=f3, fill=acc)
if d.get("reason"):
    # keep the reason inside the left panel (it must not run into the score bars at x=500)
    reason, rs = d["reason"], 22
    while rs > 16 and g.textlength(reason, font=font(rs, False)) > 420: rs -= 1
    f4 = font(rs, False)
    while len(reason) > 1 and g.textlength(reason, font=f4) > 420: reason = reason[:-2].rstrip() + "\u2026"
    w = g.textlength(reason, font=f4); g.text((cx-w/2, 555), reason, font=f4, fill="#B5B5C3")
lo = min(CATS, key=lambda c: d["scores"][c])
fl, ft = "FOCUS  ", f"{lo} {d['scores'][lo]}/10"
f5, f6 = font(22), font(22, False); w = g.textlength(fl, font=f5) + g.textlength(ft, font=f6)
g.rounded_rectangle([cx-w/2-18, 593, cx+w/2+18, 633], 20, outline=acc, width=2)
g.text((cx-w/2, 600), fl, font=f5, fill=acc); g.text((cx-w/2+g.textlength(fl, font=f5), 600), ft, font=f6, fill="white")
x0, y0, bw = 500, 70, 460
for i, c in enumerate(CATS):
    y = y0 + i*66; v = d["scores"][c]
    g.text((x0, y), c, font=font(24, False), fill="#D6D6E0")
    g.text((x0+bw+40, y+18), f"{v}/10", font=font(26), fill="white")
    g.rounded_rectangle([x0, y+34, x0+bw, y+50], 8, fill="#24242E")
    if v: g.rounded_rectangle([x0, y+34, x0+bw*v/10, y+50], 8, fill=acc)
g.text((x0, 615), "Score yours with X Score on Grok Bot", font=font(22, False), fill="#8A8A99")
im.save(sys.argv[2]); print(sys.argv[2])
