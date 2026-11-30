# Nector on the agent testers

Changes on top of the template (branch `claude/project-thread-4b99oc`):
- `briefs/nector.md`: the Nector mission (new member on each platform, released members A and B,
  diagnostics table per step). Built from the CC repo's Android tester checklist and journey matrix.
- `personas.json`: four Nector personas, all in London, English:
  `nector-new-android`, `nector-a-android` (Pixel 7), `nector-new-ios` (iPhone SE), `nector-b-ios` (iPhone 16).
- `agent-testers.yml`: two optional secrets, nothing public:
  - `PREBUILT_APK_URL`, `PREBUILT_IOS_URL`: EAS download links of the `qa` APK and the `qa-simulator` build
    (staging API, test-key human check), so the run downloads them instead of building.
  - `TEST_LOGINS`: Markdown with the e-mail and password of synthetic staging members A and B,
    written to `briefs/test-logins.md` inside the runner only (git-ignored).

## Run it

```bash
gh workflow run agent-testers.yml --ref claude/project-thread-4b99oc \
  -f app_id=network.nector.app -f brief=briefs/nector.md \
  -f android_personas=nector-a-android,nector-new-android -f ios_personas=nector-b-ios,nector-new-ios \
  -f android_build='curl -fsSL -o app.apk "$PREBUILT_APK_URL"' -f apk_path=app.apk \
  -f ios_build='curl -fsSL -o ios.tgz "$PREBUILT_IOS_URL" && mkdir -p sim && tar xzf ios.tgz -C sim && mv "$(find sim -name "*.app" -maxdepth 3 | head -1)" Nector.app' \
  -f ios_app_path=Nector.app -f record_video=true -f block_hosts="app.posthog.com eu.i.posthog.com us.i.posthog.com"
bash scripts/collect.sh <run id>
```
