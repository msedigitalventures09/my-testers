# Mission: check the second round of fixes after build 47 (Nector, staging QA build)

Nector is a global networking app (see `briefs/nector.md`). This QA build talks to Nector's **staging** server and
carries fixes for what earlier testers found. Follow your persona's steps below **exactly**, take the screenshots they
ask for, and report what you see. Do not explore beyond them. Budget: about 50 actions.

Read AGENT_BRIEF.md for your tools, numbering and report format, and `briefs/nector.md` for the rules on e-mail
addresses (`nector-<persona>-<4 random digits>@example.com` only), passwords (`NectorQA!` + 4 digits), fake names,
the shared accounts (never delete or change them) and social sign-in. **This brief wins where they differ.**

How to type and use the keyboard (both matter here):
- Type one short piece at a time; a whole value typed at once can lose characters in some forms.
- To move to the next field, tap the **keyboard's own action key** (the arrow or "Next" at the bottom right of the
  on-screen keyboard). Do **not** use `adb shell input keyevent 66`: that is a hardware Enter and closes the keyboard.
- 📸 means a screenshot **without closing the keyboard first** when the step says the keyboard is open.

Report each numbered step as **pass**, **fail**, **blocked** or **needs a human** in a Diagnostics table with the
screenshot numbers and one line on what you saw. Don't guess: if a screenshot doesn't show it, say so.

## nector-new-android, grace, anna, layla (Android): sign-up through deletion
1. First screen 📸. Is the main action visible without scrolling? (grace, anna: is it pinned at the bottom?)
2. Get started. On each question 📸: is Continue visible without scrolling, and does it stay put when you tick an answer?
   Tick one answer on question 1 and one on question 2.
3. Date of birth: tap **Day** 📸 (a panel with a wheel should open where the keyboard would be, with Done), choose a
   day, tap **Month**, choose a month, tap **Done** 📸. Type the year in **Year** (the number pad opens) 📸. Then press
   the system **Back** once with the panel or keyboard open: it should only close it. Choose a country (type `United`,
   pick one). 📸 the line under the date that reads it back: which format and month name?
4. grace and layla only: press system Back until you are on question 2, then Continue: 📸 are your date and country
   still filled in?
5. Continue (the age check). Continue with e-mail. Type `abc` as the e-mail and `abc` as the password, tap **Create
   account**. 📸: the e-mail message and its example address on its own line; did the Create account button stay where
   it was? Which field has the focus?
6. Fix both (your example.com address, a `NectorQA!` + 4 digits password, a fake name) and Create account. 📸 the
   result. If you see "Couldn't create your account", 📸 it and say so.
7. Go through the profile steps: 📸 each "Step N of M" line (consecutive?) and whether Continue is pinned at the bottom
   with the last option, Sign out and Delete account still reachable by scrolling above it.
8. On the waitlist tap **Check status** 📸 at once, without scrolling: is the answer visible?
9. Waitlist bottom → **Delete account** → Continue. Tap the e-mail field 📸 (keyboard open: is your address shown on its
   own line above the fields?). Type your address, tap the keyboard's action key 📸 (focus in the password field, the
   keyboard still open?). Type a **wrong** password and tap Delete account 📸: the reason should show **inside the
   sheet**, the password field emptied, the sheet still open. Type the right password, tap Delete account with the
   keyboard open 📸, then the result 📸.

## kenji (Android, flaky network): reconnecting
1. Sign-in screen → Continue with e-mail. Turn the network off (`adb shell svc wifi disable` and `adb shell svc data
   disable`), wait 10 s 📸 (the security check should say it couldn't load). Turn it back on (`enable`), wait 15 s
   📸: did the check come back by itself, without Retry?
2. Create an account as in steps 5-6 above, go to the waitlist, open Delete account → Continue, fill both fields, turn
   the network off, tap Delete account 📸 (a reason inside the sheet?). Turn it on and delete for real 📸.

## nector-a-android (shared member A, Android) and nector-b-ios (shared member B, iPhone): the distance marks
1. Sign in (briefs/test-logins.md). Discover → Discovery settings → Location on (allow it) → **Near me**.
2. Drag the thumb until the value reads **40 km** 📸, then **50 km** 📸: is the "50" mark under the thumb only at 50?
3. Set it back to **Everywhere**. Sign out.

## nector-new-ios, sven, amira (iPhone)
Do the Android sign-up through deletion steps 1-9 (on iPhone there is no system Back: use the screen's Back). Also:
- On the Year field 📸 the bar above the number pad: what does its button say, in which language?
- amira: at step 6 create the account, sign out, then **Create an account again with the same address** 📸 the alert:
  is it in Arabic, and does it offer **Sign in** next to dismissing it? Tap Sign in 📸: is only your address filled in?
- sven: report the number of scrolls needed on the first screen and each question.

## Diagnostics: add this to report.md
`| Step | Result | Screens | What I saw |`, one row per numbered step. Then `Crashes: N`. In `findings.json`, add
`"checks": [{"step": "3", "name": "...", "result": "pass", "screens": ["07"]}]`.
