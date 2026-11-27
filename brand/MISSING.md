# Missing

What a video producer would want that the repo does not have, or that this kit could only approximate. Each item ends with one ask for Nick.

## Logo and marks

1. Approved horizontal lockup with the current Pip. The only lockup in code is the website's (`pacey-web/components/Logo.tsx`), and it uses the old navy face. `logos/lockup-pip-pacey-*` and `logos/lockup-badge-pacey-*` reuse its spacing with today's Pip but nobody has approved them. Ask: "Which lockup do we use with Pip: face, badge, or neither?"
2. Wordmark typeface decision. The wordmark is Rubik 700 (website), while the app's display font is now Bricolage Grotesque 800. Ask: "Should the pacey wordmark stay Rubik 700 or move to Bricolage Grotesque?"
3. Dark-mode badge. The code draws the badge circle navy `#10223D` in both modes, so on the dark page `#0B1729` its edge almost disappears. No lighter variant exists. Ask: "Is the navy badge fine on dark backgrounds, or do you want a lighter ring for dark?"
4. Brand rules doc for the new Pip. `design/brand/README.md` and `docs/brand-draft.md` still say Pacey is always navy with orange eyes. Ask: "Can we mark design/brand/README.md as replaced by the orange Pip?"
5. Clear-space and minimum-size rules. The code only says Pip "reads in light and dark and at 24 px". Ask: "What clear space around Pip and the wordmark do you want?"
6. Android notification icon in the Pip shape. `app/assets/notification-icon.png` (still wired in `app.json`) is the old stone silhouette from Nov 18. Ask: "Do you want a Pip silhouette notification icon?"
7. Pip widget drawing. `app/targets/widget/PipView.swift` draws a different, older Pip for the iOS widget; there is no render of it here. Ask: "Is the widget Pip still meant to match Pip.tsx?"
8. Expressions asked for that the current Pip does not have: cap (graduation cap), sun (sunglasses), feed. They exist only on the old navy character (`pip/legacy-outdated/`). Ask: "Do you want cap, sunglasses or feed poses drawn for the orange Pip?"

## Screens and recordings

9. Native iOS captures. Every screenshot and recording is a web render of the app in Chromium, not an iPhone or the iOS simulator (no simulator here). It lacks the iOS status bar, Dynamic Island, home indicator, system sheets (notification and calendar permission prompts), Live Activities, the widget and haptics. Ask: "Can you record 2 or 3 screens on your iPhone (Now, Day, Talk) so we have the real device frame?"
10. Calendar blocks arriving from a real calendar. The web build can only show demo data, so there is no recording of a Google or Apple calendar syncing in. The closest are `06-week-place-task` (a task lands in the day) and `02-replan-running-late`. Ask: "Can you screen-record connecting your calendar on the phone with a test calendar of made-up events?"
11. Talk with real speech. In the web render the mic shows "I’m listening" and the rings, but no words are transcribed and Pip does not answer a spoken request. Ask: "Can you record one hold-to-talk on the phone saying a made-up request like moving Gym to 6?"
12. Approve before send (outbox) in the new UI. The approve card for a drafted text or email (`app/src/components/review-r13/ReviewSheet.tsx`) could not be reached in the web build without the AI backend. Only the replan Approve (`sheets/21-late`, `recordings/02-replan-running-late`) is captured. The old outbox frames in `screens/_old/` show the old UI. Ask: "Can you trigger a draft on the phone and screenshot the approve sheet with a made-up recipient?"
13. Band visuals. No current photo or render of the pebble on a band is in the app or design folders for marketing, and the store copy says the band is not for sale. Ask: "Can videos show the band, and if so, which photo or render?"
14. Moments screens. The old full-screen moments (`app/app/moments/*`: start, nudge, listen, lock, replan, close) were not captured; in the new UI the same moments live in Now, Talk and the Tonight / Tomorrow flow. Tonight and Tomorrow (day close) were not captured either. Ask: "Do you want Tonight and Plan tomorrow screens in the kit?"
15. Code drift. The captures come from the newest local `app/ui15` build (49da703, web export of 2026-11-27 15:16 ET), three commits ahead of this branch's base 59872f8. The one visible difference found: the task sheet (`sheets/19-why`) shows "Mark done" and "Delete" buttons that are not in this branch's code. Ask: "Is app/ui15 at 49da703 the version to show in videos?"

## Words and claims

16. Landing page copy for getpacey.com as it is live today. The `pacey-web` repo (last commit Nov 17) uses the old navy face and the energy headline "Pacey plans your day around your energy.", while the App Store subtitle moved to "Moves you through your day" on Nov 22. Ask: "Which headline should the videos use: energy, or moves you through your day?"
17. Pro and pricing. The app says "Free during launch." and the store promo text says "Pro starts December 2."; no Pro features or prices are written anywhere. Ask: "Can videos mention Pro or December 2?"
18. Social handle. The website uses `@wearpacey` (`pacey-web/lib/site.ts`) and the old social frames use `@getpacey` (`design/social/compose-social.mjs`). Ask: "Which Instagram handle goes on the videos?"
19. Waitlist link. The site's fallback URL is `https://www.getpacey.com` and the store listing uses `https://wearpacey.vercel.app`; the waitlist page is `/waitlist` and the section anchor is `#waitlist`. Ask: "What exact link goes in the bio and on the end card?"
20. Target user statement. The repo has 20 made-up personas but no single sentence naming the target user. Ask: "Who is the one person the videos speak to (for example college students)?"
21. Sound. The only sound in the app is the 880 Hz start beep for hold to talk, 0.18 s (`app/src/voice/beep.wav`, copied to `sound/beep.wav`). There is no sound logo, buzz sound or music. Ask: "Is there a sound or music style for the videos?"

## Fonts

22. Nothing missing for licensing: Hanken Grotesk, Bricolage Grotesque and Rubik are all SIL OFL 1.1 and copied with their licenses in `fonts/`. Only the wordmark font decision (item 2) is open.
