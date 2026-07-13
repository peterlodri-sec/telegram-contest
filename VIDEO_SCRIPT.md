# Digital Freedom Contest — Video Script

**Creator:** Peter Lodri (`@peterlodri_sec`)
**Concept:** The bot is the submission — meta, personal, open
**Runtime:** ~120s (full) / 30-60s (shorts)

---

## Full Script (~2 min for YouTube)

### 1. Hook (0:00-0:08) — Terminal Open

| Shot | Audio | Visual |
|------|-------|--------|
| **Close-up:** laptop screen, terminal visible | *typing sounds, then silence* | Cursor blinks next to `uv run contest-bot` |
| **Pull back:** you at the desk, lit naturally | You: "This bot collected your submission." | Bot starts, /start message appears |
| **Cut to:** phone showing Telegram chat flow | "I built it in 20 minutes. It's open source." | Message: "Select a contest" → submission confirmed |
| **Look at camera** | "The bot *is* my submission." | Hard cut to black for 0.5s |

> **Frame:** Chest-up, camera at eye level. Warm but not soft lighting. Desk visible but clean.

### 2. The Build (0:08-0:35) — Why Open Source

| Shot | Audio | Visual |
|------|-------|--------|
| **Screen recording:** VSCode, file tree | You (VO): "Nine hundred lines of Python. SQLite. `python-telegram-bot`. A knowledge graph built on my own byte-graph library." | Scrolling through `graph.py`, `handlers.py` |
| **Split screen:** code left, /admin SVG right | "Anyone can fork this on GitHub, change the questions, change the contest, run their own." | `/admin graph` renders — the SVG knowledge graph appears |
| **You at camera** | "That's digital freedom you can touch. Not a manifesto. A repo." | Subtle smile, then serious |

> **Energy:** Technical but not lecturing. You're showing a craft, not giving a tutorial.

### 3. Personal Anchor (0:35-1:05) — Why This Matters

| Shot | Audio | Visual |
|------|-------|--------|
| **You at camera, slower pace** | "I'm from Tatabánya, Hungary." | [Text overlay: *Tatabánya, Hungary*] |
| **Cut to:** B-roll of Tatabánya (street, architecture) or a photo of the town | "This is a mining town an hour west of Budapest. Not a tech hub. Not a startup capital." | Archival feel, slightly desaturated |
| **Back to you** | "My grandfather grew up in a country where you couldn't just publish what you thought. Where the state decided what you could read, what you could say, what you could build." | Hold eye contact with camera |
| **Transition** | "That wasn't ancient history. That was *his* lifetime. It's *my* lifetime, just one generation removed." | Slow zoom in, very subtle |

> **Key moment.** This is the emotional anchor. Don't rush it. Let the silence between sentences land.

### 4. The Loop (1:05-1:30) — What You Actually Build

| Shot | Audio | Visual |
|------|-------|--------|
| **Screen recording:** ultragraph GitHub repo / viz | You (VO): "What do I actually build? Loops. Self-improving systems." | `ultragraph_svg()` rendering a byte-graph |
| **Montage:** ultrawhale, kompress, LoopKit READMEs flashing | "Ultragraph — a byte-graph that *is* a 1-bit LLM. Kompress — teaching models to compress their own context. Ultrawhale — an agent that builds itself." | Fast cuts, each repo/readme visible for ~1s |
| **Pause on:** vaked.dev homepage | "And Vaked." | The Vaked seal / architecture diagram |
| **You at camera, leaning in** | "Vaked mathematically proves that an AI agent cannot exceed its granted authority — before it runs. Not a promise. A mathematical proof, enforced by the kernel." | |

> **Tone shift:** Back to energetic, excited about the craft. You're an engineer showing your work.

### 5. The Thread (1:30-1:45) — Freedom + Proof

| Shot | Audio | Visual |
|------|-------|--------|
| **You at camera, both hands visible (gesturing)** | "I realized something building all of this. Digital freedom isn't just about being free *from* surveillance or censorship." | |
| **Cut to:** terminal, a permission denied error | "It's about being free *to* build, to iterate, to improve — *without* breaking the systems everyone depends on." | |
| **Back to you** | "Freedom without accountability is anarchy. And accountability without freedom is just control. You need *both*. That's what Vaked is. That's what open source is. That's what this contest should be about." | |

> **This is the thesis of the video.** Everything builds to this one idea.

### 6. Call to Action (1:45-2:00)

| Shot | Audio | Visual |
|------|-------|--------|
| **You at camera, relaxed** | "So submit your video. Tell your story. Hit that 10K views." | |
| **Screen recording:** terminal, `git clone` | "But also: fork this bot. Change it. Run your own contest. Build something that didn't exist yesterday." | `git clone https://github.com/peterlodri-sec/telegram-contest` being typed |
| **Look at camera, slight smile** | "That's digital freedom. Go build it." | Bot message appears: *"Submission received. Good luck! 🍀"* |
| **Fade to black** | | Text: *"@peterlodri_sec · github.com/peterlodri-sec"* |

---

## Platform Cuts

### TikTok / Instagram Reels / YouTube Shorts (30s)

Delete sections 2 and 4 entirely. Structure:

| Time | Content |
|------|---------|
| 0-5s | Hook: "This bot collected your submission. It IS my submission." (Open terminal) |
| 5-12s | "I built it in 20 minutes. Open source. Nine hundred lines of Python." (code scroll) |
| 12-22s | "I'm from Tatabánya, Hungary. My grandfather grew up in a country where you couldn't publish freely. That's one generation away." (photo of town + you at camera) |
| 22-28s | "Fork the bot. Change it. Build your contest. That's digital freedom." (git clone) |
| 28-30s | Text overlay: *@peterlodri_sec · link in bio* |

**Shorts-specific:** Use fast cuts, text overlays every 3s, trending audio under the VO (lower volume, don't compete with voice).

### X / Twitter (45-60s)

Keep sections 1, 3, 5, 6. Skip the technical montage. Lean into the thesis:

| Time | Content |
|------|---------|
| 0-8s | Hook (bot is the submission) |
| 8-25s | Personal anchor (Tatabánya, censorship memory) |
| 25-45s | Thesis (freedom vs accountability, both needed) |
| 45-60s | CTA + fork link |

**X-specific:** First line of the post must be the hook as text. The video is secondary — the tweet text carries the weight.

### Snapchat Spotlight (30-60s)

Same as Reels cut but with *more* text overlays (Snapchat users often watch without sound). Every 3-5s needs a text element explaining what's happening.

---

## Production Guide

### Software Stack (all free tiers)

| Tool | Use | Why |
|------|-----|-----|
| **DaVinci Resolve** | Main editing (YouTube long version) | Best free editor, pro color grading, Fairlight audio |
| **CapCut Desktop** | Shorts / Reels / TikTok cuts | Built-in templates that match platform aspect ratios, auto-captions |
| **OBS Studio** | Screen recording + webcam capture | Free, high quality, can record screen+camera simultaneously |
| **Telegram Desktop** | Capture bot chat flow on screen | Native app, clean UI, dark mode looks best on camera |

### Alternative (simpler)

If DaVinci feels heavy:

| Tool | Use |
|------|-----|
| **CapCut Desktop** | Does everything: edit, captions, export for all platforms |
| **OBS** | Still need this for screen/webcam capture |
| **Canva Video** | Browser-based alternative if you want templated intros/outros |

### Recording Setup

| Element | Recommendation |
|---------|---------------|
| **Camera** | iPhone on a tripod at eye level. Back camera (not selfie) if possible — better quality. Use EpocCam / Continuity Camera as a webcam. |
| **Lighting** | Face a window (natural light). Or one softbox/key light at 45°. Avoid overhead lights — they cast shadows under eyes. |
| **Audio** | Phone's mic is fine in a quiet room. Or AirPods. Avoid echos — sit away from bare walls. If possible, clap-sync audio in post. |
| **Background** | Desk + laptop + maybe a bookshelf or plants. Clutter adds personality — just frame it deliberately. A blank wall is worse than a messy shelf. |
| **Screen recording** | OBS at 1080p 30fps. Dark mode terminal + code. Cursor highlight enabled. Record screen+camera PIP in one take to save editing time. |

### Editing Checklist (per platform)

**YouTube (2 min):**
- [ ] Clean audio: -3dB VO, remove background noise (Resolve: Fairlight → Voice Isolation)
- [ ] Captions for first 30s (retention drops without them)
- [ ] End screen with subscribe / GitHub link
- [ ] Description: short hook + "Fork the bot: [link]" + timestamps

**TikTok/Reels (30s):**
- [ ] Auto-captions (CapCut does this natively)
- [ ] Text overlay: key words on screen during hook
- [ ] Vertical 9:16 export
- [ ] Trending low-volume background music (CapCut library)
- [ ] Post with a trending sound if possible

**X/Twitter (45-60s):**
- [ ] Square 1:1 or vertical 9:16
- [ ] Tweet text must stand alone (hook in first sentence)
- [ ] No background music (X users watch on desktop without sound less often)

**Snapchat Spotlight:**
- [ ] Text EVERY 3s (assume muted viewing)
- [ ] 9:16 vertical
- [ ] Hashtag #DigitalFreedomContest in the caption

### Filming Flow (minimize reshooting)

1. **Record screen + PIP in one OBS take** — narrate the whole hook section live while typing. This saves editing screen-to-face cuts.
2. **Record B-roll separately** — open the files and scroll through code, graph, READMEs. Just 30s each. You'll cut them in.
3. **Record the personal section** — sit, look at camera, deliver the Tatabánya story. 3-4 takes. Pick the best one.
4. **Record the thesis + CTA** — same position as step 3. Keep the energy slightly higher for the CTA.

Total filming time: ~45 minutes. Editing: 2-3 hours for YouTube version, 30 min per platform cut.

### Upload Checklist

- [ ] Caption includes @username (Telegram verification requirement)
- [ ] Bio or About section has @username visible (backup verification)
- [ ] Video description on YouTube: link to bot GitHub repo
- [ ] All links collected → one message to the contest bot
