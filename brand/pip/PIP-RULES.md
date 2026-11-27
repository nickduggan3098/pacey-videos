# Pip rules

Pip is the Pacey character: an orange rounded square with navy eyes, cream eye highlights, peach cheeks, a navy smile and two small arms. Every number in this file is copied from the app code. File and line references point at this branch (`brand-kit`, based on `app/ui15` commit 59872f8).

## Which Pip is current (evidence)

| Asset | Git date (last commit) | On screen today? | Verdict |
| --- | --- | --- | --- |
| `app/src/ui/Pip.tsx` (state Pip, orange) | 2026-11-21 20:42 | Yes: Now morning card, Talk, toasts, Plan tomorrow badge | CURRENT |
| `app/src/ui/PipPoses.tsx` (pose Pip, same body) | 2026-11-21 20:46 | Yes: onboarding, Talk, Now (day done), You rows, morning card | CURRENT (newest Pip file) |
| `app/assets/icon.png`, `icon-dark.png`, `icon-tinted.png`, splash, Android icons, favicon | 2026-11-21 20:46 | Yes: wired in `app/app.json` | CURRENT, built by `design/brand/icon-c/build_icon_c.py` |
| `design/brand/icon-c/*.svg` | 2026-11-21 20:46 | Source of the app icons | CURRENT |
| `design/brand/icon-b-peek-navy.*` | 2026-11-21 18:39 | No | OUTDATED (a two-hour-older icon option) |
| `app/src/ui/PaceyFace.tsx`, `PaceyCharacter.tsx` (navy face, orange eyes) | 2026-11-21 19:26 | Only behind `EXPO_PUBLIC_R13_UI=0` (old UI) and a few legacy routes | OUTDATED |
| `design/brand/app-icon.*`, `app-store-icon-1024.png`, `stone/*`, `draft/*`, `design/brand/README.md` ("Pacey is always navy with orange eyes") | 2026-11-18 | No (except `app/assets/notification-icon.png`, see below) | OUTDATED |
| `app/targets/widget/PipView.swift` (SwiftUI Pip for the iOS widget) | 2026-11-21 17:51 | Home screen widget only, not in the web screenshots | Separate drawing, older than Pip.tsx; check before use |
| pacey-web `components/Logo.tsx`, `app/icon.svg` (navy face chip) | 2026-11-17 | Website only | OUTDATED mark |

Proof on screen: every fresh screenshot in `../screens/` (web render of the current app) draws the orange Pip and never the navy face. The app's `app.json` points `icon`, `ios.icon.dark`, `ios.icon.tinted`, the splash and the Android adaptive icon at the 2026-11-21 20:46 files. `docs/brand-draft.md` and `design/brand/README.md` still say "Pacey stays navy with amber eyes everywhere": that rule is outdated by the Nov 21 Pip.

One file in use is still the old shape: `app/assets/notification-icon.png` (2026-11-18, white stone silhouette, Android notification icon, tint `#FF9F1C` in `app.json`).

## Two drawings, one body

- State Pip, `Pip.tsx`: `idle, blink, wake, focused, working, asking, celebrate, cheer, nudge, listening, thinking, sleepy, quiet`. Driven by `pipPose(state, phase)`.
- Pose Pip, `PipPoses.tsx`: `idle, waving, listening, thinking, cheer, sleepy, calm, peek, shrug, hug, waking`. Held drawings; only listening and cheer move.
- Both draw the same body, eyes, cheeks and colors. When the prompt names an older expression, use this map:

| Asked for | Current file |
| --- | --- |
| hi | `poses/pip-waving.png` |
| wake | `poses/pip-waking.png` (pose) or `states/pip-state-wake.png` plus `states/keyframes/pip-state-wake-*.png` |
| sleep, moon | `poses/pip-sleepy.png` (crescent moon) or `states/pip-state-sleepy.png` (sleep bubble) |
| work | `states/pip-state-working.png` (holds a checklist) |
| listening | `poses/pip-listening.png`, `states/pip-state-listening.png`, `animations/pip-anim-listening.*` |
| blinking | `states/keyframes/pip-state-blink-closed.png`, `animations/pip-anim-blink.*`, `animations/pip-anim-idle-breathe-blink.*` |
| buzz | `states/pip-state-nudge.png` and `states/keyframes/pip-state-nudge-hop-top.png` (the nudge is the buzz moment) |
| cap, sun, feed | No current equivalent. The navy versions are in `legacy-outdated/` for reference only. Do not use them as Pip. |

## Geometry (200 x 200 design grid)

All drawings use `viewBox="0 0 200 200"` with overflow visible. The exported files use a wider box, `-24 -40 248 248`, so marks outside the grid are not cut, and every file has Pip at the same scale.

| Part | Numbers | Source |
| --- | --- | --- |
| Body | rect x 28, y 40, width 144, height 124, corner radius 46. Ratio 144 : 124 = 1.16 : 1. Radius is 32 percent of the width | `Pip.tsx:470` |
| Body fill | radial gradient cx 32%, cy 26%, r 85%: `#FFB547` at 0, `#FF9F1C` at 0.55, `#F28A0F` at 1 (orange) | `Pip.tsx:460` |
| Shine | path `M46 62 Q62 46 92 46`, stroke `#FFC46B`, width 7, round caps, opacity 0.55 | `Pip.tsx:471` |
| Ground shadow | ellipse cx 100, cy 174, rx 62, ry 9, radial gradient black 0.28 to 0 | `Pip.tsx:469` |
| Arms | ellipses rx 9, ry 14 at (32, 136) rotated 14 deg and (168, 136) rotated -14 deg, fill `#F59410`, drawn behind the body | `Pip.tsx:483` |
| Eyes | ellipses rx 10, ry 16 (20 x 32) at (76, 96) and (124, 96), navy `#10223D` | `Pip.tsx:283` |
| Eye gap | centres 48 apart; inner edges 28 apart (86 to 114) | derived |
| Highlights | circles r 4 at (79, 90) and (127, 90), cream `#FFE9C7` | `Pip.tsx:285` |
| Cheeks | ellipses rx 8, ry 4.5 at (56, 120) and (144, 120), `#FF6B35` at opacity 0.28 | `Pip.tsx:274` |
| Smile | quadratic path `M88 118 Q100 130 112 118`, navy, stroke 5, round caps (24 wide, control point 12 below) | `Pip.tsx:292` |
| Closed eyes | `M64 98 Q76 108 88 98` and `M112 98 Q124 108 136 98`, stroke 5 | `Pip.tsx:307` |
| Happy eyes (cheer pose) | `M64 104 Q76 86 88 104` and `M112 104 Q124 86 136 104` | `PipPoses.tsx:78` |
| Visible extent, idle | x 22.6 to 177.4 (arms), y 40 (head top) to 183 (shadow) | derived |

## Badge (the logo mark)

`pip-logo-badge.svg`: copied from `app/src/screens/now/cards/GreetingHeader.tsx:20` and `screens/dayclose/r13/CloseHeader.tsx:34`.

- Circle 44 x 44, fill navy `#10223D`, overflow hidden.
- Inside: the idle state Pip at size 60 (scale 0.3 of the grid), offset left -8, top -9, not animated (`alive={false}`).
- The body nearly fills the circle, so the navy shows only at the rim and corners. This is the code's crop; do not shrink Pip inside it.
- Same navy in light and dark mode (the code does not switch it). On the dark page `#0B1729` the circle edge is faint. That is how the app draws it.

Morning card circle (what the Now screen shows today), `MorningCard.tsx` `MorningCardE`: circle 56, white `#FFFFFF` in light and `#1E3560` in dark, holding the `waking` pose at size 56 with marks in the theme ink. Files: `pip-logo-morning-circle-light`, `pip-logo-morning-circle-dark`.

## Sizes used in the app

Sizes passed to Pip in the code: 30, 32, 36, 52, 56, 60, 80, 96, 104, 110, 112, 120, 130, 136, 150, 200, 240 and 400 px. Known places: You row (hug) 30 (`screens/you/e/YouERows.tsx:280`), onboarding notification preview 30 and Your Pip step 104 and Hello 150 (`screens/onboarding/e/steps.tsx`), toast 32 (`ui/Toast.tsx:75`), morning card 56, the badge 44 circle with Pip drawn at 60, Now day-done cheer 112 (`screens/now/e/NowE.tsx:193`), Talk 84 at rest, 130 thinking, 150 listening (`screens/talk/e/TalkE.tsx:199`). The code comment in `personalize/pip.ts` says Pip "reads in light and dark and at 24 px". Treat 24 px as the minimum size. No clear-space rule exists in the repo; the code's tightest use is the badge (Pip touches the circle edge) and the morning card (14 px card padding around a 56 circle).

## Colors Pip may appear in

Six body colors, picked by the person on You > Color (`personalize/pip.ts`). Orange is the default and the only brand color; use orange in marketing unless the video is about picking a color.

| id | hi | mid | lo | arm | shine |
| --- | --- | --- | --- | --- | --- |
| orange (default) | `#FFB547` | `#FF9F1C` | `#F28A0F` | `#F59410` | `#FFC46B` |
| sky | `#8FD0FF` | `#4FB0F5` | `#2F93DC` | `#3D9FE8` | `#C2E6FF` |
| mint | `#8EE6B4` | `#46CE86` | `#2FB270` | `#3CC17C` | `#C4F5DA` |
| rose | `#FFA6BE` | `#FF7A9E` | `#EB5C85` | `#F56A92` | `#FFD0DD` |
| violet | `#C6A8FF` | `#A47CF5` | `#865FDC` | `#9569EA` | `#E0D0FF` |
| sun | `#FFE57A` | `#FFD23F` | `#F0B71D` | `#F7C42B` | `#FFF1B0` |

Eyes, smile and highlights never change color. Marks drawn on the page around Pip (question mark, confetti piece, sleep bubble, moon, sparkle, wave lines) take the `mark` color: the component default is cream `#FFE9C7` (for dark pages); the app passes the theme ink (`#10223D` light, `#FFFFFF` dark) on cards. Files ending `-onlight` use `#10223D`.

Rules in the code comments: "Never sad: no drooping, no frown anywhere" (`Pip.tsx:123`). The pebble on the head is off by default because "it can read as a graduation cap" (`Pip.tsx:248`). Pip is not recolored with gradients beyond its own body gradient and is never drawn navy any more.

## Motion (exact)

Source: `PIP_MOTION` in `Pip.tsx:52`. Loops repeat while the state lasts; once plays and holds its last pose; still never moves. Phase runs linearly, the keyframes carry the easing (smoothstep between points).

| State | Kind | Duration | What moves |
| --- | --- | --- | --- |
| idle | loop | 3600 ms | breathe: body scaleY 1 to 1.035, scaleX 1 to 0.99, about the feet (100, 170) |
| blink | once | 280 ms | eyes squash to 8 percent height and back |
| wake | once | 1400 ms | closed arcs fade out by 20 percent, eyes open 6 to 112 to 100 percent, each arm rotates 115 deg about its shoulder (34, 124) / (166, 124) at 35 percent and back by 80 percent, body stretches 1.07 tall |
| focused | loop | 5200 ms | slow breathe (scaleY 1.02), eyes at 88 percent, flat brows |
| working, asking | still | 0 | holds a checklist / a note with a question mark |
| celebrate, cheer | once | 900 ms | hop 26 units up at 30 percent, landing at 55 percent, squash 0.9 then stretch 1.1, arms from -140 deg to up, confetti fades in over 15 percent |
| nudge | once | 480 ms | hop 12 units at 35 percent, tilt -4 deg, eyes look 4 units right, ping ring grows to 3.4x and fades |
| listening | loop | 1400 ms | two rings scale 1 to (1.2 + level x 0.35), opacity 0.6 to 0, half a cycle apart; head tilted -4 deg |
| thinking | loop | 6000 ms | eyes glance left, right, up twice per loop; a dot orbits the head 3 times |
| sleepy | loop | 5200 ms | deep breathe (scaleY 1.05); sleep bubble fades 0.4 to 1 and rises 5 units twice per loop |
| quiet | loop | 6000 ms | breathe (scaleY 1.025), eyelids half down |

- Blink: every 4400 ms of rest plus a 280 ms blink (140 ms close, 140 ms open, `Easing.inOut(Easing.ease)`), only in idle and focused (`BLINK_REST_MS`, `BLINK_MS`, `Pip.tsx:68`).
- Nudge hop for banners and toasts (`theme/motion.ts`): 480 ms, peak at 40 percent, 12 px up (scaled down for small Pips: `min(12, round(size x 0.12))`), 4 deg tilt, starts 150 ms after the banner fades in.
- Pose cheer: 900 ms, hop up to 22 units on a sine between 8 and 55 percent, confetti rises 10 units and fades in (`PipPoses.tsx:140`). Pose listening rings: 1400 ms loop, scale 1 to (1.15 + level x 0.35).
- Talk screen sound rings around Pip (`screens/talk/e/ListenPip.tsx`): three orange `#FF9F1C` rings, width 3, diameter 0.78 x Pip size, opacity 0.55 / 0.40 / 0.28, follow the mic level in 110 ms steps, or loop 900 + 250 x i ms each way when no level arrives.
- Reduced motion, `alive={false}`, `still`, or the app in the background: nothing moves, the still pose shows.
- Legacy navy character (`PaceyCharacter.tsx`, outdated): blink 4.2 s, bob 5 px over 3 s, wave 20 deg over 1.1 s.

Ready clips of every moving state are in `animations/` (MP4 on the light page and transparent WebM, 540 px, 30 fps), rendered frame by frame from the same pose function.

## Name and voice of Pip

- Default name Pip; the person can rename it (max 12 characters; chips offered: Pip, Juno, Miso, Otto). Every "Pip" in UI copy shows the chosen name; the app name Pacey never changes (`r14/pipCopy.ts`, `personalize/pip.ts`).
- Pip speaks in the first person in the app ("I move you through your day."). See `../VOICE.md`.
- Less Pip (You > Show Pip less) hides Pip from the Done toast, the morning card, Tonight and empty states. Talk and onboarding keep him (`personalize/lessPip.ts`).

## How these files were made

`_build/pip_svg.py` is a line-by-line transcription of `Pip.tsx` and `PipPoses.tsx` into SVG (no shapes or colors changed). It was checked against the live web build: the SVG the app renders for onboarding step 1 (`waving`) matches the transcription element for element. `_build/build_pip.py` writes every file in this folder (SVG, then PNG with `rsvg-convert`); `_build/build_anim.py` writes `animations/`; `_build/build_legacy.py` writes `legacy-outdated/`.
