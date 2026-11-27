# Screens index

Every product visual in this folder. "Matches the app today" was checked by looking at each capture against the current
build: the fresh captures are the current build itself.

## How the fresh captures were made

- Web render of the iPhone app (Expo web export of `app/`, served locally and driven with Playwright Chromium), not an iOS
  simulator. iOS system sheets, permission prompts, haptics, the Dynamic Island and the home indicator are not shown.
- Viewport 430 x 932 CSS px at device scale 3, which gives 1290 x 2796 px: the App Store 6.7 inch iPhone size. Real
  device pixels, no upscaling. Light and dark mode are separate captures (`prefers-color-scheme`).
- The web export was built on 2026-11-27 at 15:16 ET from the UI15 worktree at commit 49da703 on the local branch
  `app/ui15` (3 commits after this branch's base 59872f8; those commits change copy and add Mark done / Delete on a
  task sheet). So the screens show the newest app, slightly ahead of the code on this branch.
- Clock fixed at Wed Nov 25 2026, 10:41 AM ET (9:31 AM for `01-now-class`), time zone America/New_York.
- Demo data is made up: the onboarding name field shows "Maya" (the seeded profile name is never drawn on the main
  screens; checked by reading the page text), courses "STATS 240-02 LEC (12345)" and "HONORS 101H-04 SEM (54321)", tasks Case
  memo, Walk, Emails, Reading response, Stats set 6, Gym, Call mom. The band is the demo band (Pacey-1A2B, 84 percent).
- The web build runs with mock integrations, so Connections, What I know and the setup card show made-up connected
  sources (Google Calendar, Canvas, WHOOP) and Connect buttons for Outlook, Todoist, Notion and others. A store build
  shows a provider that is not on its allowlist as "Coming soon" (`app/src/integrations/config.ts:76`). Do not use
  `18-connections` in ads without checking with Nick.
- Recordings: frame by frame at 30 fps with the page clock stepped 33.3 ms per frame, each frame a 1290 x 2796
  screenshot, encoded to H.264 MP4 (yuv420p, CRF 26, tune animation). This gives smooth, full resolution motion. Taps and scrolls are
  scripted, so there is no finger or cursor on screen. No audio.

## Current captures (72 stills, 12 recordings)

| File | Screen | Mode | Pixels | Captured | Matches the app today |
| --- | --- | --- | --- | --- | --- |
| `light/tabs/01-now-class-light.png` | Now, during a class (countdown to the next block, morning card) | light | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `light/tabs/02-now-task-light.png` | Now, during a task (34 min left, Done, Move, Add 10 min, Focus) | light | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `light/tabs/03-day-light.png` | Day (Today): summary card, move suggestion, timeline top | light | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `light/tabs/04-day-bottom-light.png` | Day, scrolled: afternoon blocks, Fill the free time | light | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `light/tabs/05-week-light.png` | Week: Light week bar, day strip, today agenda | light | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `light/tabs/06-week-bottom-light.png` | Week, scrolled: To place (Call mom), due items | light | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `light/tabs/07-talk-light.png` | Talk, idle: All caught up, starters, Pip, Hold to talk | light | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `light/tabs/08-you-light.png` | You: Finish setup, connections, Pip name and color | light | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `light/tabs/09-you-bottom-light.png` | You, scrolled: buzz and look, theme, privacy and help | light | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `light/onboarding/ob-01-hello-light.png` | Onboarding 1 of 9: Hi, I’m your Pip, light or dark | light | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `light/onboarding/ob-02-name-light.png` | Onboarding 2: Your name (empty) | light | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `light/onboarding/ob-02b-name-filled-light.png` | Onboarding 2: Your name (filled, age box ticked) | light | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `light/onboarding/ob-03-pip-light.png` | Onboarding 3: Your Pip (name and six colors) | light | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `light/onboarding/ob-04-awake-light.png` | Onboarding 4: Awake hours | light | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `light/onboarding/ob-05-calendar-light.png` | Onboarding 5: Calendar | light | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `light/onboarding/ob-06-more-light.png` | Onboarding 6: Add more (Apple Health, Canvas) | light | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `light/onboarding/ob-07-buzz-light.png` | Onboarding 7: Notifications | light | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `light/onboarding/ob-08-band-light.png` | Onboarding 8: Your band | light | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `light/onboarding/ob-09-ai-light.png` | Onboarding 9: AI help (privacy) | light | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `light/onboarding/ob-10-after-light.png` | First Now after onboarding: Nothing planned yet | light | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `light/sheets/11-privacy-light.png` | Privacy and AI sheet | light | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `light/sheets/12-whatiknow-light.png` | What I know sheet | light | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `light/sheets/13-account-light.png` | Account sheet | light | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `light/sheets/14-help-light.png` | Help sheet | light | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `light/sheets/15-notifications-light.png` | Notifications settings sheet | light | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `light/sheets/16-band-light.png` | Band sheet (demo band, 84 percent) | light | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `light/sheets/17-feedback-light.png` | Send feedback sheet | light | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `light/sheets/18-connections-light.png` | Connections screen (web shows extra mock rows; see note) | light | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `light/sheets/19-why-light.png` | Why this task sheet (Canvas task) | light | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `light/sheets/20-place-light.png` | Place a task sheet (Call mom: Yes / Another / Later) | light | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `light/sheets/21-late-light.png` | Replan: Talk after "I’m running 20 minutes late" (Approve / Change) | light | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `light/sheets/24-buzz-light.png` | Buzz reminders screen | light | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `light/sheets/25-add-light.png` | Add a task sheet (New task) | light | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `light/sheets/26-move-light.png` | Move a task sheet (Later today / Tomorrow / Pick a time) | light | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `light/sheets/27-pipname-light.png` | Pip’s name sheet (from You) | light | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `light/sheets/28-color-light.png` | Pip color sheet (from You) | light | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `dark/tabs/01-now-class-dark.png` | Now, during a class (countdown to the next block, morning card) | dark | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `dark/tabs/02-now-task-dark.png` | Now, during a task (34 min left, Done, Move, Add 10 min, Focus) | dark | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `dark/tabs/03-day-dark.png` | Day (Today): summary card, move suggestion, timeline top | dark | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `dark/tabs/04-day-bottom-dark.png` | Day, scrolled: afternoon blocks, Fill the free time | dark | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `dark/tabs/05-week-dark.png` | Week: Light week bar, day strip, today agenda | dark | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `dark/tabs/06-week-bottom-dark.png` | Week, scrolled: To place (Call mom), due items | dark | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `dark/tabs/07-talk-dark.png` | Talk, idle: All caught up, starters, Pip, Hold to talk | dark | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `dark/tabs/08-you-dark.png` | You: Finish setup, connections, Pip name and color | dark | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `dark/tabs/09-you-bottom-dark.png` | You, scrolled: buzz and look, theme, privacy and help | dark | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `dark/onboarding/ob-01-hello-dark.png` | Onboarding 1 of 9: Hi, I’m your Pip, light or dark | dark | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `dark/onboarding/ob-02-name-dark.png` | Onboarding 2: Your name (empty) | dark | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `dark/onboarding/ob-02b-name-filled-dark.png` | Onboarding 2: Your name (filled, age box ticked) | dark | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `dark/onboarding/ob-03-pip-dark.png` | Onboarding 3: Your Pip (name and six colors) | dark | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `dark/onboarding/ob-04-awake-dark.png` | Onboarding 4: Awake hours | dark | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `dark/onboarding/ob-05-calendar-dark.png` | Onboarding 5: Calendar | dark | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `dark/onboarding/ob-06-more-dark.png` | Onboarding 6: Add more (Apple Health, Canvas) | dark | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `dark/onboarding/ob-07-buzz-dark.png` | Onboarding 7: Notifications | dark | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `dark/onboarding/ob-08-band-dark.png` | Onboarding 8: Your band | dark | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `dark/onboarding/ob-09-ai-dark.png` | Onboarding 9: AI help (privacy) | dark | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `dark/onboarding/ob-10-after-dark.png` | First Now after onboarding: Nothing planned yet | dark | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `dark/sheets/11-privacy-dark.png` | Privacy and AI sheet | dark | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `dark/sheets/12-whatiknow-dark.png` | What I know sheet | dark | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `dark/sheets/13-account-dark.png` | Account sheet | dark | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `dark/sheets/14-help-dark.png` | Help sheet | dark | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `dark/sheets/15-notifications-dark.png` | Notifications settings sheet | dark | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `dark/sheets/16-band-dark.png` | Band sheet (demo band, 84 percent) | dark | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `dark/sheets/17-feedback-dark.png` | Send feedback sheet | dark | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `dark/sheets/18-connections-dark.png` | Connections screen (web shows extra mock rows; see note) | dark | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `dark/sheets/19-why-dark.png` | Why this task sheet (Canvas task) | dark | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `dark/sheets/20-place-dark.png` | Place a task sheet (Call mom: Yes / Another / Later) | dark | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `dark/sheets/21-late-dark.png` | Replan: Talk after "I’m running 20 minutes late" (Approve / Change) | dark | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `dark/sheets/24-buzz-dark.png` | Buzz reminders screen | dark | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `dark/sheets/25-add-dark.png` | Add a task sheet (New task) | dark | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `dark/sheets/26-move-dark.png` | Move a task sheet (Later today / Tomorrow / Pick a time) | dark | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `dark/sheets/27-pipname-dark.png` | Pip’s name sheet (from You) | dark | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |
| `dark/sheets/28-color-dark.png` | Pip color sheet (from You) | dark | 1290 x 2796 | 2026-11-27 (new in this branch) | Yes |

### Recordings

| File | What happens | Mode | Video | Captured | Matches the app today |
| --- | --- | --- | --- | --- | --- |
| `recordings/01-day-open-dark-1290x2796.mp4` | Now, tap Day, scroll the timeline down and back | dark | 1290 x 2796, 12.4 s, 30 fps | 2026-11-27 (new in this branch) | Yes |
| `recordings/01-day-open-light-1290x2796.mp4` | Now, tap Day, scroll the timeline down and back | light | 1290 x 2796, 12.4 s, 30 fps | 2026-11-27 (new in this branch) | Yes |
| `recordings/02-replan-running-late-dark-1290x2796.mp4` | Talk: type "I’m running 20 minutes late", the new plan appears, Approve, the Day shows the moved blocks | dark | 1290 x 2796, 11.4 s, 30 fps | 2026-11-27 (new in this branch) | Yes |
| `recordings/02-replan-running-late-light-1290x2796.mp4` | Talk: type "I’m running 20 minutes late", the new plan appears, Approve, the Day shows the moved blocks | light | 1290 x 2796, 11.4 s, 30 fps | 2026-11-27 (new in this branch) | Yes |
| `recordings/03-day-move-suggestion-dark-1290x2796.mp4` | Day: tap Move on the energy suggestion, the block moves, scroll | dark | 1290 x 2796, 9.5 s, 30 fps | 2026-11-27 (new in this branch) | Yes |
| `recordings/03-day-move-suggestion-light-1290x2796.mp4` | Day: tap Move on the energy suggestion, the block moves, scroll | light | 1290 x 2796, 9.5 s, 30 fps | 2026-11-27 (new in this branch) | Yes |
| `recordings/04-talk-hold-mic-dark-1290x2796.mp4` | Talk: press and hold, I’m listening with sound rings, let go | dark | 1290 x 2796, 10.2 s, 30 fps | 2026-11-27 (new in this branch) | Yes |
| `recordings/04-talk-hold-mic-light-1290x2796.mp4` | Talk: press and hold, I’m listening with sound rings, let go | light | 1290 x 2796, 10.2 s, 30 fps | 2026-11-27 (new in this branch) | Yes |
| `recordings/05-week-view-dark-1290x2796.mp4` | Now, tap Week, tap Thursday then Wednesday, scroll to To place | dark | 1290 x 2796, 11.5 s, 30 fps | 2026-11-27 (new in this branch) | Yes |
| `recordings/05-week-view-light-1290x2796.mp4` | Now, tap Week, tap Thursday then Wednesday, scroll to To place | light | 1290 x 2796, 11.5 s, 30 fps | 2026-11-27 (new in this branch) | Yes |
| `recordings/06-week-place-task-dark-1290x2796.mp4` | Week: Place Call mom, the place sheet shows the slot, Yes, the Day shows the new block | dark | 1290 x 2796, 15.4 s, 30 fps | 2026-11-27 (new in this branch) | Yes |
| `recordings/06-week-place-task-light-1290x2796.mp4` | Week: Place Call mom, the place sheet shows the slot, Yes, the Day shows the new block | light | 1290 x 2796, 15.4 s, 30 fps | 2026-11-27 (new in this branch) | Yes |

## Outdated (copied into `_old/`, not moved: the originals stay where they are)

The originals in `design/` and `marketing/` were not changed (this branch only adds files). Everything below shows the
old UI and must not be used as the current product.

| File | What it is | Pixels | Git date (source) | Status |
| --- | --- | --- | --- | --- |
| `_old/appstore-2026-11-18/1-now-light.png` | App Store frames 1320 x 2868 (Now, Day, Place, Week, Band, Privacy, Outbox), old navy-face UI and old store layout | 1320 x 2868 | 2026-11-18T12:39:49-05:00 (`design/appstore/*.png`) | OUTDATED |
| `_old/appstore-2026-11-18/2-day-light.png` | App Store frames 1320 x 2868 (Now, Day, Place, Week, Band, Privacy, Outbox), old navy-face UI and old store layout | 1320 x 2868 | 2026-11-18T12:39:49-05:00 (`design/appstore/*.png`) | OUTDATED |
| `_old/appstore-2026-11-18/3-place-light.png` | App Store frames 1320 x 2868 (Now, Day, Place, Week, Band, Privacy, Outbox), old navy-face UI and old store layout | 1320 x 2868 | 2026-11-18T12:39:49-05:00 (`design/appstore/*.png`) | OUTDATED |
| `_old/appstore-2026-11-18/4-week-light.png` | App Store frames 1320 x 2868 (Now, Day, Place, Week, Band, Privacy, Outbox), old navy-face UI and old store layout | 1320 x 2868 | 2026-11-18T12:39:49-05:00 (`design/appstore/*.png`) | OUTDATED |
| `_old/appstore-2026-11-18/5-band-light.png` | App Store frames 1320 x 2868 (Now, Day, Place, Week, Band, Privacy, Outbox), old navy-face UI and old store layout | 1320 x 2868 | 2026-11-18T12:39:49-05:00 (`design/appstore/*.png`) | OUTDATED |
| `_old/appstore-2026-11-18/6-privacy-light.png` | App Store frames 1320 x 2868 (Now, Day, Place, Week, Band, Privacy, Outbox), old navy-face UI and old store layout | 1320 x 2868 | 2026-11-18T12:39:49-05:00 (`design/appstore/*.png`) | OUTDATED |
| `_old/appstore-2026-11-18/7-outbox-light.png` | App Store frames 1320 x 2868 (Now, Day, Place, Week, Band, Privacy, Outbox), old navy-face UI and old store layout | 1320 x 2868 | 2026-11-18T12:39:49-05:00 (`design/appstore/*.png`) | OUTDATED |
| `_old/store-final-v3-2026-11-18/contact-sheet.png` | The six App Store frames in the listing (Energy, Together, Why, Talk, Approve, You), old navy-face UI | 3132 x 1115 | 2026-11-18T12:39:49-05:00 (`design/store/final-v3/contact-sheet.png`) | OUTDATED |
| `_old/social-2026-11-18/contact-sheets.png` | Instagram 4:5 and TikTok 9:16 frames, old navy-face UI | 2586 x 1128 | 2026-11-18T12:39:49-05:00 (`design/social/contact-sheets.png`) | OUTDATED |
| `_old/qa-app-360-2026-11-18/agents-draft-dark.png` | QA captures 360 x 740 of the rc9 UI (navy face, old tab bar) | 360 x 740 | 2026-11-18T12:39:49-05:00 (`design/qa/app-360/*.png`) | OUTDATED |
| `_old/qa-app-360-2026-11-18/agents-draft-light.png` | QA captures 360 x 740 of the rc9 UI (navy face, old tab bar) | 360 x 740 | 2026-11-18T12:39:49-05:00 (`design/qa/app-360/*.png`) | OUTDATED |
| `_old/qa-app-360-2026-11-18/band-dark.png` | QA captures 360 x 740 of the rc9 UI (navy face, old tab bar) | 360 x 740 | 2026-11-18T12:39:49-05:00 (`design/qa/app-360/*.png`) | OUTDATED |
| `_old/qa-app-360-2026-11-18/band-light.png` | QA captures 360 x 740 of the rc9 UI (navy face, old tab bar) | 360 x 740 | 2026-11-18T12:39:49-05:00 (`design/qa/app-360/*.png`) | OUTDATED |
| `_old/qa-app-360-2026-11-18/day-dark.png` | QA captures 360 x 740 of the rc9 UI (navy face, old tab bar) | 360 x 740 | 2026-11-18T12:39:49-05:00 (`design/qa/app-360/*.png`) | OUTDATED |
| `_old/qa-app-360-2026-11-18/day-light.png` | QA captures 360 x 740 of the rc9 UI (navy face, old tab bar) | 360 x 740 | 2026-11-18T12:39:49-05:00 (`design/qa/app-360/*.png`) | OUTDATED |
| `_old/qa-app-360-2026-11-18/moment-listen-dark.png` | QA captures 360 x 740 of the rc9 UI (navy face, old tab bar) | 360 x 740 | 2026-11-18T12:39:49-05:00 (`design/qa/app-360/*.png`) | OUTDATED |
| `_old/qa-app-360-2026-11-18/moment-listen-light.png` | QA captures 360 x 740 of the rc9 UI (navy face, old tab bar) | 360 x 740 | 2026-11-18T12:39:49-05:00 (`design/qa/app-360/*.png`) | OUTDATED |
| `_old/qa-app-360-2026-11-18/moment-replan-dark.png` | QA captures 360 x 740 of the rc9 UI (navy face, old tab bar) | 360 x 740 | 2026-11-18T12:39:49-05:00 (`design/qa/app-360/*.png`) | OUTDATED |
| `_old/qa-app-360-2026-11-18/moment-replan-light.png` | QA captures 360 x 740 of the rc9 UI (navy face, old tab bar) | 360 x 740 | 2026-11-18T12:39:49-05:00 (`design/qa/app-360/*.png`) | OUTDATED |
| `_old/qa-app-360-2026-11-18/move-dark.png` | QA captures 360 x 740 of the rc9 UI (navy face, old tab bar) | 360 x 740 | 2026-11-18T12:39:49-05:00 (`design/qa/app-360/*.png`) | OUTDATED |
| `_old/qa-app-360-2026-11-18/move-light.png` | QA captures 360 x 740 of the rc9 UI (navy face, old tab bar) | 360 x 740 | 2026-11-18T12:39:49-05:00 (`design/qa/app-360/*.png`) | OUTDATED |
| `_old/qa-app-360-2026-11-18/now-dark.png` | QA captures 360 x 740 of the rc9 UI (navy face, old tab bar) | 360 x 740 | 2026-11-18T12:39:49-05:00 (`design/qa/app-360/*.png`) | OUTDATED |
| `_old/qa-app-360-2026-11-18/now-light.png` | QA captures 360 x 740 of the rc9 UI (navy face, old tab bar) | 360 x 740 | 2026-11-18T12:39:49-05:00 (`design/qa/app-360/*.png`) | OUTDATED |
| `_old/qa-app-360-2026-11-18/onboarding-dark.png` | QA captures 360 x 740 of the rc9 UI (navy face, old tab bar) | 360 x 740 | 2026-11-18T12:39:49-05:00 (`design/qa/app-360/*.png`) | OUTDATED |
| `_old/qa-app-360-2026-11-18/onboarding-light.png` | QA captures 360 x 740 of the rc9 UI (navy face, old tab bar) | 360 x 740 | 2026-11-18T12:39:49-05:00 (`design/qa/app-360/*.png`) | OUTDATED |
| `_old/qa-app-360-2026-11-18/privacy-dark.png` | QA captures 360 x 740 of the rc9 UI (navy face, old tab bar) | 360 x 740 | 2026-11-18T12:39:49-05:00 (`design/qa/app-360/*.png`) | OUTDATED |
| `_old/qa-app-360-2026-11-18/privacy-light.png` | QA captures 360 x 740 of the rc9 UI (navy face, old tab bar) | 360 x 740 | 2026-11-18T12:39:49-05:00 (`design/qa/app-360/*.png`) | OUTDATED |
| `_old/qa-app-360-2026-11-18/talk-dark.png` | QA captures 360 x 740 of the rc9 UI (navy face, old tab bar) | 360 x 740 | 2026-11-18T12:39:49-05:00 (`design/qa/app-360/*.png`) | OUTDATED |
| `_old/qa-app-360-2026-11-18/talk-light.png` | QA captures 360 x 740 of the rc9 UI (navy face, old tab bar) | 360 x 740 | 2026-11-18T12:39:49-05:00 (`design/qa/app-360/*.png`) | OUTDATED |
| `_old/qa-app-360-2026-11-18/week-dark.png` | QA captures 360 x 740 of the rc9 UI (navy face, old tab bar) | 360 x 740 | 2026-11-18T12:39:49-05:00 (`design/qa/app-360/*.png`) | OUTDATED |
| `_old/qa-app-360-2026-11-18/week-light.png` | QA captures 360 x 740 of the rc9 UI (navy face, old tab bar) | 360 x 740 | 2026-11-18T12:39:49-05:00 (`design/qa/app-360/*.png`) | OUTDATED |
| `_old/qa-app-360-2026-11-18/you-dark.png` | QA captures 360 x 740 of the rc9 UI (navy face, old tab bar) | 360 x 740 | 2026-11-18T12:39:49-05:00 (`design/qa/app-360/*.png`) | OUTDATED |
| `_old/qa-app-360-2026-11-18/you-light.png` | QA captures 360 x 740 of the rc9 UI (navy face, old tab bar) | 360 x 740 | 2026-11-18T12:39:49-05:00 (`design/qa/app-360/*.png`) | OUTDATED |
| `_old/marketing-ui15-final-2026-11-26/01-now-class-dark.png` | Earlier UI15 round (393 x 852); pixel diff shows changes on every screen except Talk against the fresh capture | 393 x 852 | n/a (`marketing/ui15/final-*/*.png`) | OUTDATED |
| `_old/marketing-ui15-final-2026-11-26/01-now-class-light.png` | Earlier UI15 round (393 x 852); pixel diff shows changes on every screen except Talk against the fresh capture | 393 x 852 | n/a (`marketing/ui15/final-*/*.png`) | OUTDATED |
| `_old/marketing-ui15-final-2026-11-26/02-now-task-dark.png` | Earlier UI15 round (393 x 852); pixel diff shows changes on every screen except Talk against the fresh capture | 393 x 852 | n/a (`marketing/ui15/final-*/*.png`) | OUTDATED |
| `_old/marketing-ui15-final-2026-11-26/02-now-task-light.png` | Earlier UI15 round (393 x 852); pixel diff shows changes on every screen except Talk against the fresh capture | 393 x 852 | n/a (`marketing/ui15/final-*/*.png`) | OUTDATED |
| `_old/marketing-ui15-final-2026-11-26/03-day-dark.png` | Earlier UI15 round (393 x 852); pixel diff shows changes on every screen except Talk against the fresh capture | 393 x 852 | n/a (`marketing/ui15/final-*/*.png`) | OUTDATED |
| `_old/marketing-ui15-final-2026-11-26/03-day-light.png` | Earlier UI15 round (393 x 852); pixel diff shows changes on every screen except Talk against the fresh capture | 393 x 852 | n/a (`marketing/ui15/final-*/*.png`) | OUTDATED |
| `_old/marketing-ui15-final-2026-11-26/04-day-bottom-dark.png` | Earlier UI15 round (393 x 852); pixel diff shows changes on every screen except Talk against the fresh capture | 393 x 852 | n/a (`marketing/ui15/final-*/*.png`) | OUTDATED |
| `_old/marketing-ui15-final-2026-11-26/04-day-bottom-light.png` | Earlier UI15 round (393 x 852); pixel diff shows changes on every screen except Talk against the fresh capture | 393 x 852 | n/a (`marketing/ui15/final-*/*.png`) | OUTDATED |
| `_old/marketing-ui15-final-2026-11-26/05-week-dark.png` | Earlier UI15 round (393 x 852); pixel diff shows changes on every screen except Talk against the fresh capture | 393 x 852 | n/a (`marketing/ui15/final-*/*.png`) | OUTDATED |
| `_old/marketing-ui15-final-2026-11-26/05-week-light.png` | Earlier UI15 round (393 x 852); pixel diff shows changes on every screen except Talk against the fresh capture | 393 x 852 | n/a (`marketing/ui15/final-*/*.png`) | OUTDATED |
| `_old/marketing-ui15-final-2026-11-26/06-week-bottom-dark.png` | Earlier UI15 round (393 x 852); pixel diff shows changes on every screen except Talk against the fresh capture | 393 x 852 | n/a (`marketing/ui15/final-*/*.png`) | OUTDATED |
| `_old/marketing-ui15-final-2026-11-26/06-week-bottom-light.png` | Earlier UI15 round (393 x 852); pixel diff shows changes on every screen except Talk against the fresh capture | 393 x 852 | n/a (`marketing/ui15/final-*/*.png`) | OUTDATED |
| `_old/marketing-ui15-final-2026-11-26/07-talk-dark.png` | Earlier UI15 round (393 x 852); pixel diff shows changes on every screen except Talk against the fresh capture | 393 x 852 | n/a (`marketing/ui15/final-*/*.png`) | OUTDATED |
| `_old/marketing-ui15-final-2026-11-26/07-talk-light.png` | Earlier UI15 round (393 x 852); pixel diff shows changes on every screen except Talk against the fresh capture | 393 x 852 | n/a (`marketing/ui15/final-*/*.png`) | OUTDATED |
| `_old/marketing-ui15-final-2026-11-26/08-you-dark.png` | Earlier UI15 round (393 x 852); pixel diff shows changes on every screen except Talk against the fresh capture | 393 x 852 | n/a (`marketing/ui15/final-*/*.png`) | OUTDATED |
| `_old/marketing-ui15-final-2026-11-26/08-you-light.png` | Earlier UI15 round (393 x 852); pixel diff shows changes on every screen except Talk against the fresh capture | 393 x 852 | n/a (`marketing/ui15/final-*/*.png`) | OUTDATED |
| `_old/marketing-ui15-final-2026-11-26/09-you-bottom-dark.png` | Earlier UI15 round (393 x 852); pixel diff shows changes on every screen except Talk against the fresh capture | 393 x 852 | n/a (`marketing/ui15/final-*/*.png`) | OUTDATED |
| `_old/marketing-ui15-final-2026-11-26/09-you-bottom-light.png` | Earlier UI15 round (393 x 852); pixel diff shows changes on every screen except Talk against the fresh capture | 393 x 852 | n/a (`marketing/ui15/final-*/*.png`) | OUTDATED |

Also outdated and not copied (same old UI, too large to duplicate): `design/qa/app/` and the rest of `design/qa/app-360/`
(119 files each), `design/qa/onboarding-v7/` (35), `design/qa/*.png` (rc9 sheets and moments), `design/store/final/`,
`final-v2/`, `raw*/`, `upload*/` (old store frames in five sizes), `design/social/carousel-4x5/` and `tiktok-9x16/`
(8 frames each), `design/onboarding/flow-v7.png`, `marketing/ui15/r10/` (an earlier UI15 round) and
`marketing/ui15/pacey-ui15-before-after.jpg`. All are dated 2026-11-18, except `marketing/ui15/` (2026-11-26).
