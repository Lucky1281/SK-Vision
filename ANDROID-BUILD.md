# SK Vision Android build

This repository builds the existing web experience into an Android app with Capacitor using GitHub Actions. A computer is not required for the cloud build.

## Run a build
1. Open the repository's **Actions** tab.
2. Select **Build SK Vision for Android**.
3. Tap **Run workflow** on the main branch.
4. Wait for the workflow to finish, then open its run and download **sk-vision-android-build** under Artifacts.

The debug APK is for private testing only. The release AAB is unsigned unless the four Android signing secrets below are configured.

## Release signing secrets
A parent or guardian who manages the developer account should create and securely retain the app's upload keystore. Never commit a keystore or passwords to the repository.

Add these GitHub Actions repository secrets:
- ANDROID_KEYSTORE_BASE64 — the keystore file encoded as Base64
- ANDROID_KEYSTORE_PASSWORD
- ANDROID_KEY_ALIAS
- ANDROID_KEY_PASSWORD

When all four secrets exist, the workflow signs the release AAB. Keep secure backups of the keystore and passwords; losing them can block future updates.

## App identity
- Display name: SK Vision
- Android application ID: com.skvision.app

The application ID becomes the app's permanent Play Store identity after publication. Confirm it before the first store upload.

## Important
The cloud build is not a substitute for real-device testing. Verify camera permission prompts, hand tracking, VR mode, audio/voice features, external content, and screen rotation on Android before publishing. Prepare a truthful privacy policy and complete Play Console's Data safety form based on the app's actual behavior.
