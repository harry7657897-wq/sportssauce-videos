# Sports Sauce — daily auto-video runbook

Owner: Sports Sauce (@sportssauce), English sports channel. Posts go to **YouTube Shorts** (Windsor `youtube`, account `139554`)
and the **Facebook Page "Sports Sauce"** as a Reel (Windsor `facebook_organic`, account `1436529766217969`).
Instagram is disabled — do not post there. All dates/times in content follow **US Eastern time**.

## Hard rules
- **Facts:** research with WebSearch first; every number must come from a source you retrieved this run (NBA.com, ESPN, AP, Basketball-Reference…). Check arithmetic in code. Use "reportedly" for unconfirmed news. Never guess.
- **Photos:** use ONLY the photo bank in `engine/PHOTOS.md` (Wikimedia Commons, licensed). Never download or use other photos of players (no Getty, news sites, social media, AI images). Show the credit in small text on screen whenever a photo is visible, and put credits in the captions ("📸 Photo credit shown in video").
  `engine/PHOTOS.md` lists every slot with the player's name, credit, cut-outs and notes. `photos_bank/` holds NBA (Jokić, Giannis, Tatum, Jaylen Brown) and NFL (Mahomes, Kelce, Rodgers, Brady) players. Photos may show a player's OLD team — never present an old-team photo as their current team in text.
- **No date on the video**, no match footage, no league logos as graphics. Don't copy other creators' scripts.
- **Variety:** do not repeat a topic already posted (check `posted.md`). Rotate formats: news reaction, records, "stats that sound fake", milestone countdown/celebration, Guess the Player, debate.
- Only pick a topic whose players are in the photo bank (or use no player photos at all — typography-only scenes are fine).

## Pipeline (engine/)
1. `cd engine && bash setup.sh` (installs deps, downloads the voice model from GitHub).
2. Copy the closest episode file as a template (`ep_records.py` = 3-item list, `ep_wemby.py` = game recap,
   `ep_klayray.py` = milestone chase, `ep_fake3.py` = 3 surprising stats). Make a new `ep_<name>.py` with
   `NAME`, `SCENES` (id, spoken text with numbers written as words, caption text with digits), `CUES`,
   `SCENE_PHOTOS`, and `draw()`. Put photos for it in `photos_<NAME>/` (copy from the bank, with `credits.json`; cut-outs are `_<slot>_cut.png`).
3. `python3 ss2.py ep_<name> voice` → check `<name>_timing.json`; aim for 35–50 s.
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
