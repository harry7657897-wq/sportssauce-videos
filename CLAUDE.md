# Sports Sauce — daily auto-video runbook

Owner: Sports Sauce (@sportssauce), English sports channel. Posts go to **YouTube Shorts** (Windsor `youtube`, account `139554`)
and the **Facebook Page "Sports Sauce"** as a Reel (Windsor `facebook_organic`, account `1436529766217969`).
Instagram is disabled — do not post there. All dates/times in content follow **US Eastern time**.

## Hard rules
- **Facts — re-check EVERYTHING, every run (also before any repost/reuse of an old video):** research with WebSearch first; every number must come from a source you retrieved *this run* — confirm each stat/record in **at least two independent sources** (NBA: NBA.com, ESPN, AP, Basketball-Reference; NFL: NFL.com, ESPN, AP, Pro-Football-Reference). For any "record"/"only player"/"never broken" claim, search specifically for whether it was **broken, tied or changed recently** (e.g. Bam Adebayo's 83 points in March 2026 moved Kobe's 81 to 3rd). Check current team, active/retired status and career totals of anyone named. Check arithmetic in code. Use "reportedly" for unconfirmed news. If a fact can't be confirmed, cut it or pick another topic — never guess.
- **Photos:** use ONLY the photo bank in `engine/PHOTOS.md` (Wikimedia Commons, licensed). Never download or use other photos of players (no Getty, news sites, social media, AI images). Show the credit in small text on screen whenever a photo is visible, and put credits in the captions ("📸 Photo credit shown in video").
  `engine/PHOTOS.md` lists every slot with the player's name, credit, cut-outs and notes. `photos_bank/` holds NBA (Jokić, Giannis, Tatum, Jaylen Brown) and NFL players (Mahomes, Kelce, Rodgers, Brady, Josh Allen, Lamar Jackson, Joe Burrow, Jalen Hurts, C.J. Stroud, CeeDee Lamb) plus Ja'Marr Chase, Myles Garrett, T.J. Watt, Micah Parsons, NFL legends (Jerry Rice, Emmitt Smith, Peyton Manning) NBA's Shai Gilgeous-Alexander, Austin Reaves, Jalen Brunson, Kawhi Leonard, and WNBA stars Caitlin Clark, A'ja Wilson, Sophie Cunningham (WNBA usable in NBA-slot or photo posts when WNBA news is big). Photos may show a player's OLD team — never present an old-team photo as their current team in text.
- **No date on the video**, no match footage, no league logos as graphics. Don't copy other creators' scripts.
- **Variety:** do not repeat a topic already posted (check `posted.md`). Rotate formats: news reaction, records, "stats that sound fake", milestone countdown/celebration, Guess the Player, debate.
- **Freshness:** a game-reaction video must be about each team's MOST RECENT game. Before picking one, check (2 sources) whether either team has played again since; if so, skip it and choose a fresher game or an evergreen topic. Re-check this right before posting too.
- Only pick a topic whose players are in the photo bank (or use no player photos at all — typography-only scenes are fine).

## Monetization-safe variety (owner request 2026-12-04) — MUST follow
YouTube does not monetize "inauthentic content" (template-made videos with little variation, mass-produced at scale),
and the penalty is channel-wide. The owner cannot record his voice, so every video must show clear original value
and visible variety. Before making a video, read the last 6 lines of `posted.md` and make sure the new one differs.
- **Each format has its own look** (never reuse another format's palette/layout/opening):
  | Format | Look | Voice |
  |---|---|---|
  | Stats that sound fake / Only player ever | cream light editorial, Poppins, pink/team accent (`ep_fake3.py`) | AI voice |
  | Records / milestone countdown | dark navy gradient + gold, Anton numbers, big counters (`ss2` dark style) | AI voice |
  | Statistical Twins | split screen in the two teams' colours, Barlow Condensed, "Player A / Player B" stat columns, reveal at the end | **silent** (music + on-screen text) |
  | Guess the Player | charcoal/dark bg + one neon accent, silhouette, visible countdown bar per clue | **silent** |
  | Debate / news reaction / then vs now | light bg in the main team's colours, big "THE TAKE:" card | AI voice |
  Also vary within a format: different opening line style, colour accent, layout of cards and order of scenes.
- **Silent videos:** `python3 ss2.py ep_<name> silent` (instead of `voice`) makes timing from caption reading time
  (or `DUR = {scene_id: seconds}` in the episode). Raise `music_level` to ~0.35 and add ticks/whooshes on reveals.
  Aim for at least one silent video every day (Twins or Guess the Player usually in the flex slot).
- **Original take in every video:** end with a clear, defended opinion ("The take: …" + the stat that backs it)
  that is our own analysis, then the comment question. No video may be only a list of facts.
- **Descriptions:** write 2–4 sentences of original analysis (why it matters, context, our view) — never just the script.
- **Titles:** don't reuse the same title pattern two videos in a row (e.g. not "3 … that …" twice).
- Keep quality over quantity: if a video can't meet these rules, make a different topic rather than a near-copy.

## Cut-outs must look clean
- Use `engine/cutouts.py`: `load_cut(path, height)` + `nice_sticker(img, cut, x, y, shadow_rgb)` instead of `ed.sticker`. It detects sides where the photo frame cropped the player (a hand, elbow, waist) and fades them out, so limbs never end in a hard straight line in mid-air.
- Prefer placing a cropped side against a screen edge or behind a card. If a cut-out has missing hands/ball/odd blobs (see notes in PHOTOS.md) use the photo as a **polaroid** instead.
- Look at the stills image for every scene with a cut-out before rendering; fix anything that looks chopped.

## Three daily video slots
- **NBA slot** (≈7:30 AM IST / 9 PM ET): NBA topic (news if big, else evergreen).
- **NFL slot** (≈10:30 PM IST / 12 PM ET): NFL topic. On Sun/Mon/Tue/Fri (US) prefer reactions to the latest games; other days evergreen (records, "stats that sound fake", Guess the Player, all-time debates). Use only NFL players in the photo bank, or typography-only scenes.
- **Flex slot** (≈3:00 AM IST / 4:30 PM ET): mostly **evergreen stats content** from NBA, NFL or **WNBA** (WNBA evergreen is welcome any time of year, even in the offseason). Rotate formats, never the same twice in a row (check posted.md):
  - **Statistical Twins** — "Player A vs Player B": show two anonymous stat lines that are nearly identical (same season or career, per-game or totals), let viewers guess, then reveal both players (one star + one surprise works best). Both players must be in the photo bank. Use the exact same stat definitions for both lines, from one source per league (Basketball-Reference / NBA.com, Pro-Football-Reference / NFL.com, WNBA.com / Basketball-Reference WNBA), confirmed in a second source.
  - **Stats that sound fake**, **records that may never be broken**, **"only player ever"** stats, **career milestone countdowns**, **then vs now** comparisons, **Guess the Player from 3 stats**.
  - Avoid the league already used by today's NBA/NFL videos when possible; a big breaking story can still take this slot.

## Daily Facebook photo posts (2 a day, one run)
- Make each post with **`engine/post.py`** (news style, like ESPN/B-R/EssentiallySports graphics; the Sports Sauce logo badge is added top-right automatically). Read its docstring. Templates:
  - `headline` — full-bleed player photo, dark fade, huge condensed uppercase headline with the key phrase in the accent colour + a sub-line (e.g. "LOST 7 STRAIGHT / BLEW DOUBLE-DIGIT LEADS IN 4 OF 7").
  - `boxed` — headline lines on white boxes over the photo (game results: "X BEAT Y 37-20 / TO MOVE TO 8-3").
  - `quote` — photo + white quote panel, name tag in team colour + context line. **Quote must be exact, short (under ~25 words), from a named reliable source, and verified in 2 sources**; say "(via OUTLET)" in context when it came from an interview/report.
  - `list` — scoreboard/ranking list (streaks, top games, odds-style tables) with a player cut-out on the right.
  - `split` — two players side by side + headline (trade rumours, debates, matchups).
- Daily mix: one **NBA** + one **NFL** post, built for **engagement (comments, shares, follows) — NOT plain match results, scores or odds.** Owner's request (2026-12-02).
  Use the engagement templates in `engine/post.py`, rotating so the same format never runs twice in a row (check posted.md):
  - `versus` — "This or That" / "Who would you build around?" / "Better career?" with two bank players and a short verified stat under each.
  - `take` — Hot take / "Unpopular opinion" / "Agree or disagree?" — a debatable opinion (clearly an opinion, not a false fact) with the supporting stat in the caption.
  - `list` — "Rank these" / "Name a better top 5" / all-time records, with a question asking fans to rank or fill the gap.
  - `grid` — 3–4 players: "Pick one to start a franchise", "Rank these 4", "Start / Bench / Cut" (3 players, `labels`), "Who's the odd one out?".
  - `stat` — "Stat that sounds fake": one giant verified number + what it means, with a cut-out.
  - `take` and `versus` also cover: "Overrated or underrated?", "Unpopular opinion", "Finish the sentence…", "Better duo?", "Would you rather…" (set `tag`/`cta`).
  - **No Guess the Player in photo posts** — that format is done in the videos.
  - `quote` — only for a big viral quote that sparks debate.
  - Fresh news can be the hook (e.g. a big night → "Is he a top-5 player right now?" as a `take`/`versus`), but the post asks fans for an opinion instead of reporting a score.
  - Questions must be genuine and specific ("Who's your pick and why?"). Avoid engagement-bait phrasing Facebook demotes: "Like for X / Share for Y", "Tag 3 friends", "Comment YES".

- **No team or league logos**, no other outlets' graphics or photos — only photo-bank photos with credits. Never show a player in a photo whose team contradicts the headline (photos may be old-team: prefer close-ups where the jersey matters less, or say "former").
- Same fact rules as videos. Look at each PNG before posting. Save as `posts/<slug>.png` on the `videos` branch, push, then post with Windsor `facebook_organic` `create_photo_post` (account `1436529766217969`) using `image_url` = `https://raw.githubusercontent.com/harry7657897-wq/sportssauce-videos/videos/posts/<slug>.png`:
  post #1 right away (≈9:30 AM ET); post #2 with `scheduled_publish_time` ≈ 5:30 PM ET the same US day (UTC ISO 8601).
- Caption: hook line, the verified facts, a question to drive comments, "Follow Sports Sauce for more", photo credit, 3–6 hashtags. Log both in posted.md.

## Pipeline (engine/)
1. `cd engine && bash setup.sh` (installs deps, downloads the voice model from GitHub).
2. Copy the closest episode file as a template (`ep_records.py` = 3-item list, `ep_wemby.py` = game recap,
   `ep_klayray.py` = milestone chase, `ep_fake3.py` = 3 surprising stats). Make a new `ep_<name>.py` with
   `NAME`, `SCENES` (id, spoken text with numbers written as words, caption text with digits), `CUES`,
   `SCENE_PHOTOS`, and `draw()`. Put photos for it in `photos_<NAME>/` (copy from the bank, with `credits.json`; cut-outs are `_<slot>_cut.png`).
3. `python3 ss2.py ep_<name> voice` (or `silent` for no-narration formats) → check `<name>_timing.json`; aim for 35–50 s.
4. `python3 ss2.py ep_<name> stills 2 6 10 …` → **look at `<name>_stills.png`** and fix overlaps/overflow before rendering.
5. `python3 ss2.py ep_<name> render /tmp/out.mp4`, then two-pass loudnorm to −14 LUFS (see below). Check duration 3–90 s, 1080x1920.
6. Copy to `videos/<slug>.mp4`, commit, `git -c push.negotiate=true push origin videos`.
   Public URL: `https://raw.githubusercontent.com/harry7657897-wq/sportssauce-videos/videos/videos/<slug>.mp4`
7. Post: Windsor `execute_action` youtube `upload_video` (public, category_id "17", made_for_kids false, title ≤100 chars ending in `#shorts`, description with stats, question, follow line, sources, photo credits, hashtags, tags) and facebook_organic `create_reel` (description with hook, stats, question, photo credit, hashtags).
   If YouTube says rate-limited: wait 2 min, retry once; if still failing, skip YouTube for this run and note it.
8. Append a line to `posted.md` (date ET, slug, title, YouTube id, Facebook post id), commit and push.

Loudnorm (two-pass):
```
J=$(ffmpeg -hide_banner -i in.mp4 -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
# feed measured_I/TP/LRA/thresh/offset into a second pass with linear=true, -c:v copy -c:a aac -b:a 192k
```

Style: light editorial (cream dotted background, Poppins ExtraBold titles with coloured highlight boxes, white-outlined cut-out stickers, polaroids with tape, cards, punch-in numbers, lofi music, word-by-word captions). Pick accent colours from the teams involved.
