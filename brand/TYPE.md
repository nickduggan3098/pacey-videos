# Pacey type

Read from the app code on this branch. The fonts load in `app/app/_layout.tsx:3-4` and `:106`; the weight-to-font map is `app/src/theme/tokens.ts:5` (last changed 2026-11-27).

## Families and weights the app uses

| Weight | Font family (file in `fonts/`) | Used for |
| --- | --- | --- |
| 400 | Hanken Grotesk Regular (`HankenGrotesk_400Regular.ttf`) | body text, `.sub`, `.small` |
| 500 | Hanken Grotesk Medium (`HankenGrotesk_500Medium.ttf`) | subtitles under titles, captions, tab labels, times under rows |
| 600 | Hanken Grotesk SemiBold (`HankenGrotesk_600SemiBold.ttf`) | row titles, times, button labels in the type scale, small date line above titles |
| 700 | Bricolage Grotesque Bold (`BricolageGrotesque_700Bold.ttf`) | headings in the type scale (`title`, `lt`, `h1`, `date`, `bignum`), chips, card numbers |
| 800 | Bricolage Grotesque ExtraBold (`BricolageGrotesque_800ExtraBold.ttf`) | screen titles (Now, Today, This week, Talk, You), the big Now number, task title on Now, card headlines, labels on orange buttons |

Code comment (`theme/tokens.ts:4`): "body weights 400 to 600 are Hanken Grotesk, display weights 700 and 800 are Bricolage Grotesque."

Not current:

- `CLAUDE.md` and `docs/brand-draft.md` still name Rubik for the app. The app no longer loads Rubik for its screens (`@expo-google-fonts/rubik` is still installed). Rubik is outdated in the app.
- Rubik 700 is still the website font and the only defined wordmark font (pacey-web `components/Logo.tsx`, 2026-11-17: "pacey", Rubik 700, letter-spacing -0.03em). `fonts/Rubik_700Bold.ttf` is here for the wordmark only. The app's own display face is Bricolage Grotesque, so the founder should confirm which face the wordmark keeps (see `MISSING.md`).

## Sizes on the current screens (language E)

| Element | Font, size / line height, tracking | Source |
| --- | --- | --- |
| Screen title (Now, Today, This week, Talk, You) | Bricolage 800, 34 / 38, -0.68 | `app/src/r14/LargeHeader.tsx:7-20` |
| Date line above the title ("Wed, Nov 25") | Hanken 600, 15 / 18, muted | `app/src/r14/LargeHeader.tsx:16` |
| Big Now number ("34") | Bricolage 800, 64 / 68, -2.5, tabular numbers | `app/src/r14/NowParts.tsx:61` |
| Task title on Now ("Case memo, part 1") | Bricolage 800, 30 / 33, -0.6, centred | `app/src/r14/NowParts.tsx:113` |
| Onboarding title ("Your name") | Bricolage 800, 30 / 33, -0.6 | `app/src/screens/onboarding/e/kit.tsx:21` |
| Onboarding subtitle | Hanken 500, 17 / 24, muted | `app/src/screens/onboarding/e/kit.tsx:25` |
| Onboarding row title / note | weight 700 at 17 (Bricolage 700); note weight 600 at 16 / 22, muted (Hanken 600) | `app/src/screens/onboarding/e/kit.tsx:57,91` |
| Morning card headline ("10 left, next 11:15") | Bricolage 800, 20 / 24, -0.4 | `app/src/morning/MorningCard.tsx` |
| Day row title | Hanken 600, 17 / 21 (16 / 20 narrow), -0.2 | `app/src/screens/day/e/RowE.tsx:64` |
| Day row times and durations | Hanken 600, 15, tabular for times | `app/src/screens/day/e/RowE.tsx:78,102` |
| NOW chip on the current block ("NOW, 34 MIN LEFT") | Bricolage 700, 11, +0.6, uppercase | `app/src/screens/day/e/RowE.tsx:59` |
| Label on orange buttons (Done, Approve) | Bricolage 800, 19 to 20, color `#0F213C` | `app/src/r14/NowParts.tsx:93`, `app/src/screens/talk/e/TalkE.tsx:119` |
| Type scale tokens (older screens and sheets) | `lt` / `h1` 40 / 40 -1.4 (700); `title` 24 -0.48 (700); `body` 17 (400); `btn` 17 (600); `sub` 15 (400); `small` 13 (400); `caps` 13 (600); `bignum` 48 / 48 -2.16 (700) | `app/src/theme/tokens.ts:156-` |

Most common sizes in the E screens: 15 (49 uses), 17 (22), 16 (14), 20 (12), 24 (6). Text scales with Dynamic Type up to a cap (titles 1.2 to 1.3, body 2 to 3).

## House rules for type (from `CLAUDE.md` and code comments)

- No italics. No em dashes. No gradients on text. No dot separators.
- Numbers are digits and times carry AM or PM (`docs/brand-draft.md`, voice rules; `r14/freeTime.ts` "times carry AM or PM like the rest of the app").
- One line where possible: the UI15 round keeps card lines to one line (for example `app/src/morning/copy.ts`: "UI15: honest while a task is running, one line").
- With iOS Bold Text on, weights 400 and 500 step up one weight (`app/src/ui/Text.tsx:31`).
- Screen titles are short nouns: Now, Today, This week, Talk, You.

## Font licenses

All three families are under the SIL Open Font License 1.1, which allows copying and redistribution when the license travels with the font. The license texts are copied next to the fonts:

- `fonts/OFL-HankenGrotesk.txt` (Copyright 2021 The Hanken Grotesk Project Authors)
- `fonts/OFL-BricolageGrotesque.txt` (Copyright 2022 The Bricolage Grotesque Project Authors)
- `fonts/OFL-Rubik.txt` (Copyright 2015 The Rubik Project Authors)

The TTF files come from the app's installed packages `@expo-google-fonts/hanken-grotesk` 0.4.3, `@expo-google-fonts/bricolage-grotesque` 0.4.1 and `@expo-google-fonts/rubik` 0.4.2 (packaging under the MIT license by Expo). The OFL forbids selling the fonts on their own and using the reserved font names for modified versions; using them in videos and graphics is allowed.
