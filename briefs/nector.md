# Mission: test Nector like the owner does before a release

Nector is a global networking app. People make a profile around their skills, what they are
building and who they are looking for. In **Discover** you see one member at a time as
tap-through pages (Identity → Building → Looking for → Essentials) and choose **Connect** or
**Pass** (button or swipe; Undo exists). When both people Connect it becomes a **Nection**,
and only Nections can chat. New members wait on a **waitlist** until the team releases them.

This build is a **QA build on Nector's staging server**: no real members, nothing public.
Its "Verify you are human" check uses a test key and passes by itself (tap the box if shown).

Read AGENT_BRIEF.md first for your tools, screenshot numbering, budget style and report
format. Everything there applies, with the changes below. **This brief wins where they differ.**

## Rules that replace the general ones
- **E-mail addresses: only `@example.com`**, e.g. `nector-<persona>-<4 random digits>@example.com`.
  Never `simulator.amazonses.com` or any real domain. Nector's server never sends to example.com,
  so a confirmation e-mail will never arrive: that is expected, not a bug. Report what the app
  shows you instead (the "check your e-mail" step, Resend, Change e-mail, Sign out).
- Passwords you create: `NectorQA!` + 4 digits. Names: obviously fake ("Test Tester").
- Shared accounts (from `briefs/test-logins.md`, if that file exists): **never** delete them,
  block someone, submit a report, change their e-mail or password, or sign out other sessions.
  Open Report and Block, look, then **Cancel**.
- Never upload a real photo or document. If a picker opens, a built-in sample image is fine;
  otherwise note what you saw and cancel.
- Social sign-in (Google, Apple, LinkedIn): tap each button **once**, screenshot what opens,
  then go back. Do not type into a provider's page. A provider page opening is a pass.
- Budget: about **60 actions**. Stop earlier only for two crashes or 4 failed attempts on one step.

## Your mission (find your persona id)

### nector-new-android and nector-new-ios: a brand-new member
1. Cold start: opening animation, then the first screen. Time it roughly (screenshots).
2. "Get started": the pre-account questions, then create an account with e-mail + password.
   Try once with a bad e-mail (`abc`) and a too-short password first, and note the messages.
3. Finish the short profile setup: your name and role, your home country (it asks you to confirm),
   your project's stage and what you want from Nector. Skills, your work and a photo are optional and are
   offered on the waitlist; location is asked later in Discover, not here.
4. You should reach "confirm your e-mail" and/or the **waitlist**. Check: wording makes sense,
   Resend works (a message, no crash), Check status, Edit profile and the three optional
   suggestions if shown.
5. Relaunch the app (iOS: `gesture.sh relaunch`; Android: `adb shell am force-stop <APP_ID>`
   then `adb shell monkey -p <APP_ID> 1`). You are still signed in and land in the same place.
6. Sign out, then **Sign in** again with the same account: wrong password first (message?),
   then the right one.
7. Forgot password: open it, enter your example.com address, note the confirmation, go back.
8. Delete **this new account**: Delete account (waitlist screen bottom, or Settings) → Continue
   → type the e-mail and password → Delete. You are signed out. This is the last step.

### nector-a-android and nector-b-ios: a released member (shared logins)
Read `briefs/test-logins.md`. A-android signs in as **A**, B-ios as **B**. If the file is
missing, say so in the report, then do the nector-new mission instead.
1. Sign in with e-mail + password. If a location pre-prompt appears: A allows, B taps "Not now".
2. **Discover**: tap the right side of a card to go through its pages, the left side to go back.
   Open the full profile. Pass one card, then Undo. Note empty states truthfully.
3. **Distance** (A only): Discover → Discovery settings → Location on. Drag the slider to both
   ends (1 km and 250 km), then to about 50 km: the thumb should sit over the 50 mark. Tap a
   point on the track: it jumps there. Leave the screen and come back: the value is kept.
4. **Connect**: A, find **B** in Discover (or Explore) and tap Connect. B already said yes to A,
   so this should create a **Nection** right away (a match screen or the Nections tab).
   B: look for A in Nections; if not there yet, check again after the next steps.
5. **Chat**: open the Nection's conversation, send one short message
   ("QA <persona> <time>"). Background the app for ~30 s (home, wait, reopen): the message is
   still there. B: reply if A's message is visible. Note typing/read states.
6. **Safety**: in the chat or on the profile open ••• → Report → look → **Cancel**. Same for Block.
7. **Explore**: open a category and scroll. A category with too few people should say so.
8. **Connect tab** ("who wants to connect"): open it; a Premium notice is expected (v1 sells
   nothing). Confirm nothing can be bought.
9. **Profile and Settings**: open your own profile (strength card, links, CV if any), Edit
   profile and back **without saving**. Open every Settings row once and come back. Check
   Notifications settings and note whether the app asks for notification permission.
10. **Appearance**: is Nector dark everywhere, is the tab bar readable, any light flash?
11. Sign out, then sign in again: you land on Discover, not the waitlist.

### Any other persona
Explore as a new member, following the nector-new mission.

## Diagnostics: add this to report.md (before the opinion)
A table with one row per numbered step of your mission:
`| Step | Result | Screens | Note |` where Result is one of **pass**, **fail**, **blocked**
(could not reach it), or **needs a human** (needs something this phone cannot do: a real
inbox, a real social account, camera, push, payment, a second real person). Then a line
`Cold start: about N s` and `Crashes: N`.

In `findings.json`, add next to `score` and `issues`:
`"checks": [{"step": "2", "name": "Discover pages", "result": "pass", "screens": ["07"]}]`.
