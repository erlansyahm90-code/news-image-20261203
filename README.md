# Thursday 3 December 2026 — One Day of World News, One Picture

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/erlansyahm90-code/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/erlansyahm90-code/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

Entry for the make.fun bounty **Sum up 3 December's world news in one image**:
https://make.fun/bounty/news-image-20261203

## The poster

A one-page newspaper front page for **Thursday 3 December 2026** —
**55 date-checked stories in 6 sections, from 27 regions**, every one of
them checked against the global wires as news of that day, built to the
format of the finished editions' prize field (see
`~/workspace/makefun/SPESIFIKASI-JUARA-NEWS-IMAGE.md`). A serif masthead
spells the date out in full over a UTC strip of the day's real event
times; **16 stories are drawn as illustrated cards** — a big lead with a
data bar and a WHY IT MATTERS line, plus 15 cards — each numbered,
carrying a status chip (OFFICIAL / CONFIRMED / REPORTED / CLAIM, legend
in the footer) and its printed sources; a world map's pins are the card
numbers; a numbered ALSO ON list (17–55) gives every remaining story
with its outlet; and a DATE CHECK panel names the day's date traps —
the stories that look like today's news but are not, starting with
Warren Buffett, who died on Tuesday 1 December: Thursday's news is
the tributes.

- **Leads** — Russian strikes kill at least 24 across Ukraine and damage
  the German embassy in Kyiv; 220+ migrants dead in a boat disaster off
  Mauritania; the world mourns Warren Buffett, 96.
- **WORLD** — Gaza's storm-flooded tents; famine warnings in the Horn of
  Africa; an EU boarding of a Russian shadow-fleet tanker; Lebanon hands
  an ex-Assad adviser to France; Syria cleared for US military aid; 122
  bodies found in Cape Town; thousands flee DR Congo toward Burundi;
  Malawi's fuel crisis; Tehran threatens regional energy hubs (CLAIM);
  Cape Town's housing crisis; two arrested in Britain over Iranian
  intelligence.
- **POLITICS** — Rubio's spillover warning; Xi's "firm support" for Kim;
  Eisenkot close to a government; the Supreme Court split on assault
  rifles; the Epstein files bill; Mexico's electoral standoff; the Pope
  and the King condemn settler church attacks; Jeffries sets the
  incoming House agenda; a judge dismisses the Maine sports case;
  Seoul's record 2027 budget; Lutnick to testify.
- **ECONOMY** — the dollar at a 19-month high; Japan's services slow;
  Britain's electric-car record; Mexico's tariff bid; Ford's recall;
  Paraguay's ex-first lady charged; Business Insider's layoffs;
  Northern Star weighs a $25.6bn gold bid; Asia stocks rise a sixth day.
- **TECH** — Huang's 12-hour grilling; China's chip shift; the Gemini
  school lawsuit; OpenAI's cyber test; Anthropic's encryption flaws;
  Canada's AI-threat warning; BBC Verify sorts the storm videos.
- **CULTURE & SPORT** — two UNESCO listings; Chile's freed athletes; the
  John Wayne airport row; the LA wildlife crossing; Spotify Wrapped;
  the Capitol tree lighting; Newcastle 2-1 Manchester United; Arsenal's
  scoring woes; the MLB lockout; Tiger Woods; the CAF awards; the
  Gaudreau plea; Yamal stars as Barcelona beat Atletico.

## How it is built

`build_image.py` (Python 3 + Pillow) draws the page and writes
`entry.png` (1024×1024, under 1 MiB). `main.py` copies that image to
`/output/entry.png`, byte-identical on every run. `NOTES.md` lists every
story with its source and date.
