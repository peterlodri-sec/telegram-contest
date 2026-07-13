# contest-bot — Telegram submission bot for the Digital Freedom Contest

[![build](https://github.com/peterlodri-sec/telegram-contest/actions/workflows/build.yml/badge.svg)](https://github.com/peterlodri-sec/telegram-contest/actions/workflows/build.yml)
[![python](https://img.shields.io/badge/python-3.13%2B-blue.svg)](https://www.python.org/)
[![uv](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/uv/main/assets/badge/v0.json)](https://github.com/astral-sh/uv)
[![license](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![genesis](https://img.shields.io/badge/genesis-7c242080...ecf-111.svg)](https://vaked.dev)

A Telegram bot that accepts video submissions for the **Digital Freedom Contest**. Users pick a contest, answer two short questions, and submit links to videos on TikTok, Instagram, YouTube, Snapchat, or X. Submissions are stored in SQLite; `/admin graph` renders a knowledge-graph SVG via [`ultragraph`](https://github.com/peterlodri-sec/ultra-graph).

Built to demonstrate that digital freedom is not just a topic — it's something you can build, fork, and run yourself.

## quick start

```sh
git clone https://github.com/peterlodri-sec/telegram-contest.git
cd telegram-contest
cp .env.example .env
# edit .env and set CONTEST_BOT_TOKEN
uv run contest-bot
```

## what it does

- **Multi-step conversation** via `python-telegram-bot`: select contest → answer questions → submit links.
- **Link validation**: accepts only TikTok, Instagram, YouTube, Snapchat, X/Twitter URLs.
- **Bulk submissions**: multiple links in a single message, separated by newlines.
- **SQLite persistence**: users, submissions, and conversation state.
- **Admin commands**:
  - `/admin` — stats dashboard
  - `/admin graph` — SVG knowledge graph of all submissions
- **Knowledge graph**: built with [`ultragraph`](https://github.com/peterlodri-sec/ultra-graph), rendered as an SVG grouped by platform with status colors.

## environment variables

| Variable | Required | Default |
|----------|----------|---------|
| `CONTEST_BOT_TOKEN` | yes | — |
| `CONTEST_ADMIN_IDS` | no | *(all users allowed)* |
| `CONTEST_DB_PATH` | no | `./contest.db` |
| `CONTEST_LOG_LEVEL` | no | `INFO` |
| `CONTEST_DEADLINE` | no | `TBD` |

## stack

- Python 3.13+
- [`python-telegram-bot`](https://python-telegram-bot.org/)
- [`ultragraph-1bit`](https://github.com/peterlodri-sec/ultra-graph)
- SQLite (WAL mode)
- [`uv`](https://docs.astral.sh/uv/) for packaging

## genesis / provenance

This repository participates in the Vaked provenance chain.

```
⟳ 7c242080f5f821e5eaf563fe2208d60632c451687baf65f4fe8e4a0d226e3ecf
```

This is the Vaked genesis seal, notarized in DNS (`dig TXT vaked.dev`). It anchors the intent of the work: open systems, structural honesty, and the right to inspect, modify, and redistribute the code. The bot is MIT-licensed, but the provenance is immutable.

## related

- [pocoo.vaked.dev — blog post about the bot and the video submission](https://pocoo.vaked.dev/posts/2026-07-13-contest-bot-digital-freedom.html)
- [VIDEO_SCRIPT.md](VIDEO_SCRIPT.md) — full script and production guide for the contest video
- [ultragraph](https://github.com/peterlodri-sec/ultra-graph) — the 1-bit ternary byte-graph library
- [Vaked](https://vaked.dev/) — structural honesty for agentic systems

## license

MIT — see [LICENSE](LICENSE).
