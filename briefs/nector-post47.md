# Mission: check the fixes made after build 47 (Nector, staging QA build)

Nector is a global networking app (see `briefs/nector.md` for what it is). This build is a QA build on
Nector's **staging** server with fixes for problems earlier testers found. Your job is narrow: follow your
persona's steps below **exactly**, take the screenshots they ask for, and report what you see. Do not explore.

Read AGENT_BRIEF.md for your tools, screenshot numbering and report format, and `briefs/nector.md` for the
rules on e-mail addresses (`nector-<persona>-<4 random digits>@example.com` only), passwords (`NectorQA!` + 4
digits), fake names, shared accounts (never delete or change them) and social sign-in. **This brief wins where
they differ.** Budget: about 45 actions. Take a screenshot at every step marked 📸, **without closing the
keyboard first** when the step says the keyboard is open.

Report each numbered step as **pass**, **fail**, **blocked** or **needs a human** in the Diagnostics table,
with the screenshot numbers, and say in one line what you saw. Don't guess: if a screenshot doesn't show it,
say so.

## nector-new-android and grace (Android): the deletion form and the keyboard
1. From the first screen: Get started → answer the two questions → date of birth (an adult) and a country →
   Continue with e-mail → create the account (fake name, example.com address, password). 📸 the first screen
   after the account is created.
   - **grace only, during the date step:** type the year, press the system **Back** once to close the keyboard,
     type `United` in the country field, choose **United States**, then press system **Back** once more.
     📸 after each Back. Report exactly which screen each Back led to and whether the date and country you
     entered were still there.
2. Finish the profile setup steps until the waitlist. 📸 each setup step's header (the "Step N of M" line).
3. On the waitlist, scroll to the bottom → **Delete account** → **Continue**.
4. Tap the e-mail field of "Confirm deletion". 📸 **with the keyboard open**: can you see the sentence, both
   fields and both buttons? Which field has the focus outline?
5. Type your address, one character at a time if you type with `adb shell input text` (a whole value at once
   loses characters in this form). Then tap the **keyboard's own action key** (the arrow at the bottom right of
   the on-screen keyboard), not `adb shell input keyevent 66`: that sends a hardware Enter, which closes the
   keyboard in React Native's Android fields. 📸 with the keyboard open: did the focus move to the password field,
   and is that field visible above the keyboard?
6. Type your password. 📸 with the keyboard open: is **Delete account** visible and tappable without closing the
   keyboard? If it is, tap it with the keyboard still open; if not, say what you had to do to reach it.
7. 📸 the result (an alert "Scheduled", then the sign-in screen).
8. On the sign-in screen: Continue with e-mail → tap the e-mail field. 📸 with the keyboard open: are "Other ways
   to sign in" and the language chip fully below the status bar (clock, battery)?
9. Type a wrong e-mail and password for an account that doesn't exist and tap **Sign in**. 📸 before the tap and
   after the error appears: note the **Sign in** button's position (its `bounds` in the screen's element list)
   in both, and say whether it moved.

## nector-a-android (Android, shared member A): the sign-in header and the distance slider
1. Sign in as A (briefs/test-logins.md). On the e-mail sign-in screen, 📸 with the keyboard open (header below
   the status bar?).
2. Discover → Discovery settings → turn Location on if it is off → choose **Near me**.
3. Tap the slider's track exactly above the **50** mark. 📸 and report the value shown ("NN km") and where the
   thumb sits relative to the marks 1 · 50 · 100 · 150 · 200 · 250.
4. Drag the thumb until the value reads **40 km**. 📸: where is the thumb relative to the 50 mark now?
5. Tap above **100**, then above **200**. 📸 each, with the value.
6. Leave the screen, come back. 📸: is the last value kept? Then set it back to **Everywhere**.
7. Sign out.

## nector-new-ios (iPhone SE): sign-up on this build, the answers, the date, the steps
1. Get started → tick two answers on question 1, pick one on question 2 → date of birth **1 August 2003**,
   country United Kingdom. 📸 the confirmation line under the date fields (which date format does it show?).
2. Continue with e-mail → fake name, example.com address, password → **Create account** once. 📸 what appears.
   Report the exact words. If an alert says the account couldn't be created, 📸 it, tap OK, tap Create account
   once more and 📸 again.
3. On the first setup screen 📸: does it say your two choices are saved? 📸 each setup step's "Step N of M" line
   and list the numbers you saw in order. On the last step (what you want from Nector), are your earlier answers
   already ticked?
4. On the waitlist: tap **Check status**. 📸 immediately, **without scrolling**: is the answer visible?
5. Sign out. Sign in with a **wrong** password: 📸 before tapping Sign in and after the error; did the Sign in
   button move? Then the right password. 📸 what appears (any "Keep / Ignore" question about your answers?).
6. Delete this account (waitlist bottom → Delete account → Continue → e-mail and password → Delete). 📸 the
   "Confirm deletion" form with both fields filled.

## nector-b-ios (iPhone 16, shared member B): the slider and the profile
1. Sign in as B. If asked about location, **allow** it this time.
2. Discover → Discovery settings → Location on → **Near me**. Do steps 3-6 of the nector-a-android mission
   (tap above 50, drag to 40, tap above 100 and 200, leave and return), with the same screenshots. Set it back
   to **Everywhere**.
3. Profile tab. 📸 the Profile strength card: what does it list to add? Settings: 📸 the Email verification row.
4. Settings → **Safety**. Count the seconds until the page shows text. 📸 at about 3 s and when it has loaded.
   Come back to Nector.
5. Sign out.

## amira (Arabic, right to left)
1. Do the nector-new-ios steps 1-3 in Arabic (date of birth 1 January 1994, Saudi Arabia). On the year field 📸
   the bar above the number pad: what does its button say, and in which language?
2. With a bad e-mail (`abc`) and a 3-character password, tap Create account. 📸 the two messages: is the example
   address in one piece and readable left to right?
3. After the account exists and you have reached the waitlist: sign out → Create an account again with the
   **same** address. 📸 the alert: which language is every sentence in?
4. Sign in to the account. Waitlist bottom → Delete account → Continue. 📸 the "Confirm deletion" sheet before
   typing: is your address in one piece on its own line?
5. Complete the deletion. 📸 the result.

## sven (largest text, small iPhone)
1. 📸 the first screen **without scrolling**: is "Get started" visible? If not, count the scrolls to reach it.
2. Get started. On each question 📸 without scrolling: is "Continue" visible?
3. On the date-of-birth step: enter 1 May 1946 and a country. 📸 before, during and after. Count the scrolls
   needed and say whether anything moved while you were choosing.
4. Continue with e-mail. Type `abc` in the e-mail field and a 3-character password, tap Create account. 📸 the
   messages: is `you@startup.com` broken across lines?
5. Stop here. Do not create an account.

## Any other persona
Do the nector-new-android mission.

## Diagnostics: add this to report.md
`| Step | Result | Screens | What I saw |`, one row per numbered step of your mission. Then `Crashes: N`.
In `findings.json`, add `"checks": [{"step": "4", "name": "...", "result": "pass", "screens": ["07"]}]`.
