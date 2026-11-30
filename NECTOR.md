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

## Build from source instead (no EAS)

The CC repo is private: add a fine-grained, read-only (Contents) `SOURCE_REPO_TOKEN` for that repo only.
`BUILD_ARGS` (secret) holds the `qa` profile's environment from `apps/mobile/eas.json` as `KEY=VALUE` pairs
separated by spaces (plus `EAS_BUILD_GIT_COMMIT_HASH`, which Settings shows, and `SENTRY_DISABLE_AUTO_UPLOAD=true`).
`scripts/build/nector-android.sh` and `scripts/build/nector-ios.sh` install the pnpm monorepo from its root (Node 22,
the pinned pnpm), run Expo prebuild and build the release APK (x86_64) and the Simulator .app (arm64, unsigned,
the newest Xcode 26 on the runner). `ref` is a full commit of CC; build 1.0.0 (47) came from `4cca3db56`.

```bash
gh workflow run agent-testers.yml --ref claude/project-thread-4b99oc \
  -f source_repo=msedigitalventures09/CC -f ref=4cca3db56b58c71719de80d89e72f374af390ff0 -f app_dir=apps/mobile \
  -f app_id=network.nector.app -f brief=briefs/nector.md \
  -f android_personas=nector-a-android,nector-new-android -f ios_personas=nector-b-ios,nector-new-ios \
  -f android_build='bash "$GITHUB_WORKSPACE/scripts/build/nector-android.sh"' -f apk_path=app.apk \
  -f ios_build='bash "$GITHUB_WORKSPACE/scripts/build/nector-ios.sh"' -f ios_app_path=Nector.app \
  -f record_video=true
```
