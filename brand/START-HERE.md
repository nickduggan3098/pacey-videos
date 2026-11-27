# Pacey content engine: start here

Made Nov 27, 2026 by the Pacey app chat for the content chat. Read this file first, then DECISIONS.md, then the project docs. This file and DECISIONS.md replace any older brand notes (navy face, Rubik everywhere, "plans your day around your energy", Gmail approval, "Pro starts December 2").

## 1. What is in this zip

| Path | What it is |
|---|---|
| START-HERE.md | This file: the job, the rules, the daily loop |
| DECISIONS.md | Nick's brand decisions from Nov 27. Wins over every other file |
| brand-kit/README.md | Full manifest of every asset (path, size, date, current or outdated) |
| brand-kit/pip/ | The current orange Pip: logo (face, badge), every pose and state as SVG and 1024 PNG, contact sheets, animations (MP4), PIP-RULES.md (geometry, colors, blink and motion timings) |
| brand-kit/logos/ | Wordmark and Pip lockups, light and dark, app icon. Files starting OUTDATED and the _old folder are not to be used |
| brand-kit/colors.json | Every color, light and dark, with hex and where it is used |
| brand-kit/TYPE.md, fonts/ | Fonts with their OFL licenses (free to use in videos) |
| brand-kit/screens/ | 72 current app screens at 1290x2796, light and dark, plus INDEX.md. screens/_old is outdated |
| brand-kit/screens/recordings/ | 12 screen recordings (MP4, 1290x2796) of real app flows |
| brand-kit/VOICE.md | How Pip talks, real lines from the app with file paths, words never used |
| brand-kit/sound/ | The app's only sound (hold to talk beep) |
| brand-kit/MISSING.md | What the kit could not supply. Items 1 to 5, 16 to 20 are answered in DECISIONS.md |

Note: every screen and recording is a web render of the iPhone app (no iOS status bar or system sheets). That is fine for videos; do not claim it is a phone recording.

## 2. Who we talk to and what we say

- Audience: students only. Students who already live in Canvas and their calendars, have a system, and still get lost in their day.
- The real problem to name in hooks: the gap between the plan and doing it. They are already organized; they lose the thread.
- Brand line (end card, bio, captions): "Technology that's on your side."
- What the app does, in one line: Pacey moves you through your day, one task at a time.
- Call to action: "Join the waitlist" at getpacey.com/waitlist. Handle: @getpacey.
- Mascot: Pip (orange). Pip says "I". The app is Pacey.

## 3. Claims: allowed and not allowed

Allowed (all are in the 1.0.1 build): plans your day around your classes and calendar; Apple Calendar and Apple Reminders; Canvas due dates through a pasted calendar link; Apple Health for sleep; a countdown for the current task; hold to talk to plan out loud; drafts a text that you approve, then it opens in Messages; nothing sends without your yes; AI only after you tap Allow; free during launch.

Not allowed: app blocking or Screen Time (Focus only keeps Pacey quiet); email or calendar invites (not in this version); Google Calendar, Gmail, Outlook, Notion, Todoist, WHOOP, Oura or Fitbit as working features; the band as something you can buy (it is a prototype); any price, Pro plan or "Pro starts" date; any medical, ADHD treatment or productivity result claim ("double your grades"); fake reviews or real students' names. Demo names in videos are made up.

## 4. Look and sound

- Wordmark: lowercase "pacey" in Rubik 700. Lockup: full Pip (with arms) left of the wordmark, tight gap. On dark backgrounds use a soft glow around Pip, not a shadow. The badge lockup and the navy face are not used.
- Clear space: half of Pip's height on every side. Pip never smaller than 24 px.
- Colors from colors.json only. Orange is the accent, not a background for long text. On light backgrounds, orange text uses the darker orange ink (#B45309 or #A84D08) for contrast.
- No gradients on text, no italics, no em dashes in on-screen text or captions. Few words. One line per caption card where possible.
- Voice: AI voice. Before the first build, research which AI voices perform best on short-form video (free options first, cost under $5 a month total), pick one, and keep it for every video.
- Sound: use what is trending in the reference videos, picked from Instagram's commercial sound library only (business accounts cannot use other music). Duck music under the voice.

## 5. Reference videos (the bar)

- Scrape public posts of the closest competitors with a no-login Apify actor (no cookies, no account at risk). Cap: 40 videos a day, about $3 a month. Stop and tell Nick if a run would cost more than $5 in a month.
- Categories: focus devices, personal assistants, wearables (keep the competitor-watchlist doc as the account list).
- Judge each format against its own kind: animation videos against animation, app demo videos against app demos.
- Run a test scrape first and report what it cost and what it found before turning it on daily.

## 6. Formats and account

- One account, @getpacey. Two formats: app demos (real screens and recordings, showing a feature in use) and animations (Pip in motion explaining a problem and the fix).
- Post 1 to 3 a day. Track which format wins. A second account comes later only if one format proves itself and Nick agrees.

## 7. The daily loop

Use the project doc daily-run-spec.md for the step by step, with these changes:
1. Approval is in chat, not Gmail. When the 3 videos are ready, send Nick a phone notification ("3 videos ready to review") and wait for his reply in chat. One yes covers one video. Nothing posts without it.
2. Voice is the researched AI voice (section 4).
3. Apify: daily scan up to 40 videos (section 5), not only Mondays.
4. Every claim is checked against section 3 before rendering.
5. Use the screens and recordings in this kit; never draw a fake app screen.

## 8. Before anything is scheduled

Dry run, in this order:
1. References first. Find two sets and save them to competitor-watchlist with handle, why it fits, and 3 example post URLs each: (a) 5 to 8 accounts whose animation style fits Pacey (a mascot or character explaining an everyday problem in short animated videos, calm and friendly, not loud), and (b) 5 to 8 direct competitors across focus devices, personal assistants and wearables. Use one test scrape (no-login Apify actor, under 40 videos) and report what it cost.
2. Make ONE video from those references: pick the format that the references show working best, write the script, render the MP4, run the frame check, write the caption.
3. Show Nick the video, the references it copied from and why, and a short report (what you made, what it cost, what you would change). Wait for his notes.
4. After his notes, make 3 videos, then one test post end to end. Only after Nick says go, schedule the build, post and learn runs.

## 9. Ask Nick only for

Approvals of videos, anything that costs money, posting rules, and any claim not covered in section 3. Decide everything else yourself and report it.
