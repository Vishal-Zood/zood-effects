# ZOOD Effects: 55 video effects for Claude

Drop your talking-head video into Claude Code, type `/zood-effects` and the name of an effect. Claude does the edit. No editing app needed.

By **Vishal Zood** ([@vishalzood_](https://instagram.com/vishalzood_)). Every preview below is my AI clone, and every effect on it was added by Claude.

![Ten of the effects on my AI clone](assets/demo.gif)

## All 55 effects

![All 55 effects and the 4 caption styles on my AI clone](assets/preview.jpg)

## Install

Open the Terminal app and paste this:

```bash
git clone https://github.com/vishal-zood/zood-effects ~/.claude/skills/zood-effects
```

On Windows (PowerShell), use `$HOME\.claude\skills\zood-effects` as the folder.

Or download the ZIP from this page, unzip it, name the folder `zood-effects` and move it into `~/.claude/skills/`.

Then restart Claude Code.

## Use it

1. Open Claude Code.
2. Drag your video into the chat.
3. Type what you want:

```
/zood-effects orbit from 3 to 6 seconds
/zood-effects backdrop-word VIRAL when I say "viral"
/zood-effects captions
/zood-effects full edit
```

The first time, Claude sets itself up (a few minutes) and asks for your name and Instagram handle, so the profile cards show **you**. It needs `ffmpeg` and Python 3.10 or newer, and helps you install them if they are missing.

Your original video is never changed. The finished one is saved next to it.

## What you get

- **55 effects** that follow your face. Big words and cards go behind your head.
- **Smooth 60 fps.** 24, 25 and 30 fps clips are converted with real in-between frames, so the motion doesn't look laggy.
- **Light-wall mode** for white and pale backgrounds, so text and glass stay readable.
- **Word-by-word captions** in 4 styles: `clean`, `bold`, `pill` and `grey`.
- **Pause trimming** and quiet **sound effects**. No background music is added.
- **109 brand logos** for `logo-link`.

## The effects

| # | Type this | What happens |
|---|---|---|
| 1 | `noise` | Reels pile up behind your head |
| 2 | `lineup` | Numbered tiles fan out above your head |
| 3 | `locked-on` | Brackets lock onto your face and the camera follows you |
| 4 | `orbit` | Your reels circle your head, behind you at the top |
| 5 | `lean-in` | A quick punch-in on one word |
| 6 | `backdrop-word` | A giant word drops in behind you |
| 7 | `spotlight` | Kill the lights, keep you lit |
| 8 | `the-bill` | Your instructions print out like a receipt |
| 9 | `moody` | A moody colour grade |
| 10 | `swipe` | A before and after slider |
| 11 | `todo` | A checklist beside your head that ticks off as you talk |
| 12 | `comment-box` | An Instagram comment types itself and posts |
| 13 | `tap` | A Follow button flips to Following |
| 14 | `pause-point` | Freeze frame with a hand-drawn arrow |
| 15 | `uninstall` | A glitchy uninstall bar breaks the frame |
| 16 | `reel-frame` | Your video shrinks into a reel card |
| 17 | `shortcut-rain` | Keyboard keys rain down behind you |
| 18 | `reject-stamp` | A big red stamp slams down |
| 19 | `countdown-flip` | A 3, 2, 1 flip clock above your head |
| 20 | `rabbit-hole` | The room tunnels away behind you |
| 21 | `cover-star` | You become a magazine cover |
| 22 | `scribble` | Marker doodles draw themselves around you |
| 23 | `glass-widgets` | Frosted glass widgets and mini artifacts float around your head |
| 24 | `red-collage` | Black and white you, a giant red word behind, three lines slam in |
| 25 | `split-headline` | A headline card slides down and pushes you to the bottom half |
| 26 | `pastel-word` | Lavender room, a giant word behind you, a profile card gets followed |
| 27 | `check-pills` | Grid-paper room, your reels pinned behind you, blue pills get clicked |
| 28 | `timeline` | A dark red film look with an editing timeline and a glowing playhead |
| 29 | `headline-box` | A punch-in with a clean two-line headline |
| 30 | `profile-wall` | Your reels grid fills the wall while a counter ticks up |
| 31 | `tier-list` | A tier list drops in and Claude flies into S tier |
| 32 | `broll-split` | B-roll on top with a price-tag sticker, you below |
| 33 | `phone-fan` | Your reels fan out like a hand of phones |
| 34 | `dot-reveal` | Your shot builds out of glowing dots, then snaps into focus |
| 35 | `headline-wall` | Your headlines pile up behind your head, then a total pops in front |
| 36 | `checklist` | A Claude task list under your chin, each step ticks green |
| 37 | `liquid-glass-graph` | A liquid glass card with a graph that climbs and a number that counts up |
| 38 | `carousel-spin` | Your reels spin around you in a 3D carousel |
| 39 | `match-cut` | News pages cut on one word, locked in place behind your head |
| 40 | `apple-toggles` | iPhone switches flip on under your chin, one line at a time |
| 41 | `led-sign` | The lights drop and a glowing LED sign types itself out behind you |
| 42 | `slow-push` | A slow cinematic push-in while the room melts out of focus |
| 43 | `over-the-shoulder-zoom` | Pushes into one corner, a liquid glass graph pops beside your head, then the other corner with a second graph |
| 44 | `messages` | iMessage notifications pop in one after another with a soft glow |
| 45 | `place-in-grid` | You shrink into the centre of your 3x3 profile grid, your reels pop in around you with view counts |
| 46 | `tape-label` | A strip of yellow tape with your line lands on your chest |
| 47 | `select-resize` | A blue selection box grabs your number and a cursor drags it bigger |
| 48 | `wave-trim` | The silent parts of your voice are trimmed away on screen until only your words are left (for real pause cutting, ask Claude to cut the pauses) |
| 49 | `huge-strike` | One huge serif word fills the wall behind you, then a red line crosses it out |
| 50 | `crayon-write` | A red crayon writes your word behind your head, then underlines it |
| 51 | `fan-build` | Your reel covers deal into a fan behind your head, one card at a time |
| 52 | `pop-word` | A huge bold word pops in behind your head, in a brand colour, yellow or white |
| 53 | `logo-link` | Two real brand logos pop in beside your face, joined by a dashed line that runs behind your head |
| 54 | `card-drop` | You slide down and a floating card with your screenshot pops in above you |
| 55 | `halftone-paper` | A cream paper page with you cut out bottom-right, your words building at the top in red serif keywords |
| + | `captions` | Word-by-word captions in `clean`, `bold`, `pill` or `grey` |

Bonus looks: `glitter-spotlight`, `cover-star look=editorial` and `liquid-glass-graph look=bento`.

## Tips

- Vertical videos with you in the middle work best.
- Say the timing in plain words ("when I say 'watch'"). Claude finds the exact second.
- For `orbit`, `noise`, `phone-fan` and `profile-wall`, give Claude a folder of your own reel covers.
- Use your real numbers in charts and counters.
- Something looks off? Tell Claude what you see and it fixes it. Watch the video before you post it.

## Licence

Code: MIT, see [`LICENSE`](LICENSE). Open-source credits: [`CREDITS.md`](CREDITS.md). The photos and videos of Vishal Zood in `assets/` are **not** covered by it: please don't reuse his face or likeness.
