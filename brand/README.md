# Pacey brand kit

For the AI that makes Pacey's daily Instagram videos. Everything here is copied from or rendered from the Pacey repo
(`nickduggan3098/pacey`, branch `brand-kit`, based on `app/ui15` 59872f8) and the `pacey-web` repo. Nothing is
redrawn or recolored. Read in this order:

1. `pip/PIP-RULES.md`: which Pip is current and how it looks and moves.
2. `VOICE.md`: how Pip and Pacey talk, lines you can quote, what never to say, the call to action.
3. `colors.json` and `TYPE.md`: the palette and the fonts.
4. `screens/INDEX.md`: the current product screens and recordings.
5. `MISSING.md`: what is not here yet.

Key facts in one place:

- Current mascot: Pip, the orange rounded square with navy eyes and a smile (`app/src/ui/Pip.tsx`, `PipPoses.tsx`,
  2026-11-21). Master logo: Pip's face in the navy circle (`pip/pip-logo-badge`). The navy face with orange eyes is
  OUTDATED everywhere (it survives on the website and in old store and social images).
- Brand colors: orange `#FF9F1C`, navy `#10223D`, page `#F4F8FF` (light) and `#0B1729` (dark), cream `#FFF1DC` behind
  the app icon.
- Fonts in the app: Hanken Grotesk 400/500/600 for text, Bricolage Grotesque 700/800 for titles and numbers.
- The app is not live yet. Call to action: the waitlist at getpacey.com.
- Screens are web renders of the iPhone app at 1290 x 2796 with made-up data.

Total size of the kit: 34.0 MB (limit 40 MB).

## Manifest (344 files)

Status: current = what the app uses or shows today; OUTDATED = old, kept only for reference; unapproved = built for this
kit from current parts and needs Nick's yes. Git date: the last commit of the source file for copies; "2026-11-27 (new)"
for files rendered or captured for this kit.

| Path | What it is | Size | Status | Git date |
| --- | --- | --- | --- | --- |
| `MISSING.md` | What a video producer needs that is not in the repo, with one ask for Nick each | 6 KB | current | 2026-11-27 (new) |
| `README.md` | This manifest | this file | current | 2026-11-27 (new) |
| `TYPE.md` | Fonts, weights, sizes per element, license notes | 5 KB | current | 2026-11-27 (new) |
| `VOICE.md` | How Pip talks, verbatim app and store lines with file paths, words never used, one-line pitch, target user, CTA | 13 KB | current | 2026-11-27 (new) |
| `_build/build_anim.py` | Build script build_anim.py (re-creates the generated files from the app source) | 3 KB | current | 2026-11-27 (new) |
| `_build/build_colors.py` | Build script build_colors.py (re-creates the generated files from the app source) | 13 KB | current | 2026-11-27 (new) |
| `_build/build_index.py` | Build script build_index.py (re-creates the generated files from the app source) | 9 KB | current | 2026-11-27 (new) |
| `_build/build_legacy.py` | Build script build_legacy.py (re-creates the generated files from the app source) | 5 KB | current | 2026-11-27 (new) |
| `_build/build_logos.py` | Build script build_logos.py (re-creates the generated files from the app source) | 7 KB | current | 2026-11-27 (new) |
| `_build/build_pip.py` | Build script build_pip.py (re-creates the generated files from the app source) | 7 KB | current | 2026-11-27 (new) |
| `_build/build_readme.py` | Build script build_readme.py (re-creates the generated files from the app source) | 10 KB | current | 2026-11-27 (new) |
| `_build/pip_svg.py` | Build script pip_svg.py (re-creates the generated files from the app source) | 21 KB | current | 2026-11-27 (new) |
| `colors.json` | Every color with name, hex, use and source file:line; light and dark; appendix of every hex in app/src | 53 KB | current | 2026-11-27 (new) |
| `fonts/BricolageGrotesque_700Bold.ttf` | Font file BricolageGrotesque_700Bold (SIL OFL 1.1) | 89 KB | current | 2026-11-27 (new) |
| `fonts/BricolageGrotesque_800ExtraBold.ttf` | Font file BricolageGrotesque_800ExtraBold (SIL OFL 1.1) | 89 KB | current | 2026-11-27 (new) |
| `fonts/HankenGrotesk_400Regular.ttf` | Font file HankenGrotesk_400Regular (SIL OFL 1.1) | 65 KB | current | 2026-11-27 (new) |
| `fonts/HankenGrotesk_500Medium.ttf` | Font file HankenGrotesk_500Medium (SIL OFL 1.1) | 65 KB | current | 2026-11-27 (new) |
| `fonts/HankenGrotesk_600SemiBold.ttf` | Font file HankenGrotesk_600SemiBold (SIL OFL 1.1) | 65 KB | current | 2026-11-27 (new) |
| `fonts/OFL-BricolageGrotesque.txt` | SIL Open Font License for BricolageGrotesque | 4 KB | current | 2026-11-27 (new) |
| `fonts/OFL-HankenGrotesk.txt` | SIL Open Font License for HankenGrotesk | 4 KB | current | 2026-11-27 (new) |
| `fonts/OFL-Rubik.txt` | SIL Open Font License for Rubik | 4 KB | current | 2026-11-27 (new) |
| `fonts/Rubik_700Bold.ttf` | Font file Rubik_700Bold (SIL OFL 1.1) | 203 KB | current | 2026-11-27 (new) |
| `logos/OUTDATED-lockup-website-navy-face-dark.png` | The website lockup exactly as pacey-web Logo.tsx draws it (old navy face chip), dark | 46 KB | OUTDATED | 2026-11-27 (new) |
| `logos/OUTDATED-lockup-website-navy-face-dark.svg` | The website lockup exactly as pacey-web Logo.tsx draws it (old navy face chip), dark | 7 KB | OUTDATED | 2026-11-27 (new) |
| `logos/OUTDATED-lockup-website-navy-face-light.png` | The website lockup exactly as pacey-web Logo.tsx draws it (old navy face chip), light | 55 KB | OUTDATED | 2026-11-27 (new) |
| `logos/OUTDATED-lockup-website-navy-face-light.svg` | The website lockup exactly as pacey-web Logo.tsx draws it (old navy face chip), light | 7 KB | OUTDATED | 2026-11-27 (new) |
| `logos/_old/OUTDATED-app-icon-navy-face-1024.png` | Old mark OUTDATED-app-icon-navy-face-1024 | 33 KB | OUTDATED | 2026-11-18 (copy of `design/brand/app-icon.svg`) |
| `logos/_old/OUTDATED-app-icon-navy-face.svg` | Old mark OUTDATED-app-icon-navy-face | 364 B | OUTDATED | 2026-11-18 (copy of `design/brand/app-icon.svg`) |
| `logos/_old/OUTDATED-app-store-icon-1024.png` | Old mark OUTDATED-app-store-icon-1024 | 21 KB | OUTDATED | 2026-11-18 (copy of `design/brand/app-store-icon-1024.png`) |
| `logos/_old/OUTDATED-icon-b-peek-navy-1024.png` | Old mark OUTDATED-icon-b-peek-navy-1024 | 504 KB | OUTDATED | 2026-11-21 (copy of `design/brand/icon-b-peek-navy.svg`) |
| `logos/_old/OUTDATED-icon-b-peek-navy.svg` | Old mark OUTDATED-icon-b-peek-navy | 1 KB | OUTDATED | 2026-11-21 (copy of `design/brand/icon-b-peek-navy.svg`) |
| `logos/_old/OUTDATED-pebble-1-stone.svg` | Old mark OUTDATED-pebble-1-stone | 531 B | OUTDATED | 2026-11-18 (copy of `design/brand/draft/pebble-1-stone.svg`) |
| `logos/_old/OUTDATED-pebble-2-dip.svg` | Old mark OUTDATED-pebble-2-dip | 479 B | OUTDATED | 2026-11-18 (copy of `design/brand/draft/pebble-2-dip.svg`) |
| `logos/_old/OUTDATED-pebble-3-threaded.svg` | Old mark OUTDATED-pebble-3-threaded | 575 B | OUTDATED | 2026-11-18 (copy of `design/brand/draft/pebble-3-threaded.svg`) |
| `logos/_old/OUTDATED-stone-icon.svg` | Old mark OUTDATED-stone-icon | 469 B | OUTDATED | 2026-11-18 (copy of `design/brand/stone/icon.svg`) |
| `logos/_old/OUTDATED-website-favicon-navy-face.svg` | Old mark OUTDATED-website-favicon-navy-face | 242 B | OUTDATED | 2026-11-27 (new) |
| `logos/app-icon/android-icon-background.png` | Android adaptive icon layer: background | 5 KB | current | 2026-11-21 (copy of `app/assets/android-icon-background.png`) |
| `logos/app-icon/android-icon-foreground.png` | Android adaptive icon layer: foreground | 110 KB | current | 2026-11-21 (copy of `app/assets/android-icon-foreground.png`) |
| `logos/app-icon/android-icon-monochrome.png` | Android adaptive icon layer: monochrome | 14 KB | current | 2026-11-21 (copy of `app/assets/android-icon-monochrome.png`) |
| `logos/app-icon/app-icon-1024.png` | iOS app icon, light (Pip on cream #FFF1DC) | 190 KB | current | 2026-11-21 (copy of `app/assets/icon.png`) |
| `logos/app-icon/app-icon-dark-1024.png` | iOS app icon, dark (Pip on #0B1729) | 214 KB | current | 2026-11-21 (copy of `app/assets/icon-dark.png`) |
| `logos/app-icon/app-icon-dark.svg` | App icon source SVG (icon C)-dark | 1 KB | current | 2026-11-21 (copy of `design/brand/icon-c/icon-c-dark.svg`) |
| `logos/app-icon/app-icon-tinted-1024.png` | iOS app icon, tinted (grey silhouette) | 22 KB | current | 2026-11-21 (copy of `app/assets/icon-tinted.png`) |
| `logos/app-icon/app-icon-tinted.svg` | App icon source SVG (icon C)-tinted | 968 B | current | 2026-11-21 (copy of `design/brand/icon-c/icon-c-tinted.svg`) |
| `logos/app-icon/app-icon.svg` | App icon source SVG (icon C) | 1 KB | current | 2026-11-21 (copy of `design/brand/icon-c/icon-c.svg`) |
| `logos/app-icon/app-store-icon-1024.png` | App Store icon 1024, RGB, no alpha (same file as the app icon) | 190 KB | current | 2026-11-21 (copy of `app/assets/icon.png`) |
| `logos/app-icon/favicon.png` | Web favicon 48 px | 3 KB | current | 2026-11-21 (copy of `app/assets/favicon.png`) |
| `logos/app-icon/notification-icon.png` | Android notification icon, STILL IN USE in app.json but the old stone shape | 2 KB | in use, old shape | 2026-11-18 (copy of `app/assets/notification-icon.png`) |
| `logos/app-icon/splash-icon-dark.png` | Splash image, dark | 264 KB | current | 2026-11-21 (copy of `app/assets/splash-icon-dark.png`) |
| `logos/app-icon/splash-icon.png` | Splash image, light (Pip on cream plate) | 267 KB | current | 2026-11-21 (copy of `app/assets/splash-icon.png`) |
| `logos/lockup-badge-pacey-dark.png` | Horizontal lockup: badge Pip + wordmark (dark); assembled for this kit, needs approval | 89 KB | current parts, unapproved | 2026-11-27 (new) |
| `logos/lockup-badge-pacey-dark.svg` | Horizontal lockup: badge Pip + wordmark (dark); assembled for this kit, needs approval | 9 KB | current parts, unapproved | 2026-11-27 (new) |
| `logos/lockup-badge-pacey-light.png` | Horizontal lockup: badge Pip + wordmark (light); assembled for this kit, needs approval | 98 KB | current parts, unapproved | 2026-11-27 (new) |
| `logos/lockup-badge-pacey-light.svg` | Horizontal lockup: badge Pip + wordmark (light); assembled for this kit, needs approval | 9 KB | current parts, unapproved | 2026-11-27 (new) |
| `logos/lockup-pip-pacey-dark.png` | Horizontal lockup: face-only Pip + wordmark (dark); assembled for this kit, needs approval | 81 KB | current parts, unapproved | 2026-11-27 (new) |
| `logos/lockup-pip-pacey-dark.svg` | Horizontal lockup: face-only Pip + wordmark (dark); assembled for this kit, needs approval | 8 KB | current parts, unapproved | 2026-11-27 (new) |
| `logos/lockup-pip-pacey-light.png` | Horizontal lockup: face-only Pip + wordmark (light); assembled for this kit, needs approval | 90 KB | current parts, unapproved | 2026-11-27 (new) |
| `logos/lockup-pip-pacey-light.svg` | Horizontal lockup: face-only Pip + wordmark (light); assembled for this kit, needs approval | 8 KB | current parts, unapproved | 2026-11-27 (new) |
| `logos/logos-preview.png` | Preview of the wordmark and lockups on light and dark | 208 KB | current | 2026-11-27 (new) |
| `logos/wordmark-pacey-dark.png` | Wordmark "pacey", Rubik 700, -0.03em, outlined (dark background); PNG 2048 wide | 47 KB | current | 2026-11-27 (new) |
| `logos/wordmark-pacey-dark.svg` | Wordmark "pacey", Rubik 700, -0.03em, outlined (dark background); PNG 2048 wide | 7 KB | current | 2026-11-27 (new) |
| `logos/wordmark-pacey-light.png` | Wordmark "pacey", Rubik 700, -0.03em, outlined (light background); PNG 2048 wide | 60 KB | current | 2026-11-27 (new) |
| `logos/wordmark-pacey-light.svg` | Wordmark "pacey", Rubik 700, -0.03em, outlined (light background); PNG 2048 wide | 7 KB | current | 2026-11-27 (new) |
| `pip/PIP-RULES.md` | Which Pip is current (evidence), geometry, sizes, colors, motion timings, name rules | 12 KB | current | 2026-11-27 (new) |
| `pip/animations/pip-anim-blink.mp4` | Pip motion: blink, exact timing, 540 px, 30 fps, on #F4F8FF | 13 KB | current | 2026-11-27 (new) |
| `pip/animations/pip-anim-blink.webm` | Pip motion: blink, transparent (VP9 alpha), 540 px, 30 fps | 13 KB | current | 2026-11-27 (new) |
| `pip/animations/pip-anim-cheer.mp4` | Pip motion: cheer, exact timing, 540 px, 30 fps, on #F4F8FF | 37 KB | current | 2026-11-27 (new) |
| `pip/animations/pip-anim-cheer.webm` | Pip motion: cheer, transparent (VP9 alpha), 540 px, 30 fps | 57 KB | current | 2026-11-27 (new) |
| `pip/animations/pip-anim-focused.mp4` | Pip motion: focused, exact timing, 540 px, 30 fps, on #F4F8FF | 45 KB | current | 2026-11-27 (new) |
| `pip/animations/pip-anim-focused.webm` | Pip motion: focused, transparent (VP9 alpha), 540 px, 30 fps | 82 KB | current | 2026-11-27 (new) |
| `pip/animations/pip-anim-idle-breathe-blink.mp4` | Pip motion: idle-breathe-blink, exact timing, 540 px, 30 fps, on #F4F8FF | 90 KB | current | 2026-11-27 (new) |
| `pip/animations/pip-anim-idle-breathe-blink.webm` | Pip motion: idle-breathe-blink, transparent (VP9 alpha), 540 px, 30 fps | 164 KB | current | 2026-11-27 (new) |
| `pip/animations/pip-anim-listening.mp4` | Pip motion: listening, exact timing, 540 px, 30 fps, on #F4F8FF | 125 KB | current | 2026-11-27 (new) |
| `pip/animations/pip-anim-listening.webm` | Pip motion: listening, transparent (VP9 alpha), 540 px, 30 fps | 381 KB | current | 2026-11-27 (new) |
| `pip/animations/pip-anim-nudge.mp4` | Pip motion: nudge, exact timing, 540 px, 30 fps, on #F4F8FF | 22 KB | current | 2026-11-27 (new) |
| `pip/animations/pip-anim-nudge.webm` | Pip motion: nudge, transparent (VP9 alpha), 540 px, 30 fps | 28 KB | current | 2026-11-27 (new) |
| `pip/animations/pip-anim-quiet.mp4` | Pip motion: quiet, exact timing, 540 px, 30 fps, on #F4F8FF | 37 KB | current | 2026-11-27 (new) |
| `pip/animations/pip-anim-quiet.webm` | Pip motion: quiet, transparent (VP9 alpha), 540 px, 30 fps | 80 KB | current | 2026-11-27 (new) |
| `pip/animations/pip-anim-sleepy.mp4` | Pip motion: sleepy, exact timing, 540 px, 30 fps, on #F4F8FF | 52 KB | current | 2026-11-27 (new) |
| `pip/animations/pip-anim-sleepy.webm` | Pip motion: sleepy, transparent (VP9 alpha), 540 px, 30 fps | 130 KB | current | 2026-11-27 (new) |
| `pip/animations/pip-anim-thinking.mp4` | Pip motion: thinking, exact timing, 540 px, 30 fps, on #F4F8FF | 89 KB | current | 2026-11-27 (new) |
| `pip/animations/pip-anim-thinking.webm` | Pip motion: thinking, transparent (VP9 alpha), 540 px, 30 fps | 146 KB | current | 2026-11-27 (new) |
| `pip/animations/pip-anim-wake.mp4` | Pip motion: wake, exact timing, 540 px, 30 fps, on #F4F8FF | 32 KB | current | 2026-11-27 (new) |
| `pip/animations/pip-anim-wake.webm` | Pip motion: wake, transparent (VP9 alpha), 540 px, 30 fps | 47 KB | current | 2026-11-27 (new) |
| `pip/colors/pip-colors-sheet.png` | The six Pip body colors side by side | 112 KB | current | 2026-11-27 (new) |
| `pip/colors/pip-idle-mint.png` | Idle Pip in the mint body color (user choice); PNG 1024 | 80 KB | current | 2026-11-27 (new) |
| `pip/colors/pip-idle-mint.svg` | Idle Pip in the mint body color (user choice); PNG 1024 | 1 KB | current | 2026-11-27 (new) |
| `pip/colors/pip-idle-orange.png` | Idle Pip in the orange body color (user choice); PNG 1024 | 60 KB | current | 2026-11-27 (new) |
| `pip/colors/pip-idle-orange.svg` | Idle Pip in the orange body color (user choice); PNG 1024 | 1 KB | current | 2026-11-27 (new) |
| `pip/colors/pip-idle-rose.png` | Idle Pip in the rose body color (user choice); PNG 1024 | 72 KB | current | 2026-11-27 (new) |
| `pip/colors/pip-idle-rose.svg` | Idle Pip in the rose body color (user choice); PNG 1024 | 1 KB | current | 2026-11-27 (new) |
| `pip/colors/pip-idle-sky.png` | Idle Pip in the sky body color (user choice); PNG 1024 | 79 KB | current | 2026-11-27 (new) |
| `pip/colors/pip-idle-sky.svg` | Idle Pip in the sky body color (user choice); PNG 1024 | 1 KB | current | 2026-11-27 (new) |
| `pip/colors/pip-idle-sun.png` | Idle Pip in the sun body color (user choice); PNG 1024 | 71 KB | current | 2026-11-27 (new) |
| `pip/colors/pip-idle-sun.svg` | Idle Pip in the sun body color (user choice); PNG 1024 | 1 KB | current | 2026-11-27 (new) |
| `pip/colors/pip-idle-violet.png` | Idle Pip in the violet body color (user choice); PNG 1024 | 77 KB | current | 2026-11-27 (new) |
| `pip/colors/pip-idle-violet.svg` | Idle Pip in the violet body color (user choice); PNG 1024 | 1 KB | current | 2026-11-27 (new) |
| `pip/legacy-outdated/OUTDATED-pacey-bigface.png` | Old navy Pacey character "bigface" (PaceyCharacter / PaceyFace), reference only | 9 KB | OUTDATED | 2026-11-27 (new) |
| `pip/legacy-outdated/OUTDATED-pacey-bigface.svg` | Old navy Pacey character "bigface" (PaceyCharacter / PaceyFace), reference only | 269 B | OUTDATED | 2026-11-27 (new) |
| `pip/legacy-outdated/OUTDATED-pacey-buzz.png` | Old navy Pacey character "buzz" (PaceyCharacter / PaceyFace), reference only | 13 KB | OUTDATED | 2026-11-27 (new) |
| `pip/legacy-outdated/OUTDATED-pacey-buzz.svg` | Old navy Pacey character "buzz" (PaceyCharacter / PaceyFace), reference only | 634 B | OUTDATED | 2026-11-27 (new) |
| `pip/legacy-outdated/OUTDATED-pacey-cap.png` | Old navy Pacey character "cap" (PaceyCharacter / PaceyFace), reference only | 17 KB | OUTDATED | 2026-11-27 (new) |
| `pip/legacy-outdated/OUTDATED-pacey-cap.svg` | Old navy Pacey character "cap" (PaceyCharacter / PaceyFace), reference only | 515 B | OUTDATED | 2026-11-27 (new) |
| `pip/legacy-outdated/OUTDATED-pacey-face-hero-dark.png` | Old navy Pacey character "face-hero-dark" (PaceyCharacter / PaceyFace), reference only | 9 KB | OUTDATED | 2026-11-27 (new) |
| `pip/legacy-outdated/OUTDATED-pacey-face-hero-dark.svg` | Old navy Pacey character "face-hero-dark" (PaceyCharacter / PaceyFace), reference only | 265 B | OUTDATED | 2026-11-27 (new) |
| `pip/legacy-outdated/OUTDATED-pacey-face-hero-light.png` | Old navy Pacey character "face-hero-light" (PaceyCharacter / PaceyFace), reference only | 10 KB | OUTDATED | 2026-11-27 (new) |
| `pip/legacy-outdated/OUTDATED-pacey-face-hero-light.svg` | Old navy Pacey character "face-hero-light" (PaceyCharacter / PaceyFace), reference only | 265 B | OUTDATED | 2026-11-27 (new) |
| `pip/legacy-outdated/OUTDATED-pacey-feed.png` | Old navy Pacey character "feed" (PaceyCharacter / PaceyFace), reference only | 15 KB | OUTDATED | 2026-11-27 (new) |
| `pip/legacy-outdated/OUTDATED-pacey-feed.svg` | Old navy Pacey character "feed" (PaceyCharacter / PaceyFace), reference only | 597 B | OUTDATED | 2026-11-27 (new) |
| `pip/legacy-outdated/OUTDATED-pacey-hi.png` | Old navy Pacey character "hi" (PaceyCharacter / PaceyFace), reference only | 10 KB | OUTDATED | 2026-11-27 (new) |
| `pip/legacy-outdated/OUTDATED-pacey-hi.svg` | Old navy Pacey character "hi" (PaceyCharacter / PaceyFace), reference only | 415 B | OUTDATED | 2026-11-27 (new) |
| `pip/legacy-outdated/OUTDATED-pacey-moon.png` | Old navy Pacey character "moon" (PaceyCharacter / PaceyFace), reference only | 10 KB | OUTDATED | 2026-11-27 (new) |
| `pip/legacy-outdated/OUTDATED-pacey-moon.svg` | Old navy Pacey character "moon" (PaceyCharacter / PaceyFace), reference only | 370 B | OUTDATED | 2026-11-27 (new) |
| `pip/legacy-outdated/OUTDATED-pacey-sleep.png` | Old navy Pacey character "sleep" (PaceyCharacter / PaceyFace), reference only | 14 KB | OUTDATED | 2026-11-27 (new) |
| `pip/legacy-outdated/OUTDATED-pacey-sleep.svg` | Old navy Pacey character "sleep" (PaceyCharacter / PaceyFace), reference only | 708 B | OUTDATED | 2026-11-27 (new) |
| `pip/legacy-outdated/OUTDATED-pacey-sun.png` | Old navy Pacey character "sun" (PaceyCharacter / PaceyFace), reference only | 9 KB | OUTDATED | 2026-11-27 (new) |
| `pip/legacy-outdated/OUTDATED-pacey-sun.svg` | Old navy Pacey character "sun" (PaceyCharacter / PaceyFace), reference only | 426 B | OUTDATED | 2026-11-27 (new) |
| `pip/legacy-outdated/OUTDATED-pacey-wake.png` | Old navy Pacey character "wake" (PaceyCharacter / PaceyFace), reference only | 15 KB | OUTDATED | 2026-11-27 (new) |
| `pip/legacy-outdated/OUTDATED-pacey-wake.svg` | Old navy Pacey character "wake" (PaceyCharacter / PaceyFace), reference only | 515 B | OUTDATED | 2026-11-27 (new) |
| `pip/legacy-outdated/OUTDATED-pacey-work.png` | Old navy Pacey character "work" (PaceyCharacter / PaceyFace), reference only | 10 KB | OUTDATED | 2026-11-27 (new) |
| `pip/legacy-outdated/OUTDATED-pacey-work.svg` | Old navy Pacey character "work" (PaceyCharacter / PaceyFace), reference only | 443 B | OUTDATED | 2026-11-27 (new) |
| `pip/pip-logo-badge.png` | MASTER LOGO: Pip face cropped in the 44 navy circle (GreetingHeader / CloseHeader); PNG 2048 transparent corners | 258 KB | current | 2026-11-27 (new) |
| `pip/pip-logo-badge.svg` | MASTER LOGO: Pip face cropped in the 44 navy circle (GreetingHeader / CloseHeader); PNG 2048 transparent corners | 2 KB | current | 2026-11-27 (new) |
| `pip/pip-logo-face.png` | Face-only mark, no badge: idle Pip, tight box; PNG 2048 wide, transparent | 221 KB | current | 2026-11-27 (new) |
| `pip/pip-logo-face.svg` | Face-only mark, no badge: idle Pip, tight box; PNG 2048 wide, transparent | 2 KB | current | 2026-11-27 (new) |
| `pip/pip-logo-morning-circle-dark.png` | Pip waking in the Now morning-card circle (white in light, #1E3560 in dark); PNG 2048 | 246 KB | current | 2026-11-27 (new) |
| `pip/pip-logo-morning-circle-dark.svg` | Pip waking in the Now morning-card circle (white in light, #1E3560 in dark); PNG 2048 | 2 KB | current | 2026-11-27 (new) |
| `pip/pip-logo-morning-circle-light.png` | Pip waking in the Now morning-card circle (white in light, #1E3560 in dark); PNG 2048 | 226 KB | current | 2026-11-27 (new) |
| `pip/pip-logo-morning-circle-light.svg` | Pip waking in the Now morning-card circle (white in light, #1E3560 in dark); PNG 2048 | 2 KB | current | 2026-11-27 (new) |
| `pip/pip-sheet-dark.png` | Contact sheet on the dark page | 259 KB | current | 2026-11-27 (new) |
| `pip/pip-sheet.png` | Contact sheet: every pose, state and keyframe, labelled (light page) | 414 KB | current | 2026-11-27 (new) |
| `pip/poses/pip-calm.png` | Pose calm (PipPoses.tsx), still drawing; PNG 1024 transparent | 130 KB | current | 2026-11-27 (new) |
| `pip/poses/pip-calm.svg` | Pose calm (PipPoses.tsx), still drawing; PNG 1024 transparent | 2 KB | current | 2026-11-27 (new) |
| `pip/poses/pip-cheer-onlight.png` | Pose cheer with page marks in navy #10223D (for light backgrounds); PNG 1024 transparent | 69 KB | current | 2026-11-27 (new) |
| `pip/poses/pip-cheer-onlight.svg` | Pose cheer with page marks in navy #10223D (for light backgrounds); PNG 1024 transparent | 2 KB | current | 2026-11-27 (new) |
| `pip/poses/pip-cheer.png` | Pose cheer (PipPoses.tsx), still drawing; PNG 1024 transparent | 69 KB | current | 2026-11-27 (new) |
| `pip/poses/pip-cheer.svg` | Pose cheer (PipPoses.tsx), still drawing; PNG 1024 transparent | 2 KB | current | 2026-11-27 (new) |
| `pip/poses/pip-hug.png` | Pose hug (PipPoses.tsx), still drawing; PNG 1024 transparent | 67 KB | current | 2026-11-27 (new) |
| `pip/poses/pip-hug.svg` | Pose hug (PipPoses.tsx), still drawing; PNG 1024 transparent | 2 KB | current | 2026-11-27 (new) |
| `pip/poses/pip-idle.png` | Pose idle (PipPoses.tsx), still drawing; PNG 1024 transparent | 60 KB | current | 2026-11-27 (new) |
| `pip/poses/pip-idle.svg` | Pose idle (PipPoses.tsx), still drawing; PNG 1024 transparent | 1 KB | current | 2026-11-27 (new) |
| `pip/poses/pip-listening.png` | Pose listening (PipPoses.tsx), still drawing; PNG 1024 transparent | 112 KB | current | 2026-11-27 (new) |
| `pip/poses/pip-listening.svg` | Pose listening (PipPoses.tsx), still drawing; PNG 1024 transparent | 2 KB | current | 2026-11-27 (new) |
| `pip/poses/pip-peek.png` | Pose peek: head and eyes only, the crop widgets use; PNG 1024 x 486 transparent | 50 KB | current | 2026-11-27 (new) |
| `pip/poses/pip-peek.svg` | Pose peek: head and eyes only, the crop widgets use; PNG 1024 x 486 transparent | 1 KB | current | 2026-11-27 (new) |
| `pip/poses/pip-shrug.png` | Pose shrug (PipPoses.tsx), still drawing; PNG 1024 transparent | 60 KB | current | 2026-11-27 (new) |
| `pip/poses/pip-shrug.svg` | Pose shrug (PipPoses.tsx), still drawing; PNG 1024 transparent | 1 KB | current | 2026-11-27 (new) |
| `pip/poses/pip-sleepy-onlight.png` | Pose sleepy with page marks in navy #10223D (for light backgrounds); PNG 1024 transparent | 62 KB | current | 2026-11-27 (new) |
| `pip/poses/pip-sleepy-onlight.svg` | Pose sleepy with page marks in navy #10223D (for light backgrounds); PNG 1024 transparent | 1 KB | current | 2026-11-27 (new) |
| `pip/poses/pip-sleepy.png` | Pose sleepy (PipPoses.tsx), still drawing; PNG 1024 transparent | 61 KB | current | 2026-11-27 (new) |
| `pip/poses/pip-sleepy.svg` | Pose sleepy (PipPoses.tsx), still drawing; PNG 1024 transparent | 1 KB | current | 2026-11-27 (new) |
| `pip/poses/pip-thinking-onlight.png` | Pose thinking with page marks in navy #10223D (for light backgrounds); PNG 1024 transparent | 61 KB | current | 2026-11-27 (new) |
| `pip/poses/pip-thinking-onlight.svg` | Pose thinking with page marks in navy #10223D (for light backgrounds); PNG 1024 transparent | 2 KB | current | 2026-11-27 (new) |
| `pip/poses/pip-thinking.png` | Pose thinking (PipPoses.tsx), still drawing; PNG 1024 transparent | 61 KB | current | 2026-11-27 (new) |
| `pip/poses/pip-thinking.svg` | Pose thinking (PipPoses.tsx), still drawing; PNG 1024 transparent | 2 KB | current | 2026-11-27 (new) |
| `pip/poses/pip-waking.png` | Pose waking (PipPoses.tsx), still drawing; PNG 1024 transparent | 69 KB | current | 2026-11-27 (new) |
| `pip/poses/pip-waking.svg` | Pose waking (PipPoses.tsx), still drawing; PNG 1024 transparent | 2 KB | current | 2026-11-27 (new) |
| `pip/poses/pip-waving-onlight.png` | Pose waving with page marks in navy #10223D (for light backgrounds); PNG 1024 transparent | 67 KB | current | 2026-11-27 (new) |
| `pip/poses/pip-waving-onlight.svg` | Pose waving with page marks in navy #10223D (for light backgrounds); PNG 1024 transparent | 1 KB | current | 2026-11-27 (new) |
| `pip/poses/pip-waving.png` | Pose waving (PipPoses.tsx), still drawing; PNG 1024 transparent | 66 KB | current | 2026-11-27 (new) |
| `pip/poses/pip-waving.svg` | Pose waving (PipPoses.tsx), still drawing; PNG 1024 transparent | 1 KB | current | 2026-11-27 (new) |
| `pip/states/keyframes/pip-state-blink-closed.png` | Keyframe blink-closed from pipPose(); PNG 1024 transparent | 57 KB | current | 2026-11-27 (new) |
| `pip/states/keyframes/pip-state-blink-closed.svg` | Keyframe blink-closed from pipPose(); PNG 1024 transparent | 2 KB | current | 2026-11-27 (new) |
| `pip/states/keyframes/pip-state-cheer-hop-top.png` | Keyframe cheer-hop-top from pipPose(); PNG 1024 transparent | 69 KB | current | 2026-11-27 (new) |
| `pip/states/keyframes/pip-state-cheer-hop-top.svg` | Keyframe cheer-hop-top from pipPose(); PNG 1024 transparent | 2 KB | current | 2026-11-27 (new) |
| `pip/states/keyframes/pip-state-listening-ring-out.png` | Keyframe listening-ring-out from pipPose(); PNG 1024 transparent | 101 KB | current | 2026-11-27 (new) |
| `pip/states/keyframes/pip-state-listening-ring-out.svg` | Keyframe listening-ring-out from pipPose(); PNG 1024 transparent | 2 KB | current | 2026-11-27 (new) |
| `pip/states/keyframes/pip-state-nudge-hop-top.png` | Keyframe nudge-hop-top from pipPose(); PNG 1024 transparent | 65 KB | current | 2026-11-27 (new) |
| `pip/states/keyframes/pip-state-nudge-hop-top.svg` | Keyframe nudge-hop-top from pipPose(); PNG 1024 transparent | 2 KB | current | 2026-11-27 (new) |
| `pip/states/keyframes/pip-state-wake-asleep.png` | Keyframe wake-asleep from pipPose(); PNG 1024 transparent | 60 KB | current | 2026-11-27 (new) |
| `pip/states/keyframes/pip-state-wake-asleep.svg` | Keyframe wake-asleep from pipPose(); PNG 1024 transparent | 2 KB | current | 2026-11-27 (new) |
| `pip/states/keyframes/pip-state-wake-stretch.png` | Keyframe wake-stretch from pipPose(); PNG 1024 transparent | 63 KB | current | 2026-11-27 (new) |
| `pip/states/keyframes/pip-state-wake-stretch.svg` | Keyframe wake-stretch from pipPose(); PNG 1024 transparent | 2 KB | current | 2026-11-27 (new) |
| `pip/states/pip-state-asking-onlight.png` | State asking with page marks in navy (light backgrounds); PNG 1024 transparent | 70 KB | current | 2026-11-27 (new) |
| `pip/states/pip-state-asking-onlight.svg` | State asking with page marks in navy (light backgrounds); PNG 1024 transparent | 2 KB | current | 2026-11-27 (new) |
| `pip/states/pip-state-asking.png` | State asking (Pip.tsx), still pose; PNG 1024 transparent | 69 KB | current | 2026-11-27 (new) |
| `pip/states/pip-state-asking.svg` | State asking (Pip.tsx), still pose; PNG 1024 transparent | 2 KB | current | 2026-11-27 (new) |
| `pip/states/pip-state-blink.png` | State blink (Pip.tsx), still pose; PNG 1024 transparent | 60 KB | current | 2026-11-27 (new) |
| `pip/states/pip-state-blink.svg` | State blink (Pip.tsx), still pose; PNG 1024 transparent | 2 KB | current | 2026-11-27 (new) |
| `pip/states/pip-state-celebrate-onlight.png` | State celebrate with page marks in navy (light backgrounds); PNG 1024 transparent | 68 KB | current | 2026-11-27 (new) |
| `pip/states/pip-state-celebrate-onlight.svg` | State celebrate with page marks in navy (light backgrounds); PNG 1024 transparent | 2 KB | current | 2026-11-27 (new) |
| `pip/states/pip-state-celebrate.png` | State celebrate (Pip.tsx), still pose; PNG 1024 transparent | 68 KB | current | 2026-11-27 (new) |
| `pip/states/pip-state-celebrate.svg` | State celebrate (Pip.tsx), still pose; PNG 1024 transparent | 2 KB | current | 2026-11-27 (new) |
| `pip/states/pip-state-cheer-onlight.png` | State cheer with page marks in navy (light backgrounds); PNG 1024 transparent | 68 KB | current | 2026-11-27 (new) |
| `pip/states/pip-state-cheer-onlight.svg` | State cheer with page marks in navy (light backgrounds); PNG 1024 transparent | 2 KB | current | 2026-11-27 (new) |
| `pip/states/pip-state-cheer.png` | State cheer (Pip.tsx), still pose; PNG 1024 transparent | 68 KB | current | 2026-11-27 (new) |
| `pip/states/pip-state-cheer.svg` | State cheer (Pip.tsx), still pose; PNG 1024 transparent | 2 KB | current | 2026-11-27 (new) |
| `pip/states/pip-state-focused.png` | State focused (Pip.tsx), still pose; PNG 1024 transparent | 59 KB | current | 2026-11-27 (new) |
| `pip/states/pip-state-focused.svg` | State focused (Pip.tsx), still pose; PNG 1024 transparent | 2 KB | current | 2026-11-27 (new) |
| `pip/states/pip-state-idle.png` | State idle (Pip.tsx), still pose; PNG 1024 transparent | 60 KB | current | 2026-11-27 (new) |
| `pip/states/pip-state-idle.svg` | State idle (Pip.tsx), still pose; PNG 1024 transparent | 2 KB | current | 2026-11-27 (new) |
| `pip/states/pip-state-listening.png` | State listening (Pip.tsx), still pose; PNG 1024 transparent | 100 KB | current | 2026-11-27 (new) |
| `pip/states/pip-state-listening.svg` | State listening (Pip.tsx), still pose; PNG 1024 transparent | 2 KB | current | 2026-11-27 (new) |
| `pip/states/pip-state-nudge.png` | State nudge (Pip.tsx), still pose; PNG 1024 transparent | 60 KB | current | 2026-11-27 (new) |
| `pip/states/pip-state-nudge.svg` | State nudge (Pip.tsx), still pose; PNG 1024 transparent | 2 KB | current | 2026-11-27 (new) |
| `pip/states/pip-state-quiet.png` | State quiet (Pip.tsx), still pose; PNG 1024 transparent | 54 KB | current | 2026-11-27 (new) |
| `pip/states/pip-state-quiet.svg` | State quiet (Pip.tsx), still pose; PNG 1024 transparent | 2 KB | current | 2026-11-27 (new) |
| `pip/states/pip-state-sleepy-onlight.png` | State sleepy with page marks in navy (light backgrounds); PNG 1024 transparent | 63 KB | current | 2026-11-27 (new) |
| `pip/states/pip-state-sleepy-onlight.svg` | State sleepy with page marks in navy (light backgrounds); PNG 1024 transparent | 2 KB | current | 2026-11-27 (new) |
| `pip/states/pip-state-sleepy.png` | State sleepy (Pip.tsx), still pose; PNG 1024 transparent | 62 KB | current | 2026-11-27 (new) |
| `pip/states/pip-state-sleepy.svg` | State sleepy (Pip.tsx), still pose; PNG 1024 transparent | 2 KB | current | 2026-11-27 (new) |
| `pip/states/pip-state-thinking.png` | State thinking (Pip.tsx), still pose; PNG 1024 transparent | 59 KB | current | 2026-11-27 (new) |
| `pip/states/pip-state-thinking.svg` | State thinking (Pip.tsx), still pose; PNG 1024 transparent | 2 KB | current | 2026-11-27 (new) |
| `pip/states/pip-state-wake.png` | State wake (Pip.tsx), still pose; PNG 1024 transparent | 60 KB | current | 2026-11-27 (new) |
| `pip/states/pip-state-wake.svg` | State wake (Pip.tsx), still pose; PNG 1024 transparent | 2 KB | current | 2026-11-27 (new) |
| `pip/states/pip-state-working.png` | State working (Pip.tsx), still pose; PNG 1024 transparent | 64 KB | current | 2026-11-27 (new) |
| `pip/states/pip-state-working.svg` | State working (Pip.tsx), still pose; PNG 1024 transparent | 2 KB | current | 2026-11-27 (new) |
| `screens/INDEX.md` | Index of every screenshot and recording: screen, size, date, status | 27 KB | current | 2026-11-27 (new) |
| `screens/_old/appstore-2026-11-18/1-now-light.png` | Old UI capture (appstore-2026-11-18): 1-now-light | 178 KB | OUTDATED | 2026-11-18 (copy of `design/appstore/1-now-light.png`) |
| `screens/_old/appstore-2026-11-18/2-day-light.png` | Old UI capture (appstore-2026-11-18): 2-day-light | 222 KB | OUTDATED | 2026-11-18 (copy of `design/appstore/1-now-light.png`) |
| `screens/_old/appstore-2026-11-18/3-place-light.png` | Old UI capture (appstore-2026-11-18): 3-place-light | 187 KB | OUTDATED | 2026-11-18 (copy of `design/appstore/1-now-light.png`) |
| `screens/_old/appstore-2026-11-18/4-week-light.png` | Old UI capture (appstore-2026-11-18): 4-week-light | 207 KB | OUTDATED | 2026-11-18 (copy of `design/appstore/1-now-light.png`) |
| `screens/_old/appstore-2026-11-18/5-band-light.png` | Old UI capture (appstore-2026-11-18): 5-band-light | 226 KB | OUTDATED | 2026-11-18 (copy of `design/appstore/1-now-light.png`) |
| `screens/_old/appstore-2026-11-18/6-privacy-light.png` | Old UI capture (appstore-2026-11-18): 6-privacy-light | 211 KB | OUTDATED | 2026-11-18 (copy of `design/appstore/1-now-light.png`) |
| `screens/_old/appstore-2026-11-18/7-outbox-light.png` | Old UI capture (appstore-2026-11-18): 7-outbox-light | 130 KB | OUTDATED | 2026-11-18 (copy of `design/appstore/1-now-light.png`) |
| `screens/_old/marketing-ui15-final-2026-11-26/01-now-class-dark.png` | Old UI capture (marketing-ui15-final-2026-11-26): 01-now-class-dark | 64 KB | OUTDATED | 2026-11-26 (copy of `marketing/ui15/final-light/01-now-class.png`) |
| `screens/_old/marketing-ui15-final-2026-11-26/01-now-class-light.png` | Old UI capture (marketing-ui15-final-2026-11-26): 01-now-class-light | 63 KB | OUTDATED | 2026-11-26 (copy of `marketing/ui15/final-light/01-now-class.png`) |
| `screens/_old/marketing-ui15-final-2026-11-26/02-now-task-dark.png` | Old UI capture (marketing-ui15-final-2026-11-26): 02-now-task-dark | 66 KB | OUTDATED | 2026-11-26 (copy of `marketing/ui15/final-light/01-now-class.png`) |
| `screens/_old/marketing-ui15-final-2026-11-26/02-now-task-light.png` | Old UI capture (marketing-ui15-final-2026-11-26): 02-now-task-light | 63 KB | OUTDATED | 2026-11-26 (copy of `marketing/ui15/final-light/01-now-class.png`) |
| `screens/_old/marketing-ui15-final-2026-11-26/03-day-dark.png` | Old UI capture (marketing-ui15-final-2026-11-26): 03-day-dark | 76 KB | OUTDATED | 2026-11-26 (copy of `marketing/ui15/final-light/01-now-class.png`) |
| `screens/_old/marketing-ui15-final-2026-11-26/03-day-light.png` | Old UI capture (marketing-ui15-final-2026-11-26): 03-day-light | 72 KB | OUTDATED | 2026-11-26 (copy of `marketing/ui15/final-light/01-now-class.png`) |
| `screens/_old/marketing-ui15-final-2026-11-26/04-day-bottom-dark.png` | Old UI capture (marketing-ui15-final-2026-11-26): 04-day-bottom-dark | 70 KB | OUTDATED | 2026-11-26 (copy of `marketing/ui15/final-light/01-now-class.png`) |
| `screens/_old/marketing-ui15-final-2026-11-26/04-day-bottom-light.png` | Old UI capture (marketing-ui15-final-2026-11-26): 04-day-bottom-light | 67 KB | OUTDATED | 2026-11-26 (copy of `marketing/ui15/final-light/01-now-class.png`) |
| `screens/_old/marketing-ui15-final-2026-11-26/05-week-dark.png` | Old UI capture (marketing-ui15-final-2026-11-26): 05-week-dark | 71 KB | OUTDATED | 2026-11-26 (copy of `marketing/ui15/final-light/01-now-class.png`) |
| `screens/_old/marketing-ui15-final-2026-11-26/05-week-light.png` | Old UI capture (marketing-ui15-final-2026-11-26): 05-week-light | 68 KB | OUTDATED | 2026-11-26 (copy of `marketing/ui15/final-light/01-now-class.png`) |
| `screens/_old/marketing-ui15-final-2026-11-26/06-week-bottom-dark.png` | Old UI capture (marketing-ui15-final-2026-11-26): 06-week-bottom-dark | 66 KB | OUTDATED | 2026-11-26 (copy of `marketing/ui15/final-light/01-now-class.png`) |
| `screens/_old/marketing-ui15-final-2026-11-26/06-week-bottom-light.png` | Old UI capture (marketing-ui15-final-2026-11-26): 06-week-bottom-light | 64 KB | OUTDATED | 2026-11-26 (copy of `marketing/ui15/final-light/01-now-class.png`) |
| `screens/_old/marketing-ui15-final-2026-11-26/07-talk-dark.png` | Old UI capture (marketing-ui15-final-2026-11-26): 07-talk-dark | 47 KB | OUTDATED | 2026-11-26 (copy of `marketing/ui15/final-light/01-now-class.png`) |
| `screens/_old/marketing-ui15-final-2026-11-26/07-talk-light.png` | Old UI capture (marketing-ui15-final-2026-11-26): 07-talk-light | 47 KB | OUTDATED | 2026-11-26 (copy of `marketing/ui15/final-light/01-now-class.png`) |
| `screens/_old/marketing-ui15-final-2026-11-26/08-you-dark.png` | Old UI capture (marketing-ui15-final-2026-11-26): 08-you-dark | 57 KB | OUTDATED | 2026-11-26 (copy of `marketing/ui15/final-light/01-now-class.png`) |
| `screens/_old/marketing-ui15-final-2026-11-26/08-you-light.png` | Old UI capture (marketing-ui15-final-2026-11-26): 08-you-light | 54 KB | OUTDATED | 2026-11-26 (copy of `marketing/ui15/final-light/01-now-class.png`) |
| `screens/_old/marketing-ui15-final-2026-11-26/09-you-bottom-dark.png` | Old UI capture (marketing-ui15-final-2026-11-26): 09-you-bottom-dark | 53 KB | OUTDATED | 2026-11-26 (copy of `marketing/ui15/final-light/01-now-class.png`) |
| `screens/_old/marketing-ui15-final-2026-11-26/09-you-bottom-light.png` | Old UI capture (marketing-ui15-final-2026-11-26): 09-you-bottom-light | 50 KB | OUTDATED | 2026-11-26 (copy of `marketing/ui15/final-light/01-now-class.png`) |
| `screens/_old/qa-app-360-2026-11-18/agents-draft-dark.png` | Old UI capture (qa-app-360-2026-11-18): agents-draft-dark | 34 KB | OUTDATED | 2026-11-18 (copy of `design/qa/app-360/now-light.png`) |
| `screens/_old/qa-app-360-2026-11-18/agents-draft-light.png` | Old UI capture (qa-app-360-2026-11-18): agents-draft-light | 36 KB | OUTDATED | 2026-11-18 (copy of `design/qa/app-360/now-light.png`) |
| `screens/_old/qa-app-360-2026-11-18/band-dark.png` | Old UI capture (qa-app-360-2026-11-18): band-dark | 46 KB | OUTDATED | 2026-11-18 (copy of `design/qa/app-360/now-light.png`) |
| `screens/_old/qa-app-360-2026-11-18/band-light.png` | Old UI capture (qa-app-360-2026-11-18): band-light | 48 KB | OUTDATED | 2026-11-18 (copy of `design/qa/app-360/now-light.png`) |
| `screens/_old/qa-app-360-2026-11-18/day-dark.png` | Old UI capture (qa-app-360-2026-11-18): day-dark | 57 KB | OUTDATED | 2026-11-18 (copy of `design/qa/app-360/now-light.png`) |
| `screens/_old/qa-app-360-2026-11-18/day-light.png` | Old UI capture (qa-app-360-2026-11-18): day-light | 58 KB | OUTDATED | 2026-11-18 (copy of `design/qa/app-360/now-light.png`) |
| `screens/_old/qa-app-360-2026-11-18/moment-listen-dark.png` | Old UI capture (qa-app-360-2026-11-18): moment-listen-dark | 14 KB | OUTDATED | 2026-11-18 (copy of `design/qa/app-360/now-light.png`) |
| `screens/_old/qa-app-360-2026-11-18/moment-listen-light.png` | Old UI capture (qa-app-360-2026-11-18): moment-listen-light | 14 KB | OUTDATED | 2026-11-18 (copy of `design/qa/app-360/now-light.png`) |
| `screens/_old/qa-app-360-2026-11-18/moment-replan-dark.png` | Old UI capture (qa-app-360-2026-11-18): moment-replan-dark | 25 KB | OUTDATED | 2026-11-18 (copy of `design/qa/app-360/now-light.png`) |
| `screens/_old/qa-app-360-2026-11-18/moment-replan-light.png` | Old UI capture (qa-app-360-2026-11-18): moment-replan-light | 25 KB | OUTDATED | 2026-11-18 (copy of `design/qa/app-360/now-light.png`) |
| `screens/_old/qa-app-360-2026-11-18/move-dark.png` | Old UI capture (qa-app-360-2026-11-18): move-dark | 41 KB | OUTDATED | 2026-11-18 (copy of `design/qa/app-360/now-light.png`) |
| `screens/_old/qa-app-360-2026-11-18/move-light.png` | Old UI capture (qa-app-360-2026-11-18): move-light | 41 KB | OUTDATED | 2026-11-18 (copy of `design/qa/app-360/now-light.png`) |
| `screens/_old/qa-app-360-2026-11-18/now-dark.png` | Old UI capture (qa-app-360-2026-11-18): now-dark | 45 KB | OUTDATED | 2026-11-18 (copy of `design/qa/app-360/now-light.png`) |
| `screens/_old/qa-app-360-2026-11-18/now-light.png` | Old UI capture (qa-app-360-2026-11-18): now-light | 45 KB | OUTDATED | 2026-11-18 (copy of `design/qa/app-360/now-light.png`) |
| `screens/_old/qa-app-360-2026-11-18/onboarding-dark.png` | Old UI capture (qa-app-360-2026-11-18): onboarding-dark | 14 KB | OUTDATED | 2026-11-18 (copy of `design/qa/app-360/now-light.png`) |
| `screens/_old/qa-app-360-2026-11-18/onboarding-light.png` | Old UI capture (qa-app-360-2026-11-18): onboarding-light | 14 KB | OUTDATED | 2026-11-18 (copy of `design/qa/app-360/now-light.png`) |
| `screens/_old/qa-app-360-2026-11-18/privacy-dark.png` | Old UI capture (qa-app-360-2026-11-18): privacy-dark | 43 KB | OUTDATED | 2026-11-18 (copy of `design/qa/app-360/now-light.png`) |
| `screens/_old/qa-app-360-2026-11-18/privacy-light.png` | Old UI capture (qa-app-360-2026-11-18): privacy-light | 45 KB | OUTDATED | 2026-11-18 (copy of `design/qa/app-360/now-light.png`) |
| `screens/_old/qa-app-360-2026-11-18/talk-dark.png` | Old UI capture (qa-app-360-2026-11-18): talk-dark | 28 KB | OUTDATED | 2026-11-18 (copy of `design/qa/app-360/now-light.png`) |
| `screens/_old/qa-app-360-2026-11-18/talk-light.png` | Old UI capture (qa-app-360-2026-11-18): talk-light | 28 KB | OUTDATED | 2026-11-18 (copy of `design/qa/app-360/now-light.png`) |
| `screens/_old/qa-app-360-2026-11-18/week-dark.png` | Old UI capture (qa-app-360-2026-11-18): week-dark | 54 KB | OUTDATED | 2026-11-18 (copy of `design/qa/app-360/now-light.png`) |
| `screens/_old/qa-app-360-2026-11-18/week-light.png` | Old UI capture (qa-app-360-2026-11-18): week-light | 55 KB | OUTDATED | 2026-11-18 (copy of `design/qa/app-360/now-light.png`) |
| `screens/_old/qa-app-360-2026-11-18/you-dark.png` | Old UI capture (qa-app-360-2026-11-18): you-dark | 52 KB | OUTDATED | 2026-11-18 (copy of `design/qa/app-360/now-light.png`) |
| `screens/_old/qa-app-360-2026-11-18/you-light.png` | Old UI capture (qa-app-360-2026-11-18): you-light | 55 KB | OUTDATED | 2026-11-18 (copy of `design/qa/app-360/now-light.png`) |
| `screens/_old/social-2026-11-18/contact-sheets.png` | Old UI capture (social-2026-11-18): contact-sheets | 648 KB | OUTDATED | 2026-11-18 (copy of `design/social/contact-sheets.png`) |
| `screens/_old/store-final-v3-2026-11-18/contact-sheet.png` | Old UI capture (store-final-v3-2026-11-18): contact-sheet | 774 KB | OUTDATED | 2026-11-18 (copy of `design/store/final-v3/contact-sheet.png`) |
| `screens/dark/onboarding/ob-01-hello-dark.png` | Onboarding ob-01-hello, web render, 1290 x 2796 | 136 KB | current | 2026-11-27 (new) |
| `screens/dark/onboarding/ob-02-name-dark.png` | Onboarding ob-02-name, web render, 1290 x 2796 | 102 KB | current | 2026-11-27 (new) |
| `screens/dark/onboarding/ob-02b-name-filled-dark.png` | Onboarding ob-02b-name-filled, web render, 1290 x 2796 | 115 KB | current | 2026-11-27 (new) |
| `screens/dark/onboarding/ob-03-pip-dark.png` | Onboarding ob-03-pip, web render, 1290 x 2796 | 125 KB | current | 2026-11-27 (new) |
| `screens/dark/onboarding/ob-04-awake-dark.png` | Onboarding ob-04-awake, web render, 1290 x 2796 | 125 KB | current | 2026-11-27 (new) |
| `screens/dark/onboarding/ob-05-calendar-dark.png` | Onboarding ob-05-calendar, web render, 1290 x 2796 | 80 KB | current | 2026-11-27 (new) |
| `screens/dark/onboarding/ob-06-more-dark.png` | Onboarding ob-06-more, web render, 1290 x 2796 | 123 KB | current | 2026-11-27 (new) |
| `screens/dark/onboarding/ob-07-buzz-dark.png` | Onboarding ob-07-buzz, web render, 1290 x 2796 | 132 KB | current | 2026-11-27 (new) |
| `screens/dark/onboarding/ob-08-band-dark.png` | Onboarding ob-08-band, web render, 1290 x 2796 | 100 KB | current | 2026-11-27 (new) |
| `screens/dark/onboarding/ob-09-ai-dark.png` | Onboarding ob-09-ai, web render, 1290 x 2796 | 178 KB | current | 2026-11-27 (new) |
| `screens/dark/onboarding/ob-10-after-dark.png` | Onboarding ob-10-after, web render, 1290 x 2796 | 208 KB | current | 2026-11-27 (new) |
| `screens/dark/sheets/11-privacy-dark.png` | Sheet or moment 11-privacy, web render, 1290 x 2796 | 200 KB | current | 2026-11-27 (new) |
| `screens/dark/sheets/12-whatiknow-dark.png` | Sheet or moment 12-whatiknow, web render, 1290 x 2796 | 220 KB | current | 2026-11-27 (new) |
| `screens/dark/sheets/13-account-dark.png` | Sheet or moment 13-account, web render, 1290 x 2796 | 91 KB | current | 2026-11-27 (new) |
| `screens/dark/sheets/14-help-dark.png` | Sheet or moment 14-help, web render, 1290 x 2796 | 134 KB | current | 2026-11-27 (new) |
| `screens/dark/sheets/15-notifications-dark.png` | Sheet or moment 15-notifications, web render, 1290 x 2796 | 115 KB | current | 2026-11-27 (new) |
| `screens/dark/sheets/16-band-dark.png` | Sheet or moment 16-band, web render, 1290 x 2796 | 113 KB | current | 2026-11-27 (new) |
| `screens/dark/sheets/17-feedback-dark.png` | Sheet or moment 17-feedback, web render, 1290 x 2796 | 69 KB | current | 2026-11-27 (new) |
| `screens/dark/sheets/18-connections-dark.png` | Sheet or moment 18-connections, web render, 1290 x 2796 | 267 KB | current | 2026-11-27 (new) |
| `screens/dark/sheets/19-why-dark.png` | Sheet or moment 19-why, web render, 1290 x 2796 | 250 KB | current | 2026-11-27 (new) |
| `screens/dark/sheets/20-place-dark.png` | Sheet or moment 20-place, web render, 1290 x 2796 | 258 KB | current | 2026-11-27 (new) |
| `screens/dark/sheets/21-late-dark.png` | Sheet or moment 21-late, web render, 1290 x 2796 | 192 KB | current | 2026-11-27 (new) |
| `screens/dark/sheets/24-buzz-dark.png` | Sheet or moment 24-buzz, web render, 1290 x 2796 | 165 KB | current | 2026-11-27 (new) |
| `screens/dark/sheets/25-add-dark.png` | Sheet or moment 25-add, web render, 1290 x 2796 | 58 KB | current | 2026-11-27 (new) |
| `screens/dark/sheets/26-move-dark.png` | Sheet or moment 26-move, web render, 1290 x 2796 | 85 KB | current | 2026-11-27 (new) |
| `screens/dark/sheets/27-pipname-dark.png` | Sheet or moment 27-pipname, web render, 1290 x 2796 | 168 KB | current | 2026-11-27 (new) |
| `screens/dark/sheets/28-color-dark.png` | Sheet or moment 28-color, web render, 1290 x 2796 | 214 KB | current | 2026-11-27 (new) |
| `screens/dark/tabs/01-now-class-dark.png` | Main tab screen 01-now-class, web render of the iPhone app, 1290 x 2796 | 233 KB | current | 2026-11-27 (new) |
| `screens/dark/tabs/02-now-task-dark.png` | Main tab screen 02-now-task, web render of the iPhone app, 1290 x 2796 | 246 KB | current | 2026-11-27 (new) |
| `screens/dark/tabs/03-day-dark.png` | Main tab screen 03-day, web render of the iPhone app, 1290 x 2796 | 294 KB | current | 2026-11-27 (new) |
| `screens/dark/tabs/04-day-bottom-dark.png` | Main tab screen 04-day-bottom, web render of the iPhone app, 1290 x 2796 | 265 KB | current | 2026-11-27 (new) |
| `screens/dark/tabs/05-week-dark.png` | Main tab screen 05-week, web render of the iPhone app, 1290 x 2796 | 260 KB | current | 2026-11-27 (new) |
| `screens/dark/tabs/06-week-bottom-dark.png` | Main tab screen 06-week-bottom, web render of the iPhone app, 1290 x 2796 | 269 KB | current | 2026-11-27 (new) |
| `screens/dark/tabs/07-talk-dark.png` | Main tab screen 07-talk, web render of the iPhone app, 1290 x 2796 | 169 KB | current | 2026-11-27 (new) |
| `screens/dark/tabs/08-you-dark.png` | Main tab screen 08-you, web render of the iPhone app, 1290 x 2796 | 213 KB | current | 2026-11-27 (new) |
| `screens/dark/tabs/09-you-bottom-dark.png` | Main tab screen 09-you-bottom, web render of the iPhone app, 1290 x 2796 | 192 KB | current | 2026-11-27 (new) |
| `screens/light/onboarding/ob-01-hello-light.png` | Onboarding ob-01-hello, web render, 1290 x 2796 | 131 KB | current | 2026-11-27 (new) |
| `screens/light/onboarding/ob-02-name-light.png` | Onboarding ob-02-name, web render, 1290 x 2796 | 100 KB | current | 2026-11-27 (new) |
| `screens/light/onboarding/ob-02b-name-filled-light.png` | Onboarding ob-02b-name-filled, web render, 1290 x 2796 | 112 KB | current | 2026-11-27 (new) |
| `screens/light/onboarding/ob-03-pip-light.png` | Onboarding ob-03-pip, web render, 1290 x 2796 | 120 KB | current | 2026-11-27 (new) |
| `screens/light/onboarding/ob-04-awake-light.png` | Onboarding ob-04-awake, web render, 1290 x 2796 | 120 KB | current | 2026-11-27 (new) |
| `screens/light/onboarding/ob-05-calendar-light.png` | Onboarding ob-05-calendar, web render, 1290 x 2796 | 78 KB | current | 2026-11-27 (new) |
| `screens/light/onboarding/ob-06-more-light.png` | Onboarding ob-06-more, web render, 1290 x 2796 | 121 KB | current | 2026-11-27 (new) |
| `screens/light/onboarding/ob-07-buzz-light.png` | Onboarding ob-07-buzz, web render, 1290 x 2796 | 128 KB | current | 2026-11-27 (new) |
| `screens/light/onboarding/ob-08-band-light.png` | Onboarding ob-08-band, web render, 1290 x 2796 | 97 KB | current | 2026-11-27 (new) |
| `screens/light/onboarding/ob-09-ai-light.png` | Onboarding ob-09-ai, web render, 1290 x 2796 | 175 KB | current | 2026-11-27 (new) |
| `screens/light/onboarding/ob-10-after-light.png` | Onboarding ob-10-after, web render, 1290 x 2796 | 218 KB | current | 2026-11-27 (new) |
| `screens/light/sheets/11-privacy-light.png` | Sheet or moment 11-privacy, web render, 1290 x 2796 | 214 KB | current | 2026-11-27 (new) |
| `screens/light/sheets/12-whatiknow-light.png` | Sheet or moment 12-whatiknow, web render, 1290 x 2796 | 222 KB | current | 2026-11-27 (new) |
| `screens/light/sheets/13-account-light.png` | Sheet or moment 13-account, web render, 1290 x 2796 | 102 KB | current | 2026-11-27 (new) |
| `screens/light/sheets/14-help-light.png` | Sheet or moment 14-help, web render, 1290 x 2796 | 147 KB | current | 2026-11-27 (new) |
| `screens/light/sheets/15-notifications-light.png` | Sheet or moment 15-notifications, web render, 1290 x 2796 | 119 KB | current | 2026-11-27 (new) |
| `screens/light/sheets/16-band-light.png` | Sheet or moment 16-band, web render, 1290 x 2796 | 118 KB | current | 2026-11-27 (new) |
| `screens/light/sheets/17-feedback-light.png` | Sheet or moment 17-feedback, web render, 1290 x 2796 | 68 KB | current | 2026-11-27 (new) |
| `screens/light/sheets/18-connections-light.png` | Sheet or moment 18-connections, web render, 1290 x 2796 | 261 KB | current | 2026-11-27 (new) |
| `screens/light/sheets/19-why-light.png` | Sheet or moment 19-why, web render, 1290 x 2796 | 256 KB | current | 2026-11-27 (new) |
| `screens/light/sheets/20-place-light.png` | Sheet or moment 20-place, web render, 1290 x 2796 | 251 KB | current | 2026-11-27 (new) |
| `screens/light/sheets/21-late-light.png` | Sheet or moment 21-late, web render, 1290 x 2796 | 192 KB | current | 2026-11-27 (new) |
| `screens/light/sheets/24-buzz-light.png` | Sheet or moment 24-buzz, web render, 1290 x 2796 | 175 KB | current | 2026-11-27 (new) |
| `screens/light/sheets/25-add-light.png` | Sheet or moment 25-add, web render, 1290 x 2796 | 57 KB | current | 2026-11-27 (new) |
| `screens/light/sheets/26-move-light.png` | Sheet or moment 26-move, web render, 1290 x 2796 | 89 KB | current | 2026-11-27 (new) |
| `screens/light/sheets/27-pipname-light.png` | Sheet or moment 27-pipname, web render, 1290 x 2796 | 160 KB | current | 2026-11-27 (new) |
| `screens/light/sheets/28-color-light.png` | Sheet or moment 28-color, web render, 1290 x 2796 | 197 KB | current | 2026-11-27 (new) |
| `screens/light/tabs/01-now-class-light.png` | Main tab screen 01-now-class, web render of the iPhone app, 1290 x 2796 | 226 KB | current | 2026-11-27 (new) |
| `screens/light/tabs/02-now-task-light.png` | Main tab screen 02-now-task, web render of the iPhone app, 1290 x 2796 | 236 KB | current | 2026-11-27 (new) |
| `screens/light/tabs/03-day-light.png` | Main tab screen 03-day, web render of the iPhone app, 1290 x 2796 | 279 KB | current | 2026-11-27 (new) |
| `screens/light/tabs/04-day-bottom-light.png` | Main tab screen 04-day-bottom, web render of the iPhone app, 1290 x 2796 | 256 KB | current | 2026-11-27 (new) |
| `screens/light/tabs/05-week-light.png` | Main tab screen 05-week, web render of the iPhone app, 1290 x 2796 | 249 KB | current | 2026-11-27 (new) |
| `screens/light/tabs/06-week-bottom-light.png` | Main tab screen 06-week-bottom, web render of the iPhone app, 1290 x 2796 | 257 KB | current | 2026-11-27 (new) |
| `screens/light/tabs/07-talk-light.png` | Main tab screen 07-talk, web render of the iPhone app, 1290 x 2796 | 168 KB | current | 2026-11-27 (new) |
| `screens/light/tabs/08-you-light.png` | Main tab screen 08-you, web render of the iPhone app, 1290 x 2796 | 196 KB | current | 2026-11-27 (new) |
| `screens/light/tabs/09-you-bottom-light.png` | Main tab screen 09-you-bottom, web render of the iPhone app, 1290 x 2796 | 178 KB | current | 2026-11-27 (new) |
| `screens/recordings/01-day-open-dark-1290x2796.mp4` | Screen recording 01-day-open (dark), 1290 x 2796, 30 fps | 759 KB | current | 2026-11-27 (new) |
| `screens/recordings/01-day-open-light-1290x2796.mp4` | Screen recording 01-day-open (light), 1290 x 2796, 30 fps | 708 KB | current | 2026-11-27 (new) |
| `screens/recordings/02-replan-running-late-dark-1290x2796.mp4` | Screen recording 02-replan-running-late (dark), 1290 x 2796, 30 fps | 543 KB | current | 2026-11-27 (new) |
| `screens/recordings/02-replan-running-late-light-1290x2796.mp4` | Screen recording 02-replan-running-late (light), 1290 x 2796, 30 fps | 554 KB | current | 2026-11-27 (new) |
| `screens/recordings/03-day-move-suggestion-dark-1290x2796.mp4` | Screen recording 03-day-move-suggestion (dark), 1290 x 2796, 30 fps | 410 KB | current | 2026-11-27 (new) |
| `screens/recordings/03-day-move-suggestion-light-1290x2796.mp4` | Screen recording 03-day-move-suggestion (light), 1290 x 2796, 30 fps | 388 KB | current | 2026-11-27 (new) |
| `screens/recordings/04-talk-hold-mic-dark-1290x2796.mp4` | Screen recording 04-talk-hold-mic (dark), 1290 x 2796, 30 fps | 392 KB | current | 2026-11-27 (new) |
| `screens/recordings/04-talk-hold-mic-light-1290x2796.mp4` | Screen recording 04-talk-hold-mic (light), 1290 x 2796, 30 fps | 314 KB | current | 2026-11-27 (new) |
| `screens/recordings/05-week-view-dark-1290x2796.mp4` | Screen recording 05-week-view (dark), 1290 x 2796, 30 fps | 650 KB | current | 2026-11-27 (new) |
| `screens/recordings/05-week-view-light-1290x2796.mp4` | Screen recording 05-week-view (light), 1290 x 2796, 30 fps | 624 KB | current | 2026-11-27 (new) |
| `screens/recordings/06-week-place-task-dark-1290x2796.mp4` | Screen recording 06-week-place-task (dark), 1290 x 2796, 30 fps | 1.1 MB | current | 2026-11-27 (new) |
| `screens/recordings/06-week-place-task-light-1290x2796.mp4` | Screen recording 06-week-place-task (light), 1290 x 2796, 30 fps | 1.2 MB | current | 2026-11-27 (new) |
| `sound/beep.wav` | The app's hold-to-talk start beep, 880 Hz, 0.18 s (copy of app/src/voice/beep.wav) | 8 KB | current | 2026-11-18 (copy of `app/src/voice/beep.wav`) |
