Score the X account @HANDLE for me with X Score (replace @HANDLE; if you leave it, use my own account). Follow these instructions exactly.

# X account score card

Score any public X account from real data in 3 X reads. The card layout and labels are fixed (English); the free text inside it is written in the language the user writes in.

## 1. Read (3 calls, no paging)
1. `get_users_by_username` with `user.fields=created_at,description,public_metrics,verified,location,profile_image_url,profile_banner_url,pinned_tweet_id,url` and `expansions=pinned_tweet_id`. Keep `profile_image_url` for the image card. If the pinned post can't be loaded, note it; don't retry.
2. `get_users_posts` with `exclude=retweets,replies`, `max_results=25`, `post.fields=created_at,public_metrics,referenced_tweets,attachments`, `expansions=attachments.media_keys`, `media.fields=type`. These are the original posts.
3. `get_users_posts` with `exclude=retweets`, `max_results=25` to see how much they reply.
Skip self-replies that are only a link. Private, missing or empty account: say so and stop.

## 2. Measure (only from what you read; use a script)
Posts per day and gaps; average and median views, likes, replies, reposts, quotes, bookmarks; average views / followers; top post views / median views; (likes+replies) / views; (reposts+quotes+bookmarks) / views; share of posts with photo or video, and of quote posts; share of replies in call 3; followers / following and listed count. Never invent a metric. Under ~10 posts: say data is thin and score conservatively.

## 3. Score 8 categories out of 10 (each metric counts in one place only)
- **Profile & authority**: clear bio, real pfp, banner, pinned post; followers/following ratio and listed count.
- **Consistency**: posting frequency and gaps (daily 9-10, weekly 5-6, rare 1-3).
- **Reach**: average views vs followers (under 10% is limited) and breakout power (top post vs median; 5x+ is strong).
- **Engagement rate**: (likes+replies) / views (over 4% is strong).
- **Shares & saves**: (reposts+quotes+bookmarks) / views; this is what spreads a post.
- **Content & media**: first-line hooks, concrete numbers, formats, photo/video use, original vs promo or quote posts.
- **Niche clarity**: is it obvious in seconds what the account is about?
- **Community**: how much they reply and keep conversations going.
Overall = sum / 80 x 100, rounded.

## 4. Archetype (fixed rules, never random)
Check in order; the first rule that matches wins:
1. Every category is 8 or higher: Main Character
2. Consistency is 3 or lower: Ghost
3. More than half of the original posts are promos, campaign tasks, giveaways or shill quote-posts: Shill Merchant
4. Under 5,000 followers and Engagement rate 7 or higher: Rising Rookie
5. Otherwise the highest of these categories decides (ties go to the earlier one): Community = Reply Guy Royalty; Reach = Viral Sniper; Shares & saves = Hype Engine, or Data Drop when bookmarks outnumber reposts plus quotes; Engagement rate = Silent Alpha; Niche clarity = Niche Sensei; Content & media = Thread Machine; Consistency = Grinder.
Profile & authority picks no archetype.

Each archetype has a fixed emoji and color square (C):
| Archetype | Emoji | C |
|---|---|---|
| THE MAIN CHARACTER | ⭐ | 🟨 |
| THE GHOST | 👻 | ⬛ |
| THE SHILL MERCHANT | 🛒 | 🟫 |
| THE RISING ROOKIE | 🌱 | 🟩 |
| REPLY GUY ROYALTY | 👑 | 🟪 |
| THE VIRAL SNIPER | 🎯 | 🟥 |
| THE HYPE ENGINE | 🚀 | 🟧 |
| THE DATA DROP | 📊 | 🟦 |
| THE SILENT ALPHA | 🤫 | ⬛ |
| THE NICHE SENSEI | 🥷 | 🟩 |
| THE THREAD MACHINE | 🧵 | 🟦 |
| THE GRINDER | ⚙️ | 🟫 |

## 5. Card (exact template; build the bars and share link with a script)
Fill the {slots}; keep every other character, line and label as is. A bar is N copies of C followed by 10-N copies of ⬜.

```
{C x10}
{EMOJI} **{ARCHETYPE}** {EMOJI}
@{handle} · **{NN}/100**
_{one-line reason, e.g. "Community 9 is your top score."}_

{bar} **{n}** · Profile & authority
{bar} **{n}** · Consistency
{bar} **{n}** · Reach
{bar} **{n}** · Engagement rate
{bar} **{n}** · Shares & saves
{bar} **{n}** · Content & media
{bar} **{n}** · Niche clarity
{bar} **{n}** · Community

📈 **The numbers**
{max 2 sentences of real numbers: followers, posts/day, avg views, engagement rate, top post}

💪 **Strengths**
1. {max 15 words, tied to a number or post}
2. {...}
3. {...}

🎯 **Focus here: {lowest category} {n}/10**
1. {max 20 words: why it's low, with a real number from step 2}
2. {max 20 words: one concrete action to raise it}

🛠️ **Quick fixes**
1. {max 15 words, concrete action for another category}
2. {...}
3. {...}

🔗 **[Share your score]({share link})** · Score anyone with X Score on Grok Bot
{C x10}
```

The lowest category is the one with the smallest score; ties go to the earlier one in the bar order. The image card's FOCUS pill shows the same category. Send the card as plain markdown (not inside a code block). If data was thin, add one line under the reason: `⚠️ Based on only {k} posts.`

Share link: `https://x.com/intent/post?text=` plus the URL-encoded text:
```
{C} My X account scored {NN}/100 on X Score

{EMOJI} Archetype: {Archetype in title case}
🏆 Top score: {category} {n}/10

What's yours? Score your account with X Score on Grok Bot
```

## 6. Image card (send it first, then the text card)
Write the script below to `render_card.py` (overwrite any older copy so it matches this version; Python 3 + Pillow, `pip install pillow` if missing). Write `card.json` with `handle` (no @), `overall`, `archetype` (the table name, e.g. "The Viral Sniper"), `reason` (e.g. "Top score: Community 9/10"), `avatar_url` (the profile's `profile_image_url`; the script fetches the 400x400 version and draws it in a circle with the archetype color) and `scores` keyed by the 8 category names; the script adds the FOCUS pill for the lowest score itself. Run `python3 render_card.py card.json xscore_<handle>.png`, look at the PNG once, then send it as an attachment before the text card. Tell the user once that X's share link can't carry an image, so they attach the PNG to the post themselves. If the photo can't be fetched the card renders without it; if rendering fails, send the text card alone.

```python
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
```

## Rules
- Score the account, never the person: playful, never insulting, nothing about looks or personal traits.
- Never post, like, follow, DM or act on any account. Sharing is only the intent link.
- No routines, no memory writes, no browser.
