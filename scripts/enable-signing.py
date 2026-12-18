from pathlib import Path
import re

gradle = Path("android/app/build.gradle")
if not gradle.exists():
    raise SystemExit("Android app Gradle file not found.")

text = gradle.read_text(encoding="utf-8")
if "signingConfigs {" not in text:
    text = text.replace(
        "android {",
        """android {
    signingConfigs {
        release {
            storeFile file(System.getenv("ANDROID_KEYSTORE_PATH"))
            storePassword System.getenv("ANDROID_KEYSTORE_PASSWORD")
            keyAlias System.getenv("ANDROID_KEY_ALIAS")
            keyPassword System.getenv("ANDROID_KEY_PASSWORD")
        }
    }
""",
        1
    )

pattern = r"(buildTypes\s*\{\s*release\s*\{)"
if "signingConfig signingConfigs.release" not in text:
    text, count = re.subn(pattern, r"\1\n            signingConfig signingConfigs.release", text, count=1)
    if not count:
        raise SystemExit("Could not find release buildType to attach signing config.")

gradle.write_text(text, encoding="utf-8")
print("Release signing configuration enabled.")
