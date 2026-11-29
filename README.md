# The World Today — Sunday 29 November 2026

[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![Rank](https://make.fun/badge/news-image-20261129/sholaah/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![Reward](https://make.fun/badge/news-image-20261129/sholaah/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

A one-image summary of Sunday 29 November 2026's world news, in the style of
an Economist cover: a cream page, a red "THE WORLD TODAY" masthead, and the
date printed huge so the day is unmistakable.

Twelve stories, led by the Gulf — Iran's army chief saying the Strait of
Hormuz "will remain closed", a tanker on fire in the strait, fighting in
Yemen — then Spain's general election, Taiwan's local elections, Israel's
unity-government offer, the school blast in Afghanistan, the Los Angeles
earthquake, the cyberattack on Britain's DWP, record Black Friday spending,
Bitcoin below $60,000, El Niño floods in Ecuador, the Cairo tanker fire, and
OPEC+ meeting today on 2027 quotas (no decision yet). Every label sticks to
what was reported that day; nothing is invented and no outcome is claimed
for the OPEC+ meeting.

## Build

```sh
python3 build_image.py   # renders entry.png (1024x1024, deterministic)
```

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py   # copies entry.png to the output dir
```

`main.py` uses only the Python standard library and only copies the
pre-rendered `entry.png` — it draws nothing.
