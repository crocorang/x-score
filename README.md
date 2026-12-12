# x-score

**Live site:** [crocorang.github.io/x-score](https://crocorang.github.io/x-score/)  
**Try it free:** [X Score Grok Bot template](https://x.ai/bot/rOLfgjEovpDiHiG4sBBoo)

A fun 0 to 100 score card for any public X account, plus the prompts that produce it and the script that draws the image.

It scores 8 categories out of 10 (profile and authority, consistency, reach, engagement rate, shares and saves, content and media, niche clarity, community), adds them up to an overall score, and assigns one of 12 archetypes from fixed rules (never random). Everything is computed from real public data: the profile and about 25 recent posts.

This repo is not a running service. It holds the instructions and the renderer:

```
prompts/short-prompt.md   copy-paste prompt (fits one X post plus two replies) for Grok
prompts/full-spec.md      the complete spec: data reads, metrics, scoring, archetype rules, card text template, share link
render_card.py            draws the 1200x675 image card (Python 3 + Pillow)
examples/sample.json      sample input (a made-up account)
examples/sample_card.png  the card rendered from it
```

![sample card](examples/sample_card.png)

## Use the prompt

1. Open `prompts/short-prompt.md`, replace `@HANDLE` with the account to score.
2. Paste the three parts into Grok as one message.

`prompts/full-spec.md` is the long version for an agent that can read X data with tools (it expects calls like `get_users_by_username` and `get_users_posts`, so adapt the "Read" step to whatever tool names your agent has).

## Render a card

```bash
pip install pillow
python3 render_card.py examples/sample.json my_card.png
```

Input JSON fields:

| field | meaning |
|---|---|
| `handle` | account name, no `@` |
| `overall` | 0 to 100, sum of the 8 scores / 80 x 100, rounded |
| `archetype` | one of the 12 names, e.g. `The Viral Sniper` (sets the color) |
| `reason` | short line under the archetype |
| `scores` | the 8 categories, each 0 to 10 (names in `render_card.py`) |
| `avatar_url` | optional. If set, the script downloads the image from that URL and draws it in a circle |

The FOCUS pill is chosen automatically from the lowest score. Fonts: Inter if installed, otherwise DejaVu Sans Bold, otherwise Pillow's default.

## Archetype rules (first match wins)

1. All categories 8 or higher: Main Character
2. Consistency 3 or lower: Ghost
3. More than half the posts are promos or shills: Shill Merchant
4. Under 5,000 followers and engagement 7 or higher: Rising Rookie
5. Otherwise the top-scoring category decides (Community: Reply Guy Royalty, Reach: Viral Sniper, Shares and saves: Hype Engine or Data Drop, Engagement: Silent Alpha, Niche: Niche Sensei, Content: Thread Machine, Consistency: Grinder)

## Fair use

Score the account, not the person. Keep it playful. The prompts never post, like, follow or DM anything on anyone's behalf.

Built by [Sennin](https://sennin.me). More crypto tools: [Sennin Terminal](https://terminal.sennin.me).

## License

MIT, see `LICENSE`.
