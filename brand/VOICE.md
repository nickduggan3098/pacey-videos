# Pacey and Pip: voice, personality, messaging

Everything here is quoted from files in this repo or in the `nickduggan3098/pacey-web` repo (cloned read-only on 2026-11-27, last commit 2026-11-17). Nothing is invented. Quotes keep the source spelling, including curly apostrophes. Paths are relative to the repo root unless they start with `pacey-web/`.

## Status and call to action

- The app is not live yet. The App Store listing text in `docs/app-store/listing.md` is marked "the text for the next version and are NOT live yet".
- The website says: "Almost ready for the App Store. Join the list and we email you the day it is live." (`pacey-web/components/Home.tsx`)
- Call to action for every video: the waitlist at getpacey.com. The site's button text is "Join the waitlist" (`pacey-web/components/Home.tsx`); its fallback URL is `https://www.getpacey.com` and the handle is `@wearpacey` (`pacey-web/lib/site.ts`).
- Price line in the app today: "Free during launch." (`app/src/r14/launch.ts`). The store promotional text adds "Pro starts December 2." (`docs/app-store/listing.md`, Nick's Nov 22 decision). The in-app line on this branch names no date; check with Nick before saying anything about Pro.

## What Pacey does, in one sentence (as already written)

- "Pacey is an AI-native sidekick for your wearable." (`CLAUDE.md`)
- "One thing at a time. Pacey plans your day like a map and buzzes your band to move you task to task." (`app/app.json`, `description`)
- "Pacey is a free AI daily planner that plans your day around your energy, then moves you through it one task at a time." (`docs/app-store/listing.md`, description)
- App Store subtitle: "Moves you through your day" (`docs/app-store/listing.md`)
- Website headline: "Pacey plans your day around your energy." Subhead: "A free iPhone app that puts your classes, meetings and tasks on one map, with an assistant you can talk to." (`pacey-web/components/Home.tsx`)
- Pip's own line on the first screen: "Hi, I’m your Pip." / "I move you through your day." (`app/src/screens/onboarding/e/steps.tsx`)

Use "Pacey moves you through your day" or Pip's own line for a video. The band is a prototype and is not for sale: the store copy has "no band, no hardware, no price and no band code" (`docs/app-store/listing.md`). Do not show or claim the band in ads unless Nick says so.

## Who it is for (as written in the repo)

- The persona list (`docs/personas/personas.md`, all made up) segments: "OPT = productivity optimizer, ADHD = wants an ADHD-friendly structure, AI = AI power user, STU = student, SHIFT = irregular schedule, LOW = low-tech or older, PAR = parent or caregiver, SKEP = skeptic or gift buyer." 7 of the 20 personas carry the STU (student) tag.
- The demo data is a college student's day: lectures, a seminar, a case memo, a stats set, Canvas due dates (the seeded demo data in the `screens/` captures, all made up).
- Website: "Your classes, meetings and tasks sit on one map." (`pacey-web/components/Home.tsx`); waitlist share line: "Know someone whose day is a mess? Send them the link." (`pacey-web/components/WaitlistSection.tsx`)
- Careful: the copy pass rule is "no medical or ADHD claims" (`docs/app-build-log/R11-COPY.md`). ADHD is a persona segment, not something the product says it treats.

## The problems it solves (in the repo's words)

- Starting on time: "It helps you start on time without watching the clock." (`docs/app-store/listing.md`)
- Deciding what is next: "When a task ends, Pacey tells you the next one in a few words. No scrolling, no deciding." (`pacey-web/components/Home.tsx`)
- Energy: "puts hard work where your energy is highest and fits lighter tasks into the dips." (`docs/app-store/listing.md`); "Tell Pacey when you focus best and it places hard work there, with lighter tasks around it." (`pacey-web/components/Home.tsx`)
- Plans changing: "Running late or plans moved? Say it out loud. Pacey redraws your day and asks you to approve before anything changes." (`pacey-web/components/Home.tsx`)
- Everything in one place: "Your classes, meetings and tasks sit on one map." (`pacey-web/components/Home.tsx`)
- Trust: "Nothing sends without your yes" and "Pip only listens while you hold the button." (`docs/app-store/listing.md`, `app/src/screens/onboarding/e/steps.tsx`)

## How Pip talks

- First person, present tense, short. Pip says "I": "I read it. I never change it." "I plan only inside these hours." "I buzz you when a task starts."
- One idea per line, five words or fewer for the next task: "The next task is spoken in five words or fewer." (`docs/brand-draft.md`)
- Lead with the verb: "Send, not Would you like to send" (`docs/brand-draft.md`).
- Steady, never hyped: "No exclamation marks, and no praise for doing the obvious." Example: "Done, not Great job" (`docs/brand-draft.md`). The day-close copy says "Plain, sentence case, no em dashes, no exclamation marks." (`app/src/screens/dayclose/e/copy.ts`)
- Never shames: notifications use "few words, one real reason, a tiny ask, never shame" (`app/src/notify/templates.ts`). Morning copy: "Plain words, no em dashes, no guilt. Numbers over adjectives." (`app/src/morning/copy.ts`)
- Never sad: "Never sad: no drooping, no frown anywhere." (`app/src/ui/Pip.tsx`)
- Numbers are digits and times carry AM or PM: "3 tasks left, 4:30 PM" (`docs/brand-draft.md`).
- Talks like "a good colleague taps your shoulder: one thing at a time, in as few words as the sentence allows." (`docs/brand-draft.md`)
- Rename picks offered on You > Pip's name: "Pebble", "Scout", "Nova" (`app/src/r14/RenamePipSheet.tsx`); setup offers "Pip", "Juno", "Miso", "Otto" (`app/src/personalize/pip.ts`).
- Name: Pacey is the product, Pip is the character. "Pacey is not abbreviated and is not used as a verb in copy." (`docs/brand-draft.md`). The person can rename Pip; "the app name Pacey never changes" (`app/src/r14/pipCopy.ts`). Code comments call Pip "him" (`app/src/personalize/lessPip.ts`).

## Lines from the app, verbatim

Onboarding (`app/src/screens/onboarding/e/steps.tsx` unless noted)

| Screen | Line |
| --- | --- |
| Hello | "Hi, I’m your Pip." |
| Hello | "I move you through your day." |
| Hello | "Light or dark" |
| Hello button | "Get started" |
| Your name | "So I can say it right." |
| Your Pip | "Pick a name and a color." / button "Looks good" |
| Awake hours | "When does your day start and end?" / "I plan only inside these hours." |
| Calendar | "I read it. I never change it." |
| Add more | "Optional. Tap Continue to skip." / "Plans around your sleep." / "Paste your Canvas link." / "You can add these later in You." |
| Notifications | "I buzz you when it’s time for the next thing." / "You can say no on the next screen." |
| Your band | "Pair it now, or any time in You." / "No band? I buzz your phone instead." |
| AI help | "Nothing goes to AI before you tap Allow." / "Plans your day and drafts replies." / "What you say and your plan." / "Turned into text on your phone." / "I only listen while you hold the button." / "Nothing sends without your yes." / "Not now: no AI or voice. Change it in You." |
| AI help (account note) | "AI turns on once you sign in." (`AI_NEEDS_ACCOUNT`) |
| Last line | "Free during launch." (`app/src/r14/launch.ts`) |

Now, Day, Week, Talk

| Where | Line | Source |
| --- | --- | --- |
| Now, empty | "Nothing planned yet" / "Say what’s on today. I’ll plan it." / "Plan my day with Pip" / "Add a task myself" | `app/src/r14/NowParts.tsx` |
| Now, morning card | "Good morning" / "9 left, next 10:00" pattern `{n} left, next {time}` | `app/src/morning/copy.ts` |
| Now, done toast | "First one done" / "Halfway, {done} of {total}" / "Last one, {done} of {total}" | `app/src/screens/now/e/buildNowE.ts` |
| Now, buttons | "Done" / "Move" / "Add 10 min" / "Focus" / chip "Needs focus" | `app/src/screens/now/e/NowE.tsx`, `app/src/screens/now/cards/buildNowCards.ts` |
| Setup card | "Set up your day" / "Connect your calendar" / "Tell Pip about your week" / "Pair your band" | `app/src/r14/SetupCard.tsx`, `app/src/setup/progress.ts` |
| Day | "Fill the free time" / "Plan the rest." / "Ask Pip" / "Free rest of today" | `app/src/r14/DayParts.tsx`, `app/src/r14/freeTime.ts` |
| Talk, idle | "All caught up" / "Hold to talk, or tap one to try." | `app/src/screens/talk/e/TalkE.tsx` |
| Talk, holding | "I’m listening" / "Talk now. Let go to send." / button "Let go to send" | `app/src/screens/talk/e/TalkE.tsx` |
| Talk, starters | "Plan my morning" / "Plan my afternoon" / "Plan my evening" / "What’s next?" / "Move {task} to tomorrow" | `app/src/r14/talkStarters.ts` |
| Week | "Light week" / "To place" | `app/src/screens/week/e/buildWeekE.ts`, `app/src/r14/NowParts.tsx` |
| Add sheet | "I pick the time" / "Hard work, so I look for high energy." | `app/src/screens/sheets/AddSheet.tsx`, `app/src/schedule/energy.ts` |
| Notifications prompt | "I buzz you when a task starts." | `app/src/notify/prime.ts` |
| Tonight | "Move it to tomorrow, or save it on the Later list." / "Nothing left to sort." / "Looks good" | `app/src/screens/dayclose/e/copy.ts` |
| Privacy and AI | "Uses Anthropic’s Claude" | `app/src/screens/settings/content.ts` |
| Help | "Pacey plans your day. It isn’t medical advice." / "Call or text 988, any time" | `app/src/screens/settings/content.ts` |
| Help | "The one task that matters most today." / "A roll of the bead. A silent fidget." | `app/src/screens/settings/content.ts` |
| Buzz | "Three buzzes, easy to tell apart." / "No band paired. Previews play on this phone." | `app/src/buzz/BuzzSettingsScreen.tsx` |
| What I know | "Stays here unless noted." | `app/src/whatiknow/build.ts` |

Notifications (`app/src/notify/templates.ts`, a few of the rotating variants)

- Day start: "Morning, {name}" / "{task} at {time} first. Easy start." ; "Your day is set" / "First up: {task} at {time}." ; "Day is mapped" / "{n} tasks, first at {time}."
- Task start: "Now: {task}" / "{why}. {dur} min." ; "Time for {task}" / "{dur} min. Just begin." ; "Ready when you are" / "{task} now. First step only." ; "Go time" / "{task}. 5 min counts."
- Energy: "Peak focus opens" / "Good time for {task}." ; "Sharp window" / "Until {until}. Try {task}."
- Skipped task, never blaming: "No pressure" / "{task}: 5 min now, or later today." ; "Plans shift" / "{task} can move. Pick later, or begin for 5."

Store and website (for captions)

- "Pacey moves you through your day task by task. Pip only listens while you hold the button. Nothing sends without your yes." (`docs/app-store/listing.md`, promotional text)
- "When it is time for the next task, your phone buzzes and Pip, the small guide in the app, shows you what is next." (`docs/app-store/listing.md`)
- "Now: One task at a time, with a countdown and the reason it is happening now." / "Day: A timeline from morning to night. Drag blocks to move them. Classes stay locked." / "Talk: Type, or hold the button and speak." / "Week: See the week at a glance and give loose to-dos a time." (`docs/app-store/listing.md`)
- "Setup takes about two minutes, and you can skip any step." (`docs/app-store/listing.md`)
- "A map of your day" / "A nudge when it is time to move on" / "Say what changed" (`pacey-web/components/Home.tsx`, section heads)
- "Pacey is a free iPhone app and it is almost ready. Join the list and we email you the day it is on the App Store. iPhone only for now." (`pacey-web/components/WaitlistSection.tsx`)
- Earlier social frames, now outdated visually but the lines were approved for social: "Plan less. Live more.", "Your day, planned for you.", "Calendar and tasks, together.", "Next up, in a few words.", "Say it. Pacey drafts it.", "You approve every send.", "You choose what AI sees.", "Early access. Link in bio.", "Free on iPhone, coming soon", "@getpacey" (`design/social/compose-social.mjs`, 2026-11-18). Note the social handle there is @getpacey while the website constant is @wearpacey.

## Words and habits Pacey never uses

- Em dashes, italics, gradients on text, dot separators (`CLAUDE.md`, `docs/brand-draft.md`).
- Exclamation marks and praise for the obvious: "Great job" (`docs/brand-draft.md`).
- Guilt words: "again", "still haven't", "you missed", "falling behind", "last chance" (unless it is a real deadline) (`docs/research/NOTIFICATIONS.md`). The template header also bans "still", "again", "missed", "behind" and "streak talk" (`app/src/notify/templates.ts`).
- Streak loss threats or loss framing (`docs/research/NOTIFICATIONS.md`).
- Medical or ADHD claims; Pacey "is not medical advice and does not diagnose or treat anything" (`docs/app-store/listing.md`, `docs/app-build-log/R11-COPY.md`).
- Claims about features that are not in the build: no band for sale, email drafts saved to the inbox are "coming soon" (`docs/app-store/listing.md`).
- "Pacey" as a verb or abbreviated (`docs/brand-draft.md`).
- Groups of three for rhythm and punchy kickers (`docs/app-build-log/R11-COPY.md`: "no groups of three for rhythm, no kickers").
- Real people, real courses or real companies in demo data (`CLAUDE.md`: "Demo and seed data use made-up people, made-up courses and made-up companies only").
- Sending anything for the user: "Never send an email, message, calendar invite or post on the user's behalf without an in-app confirm step showing the exact text and recipient." (`CLAUDE.md`)

## Values in one line

"Values: focus, simplicity, as few words as possible, icons over text, Apple-native feel." (`CLAUDE.md`)
