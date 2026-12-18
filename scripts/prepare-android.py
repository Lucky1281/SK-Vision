from pathlib import Path
import re

manifest = Path("android/app/src/main/AndroidManifest.xml")
if not manifest.exists():
    raise SystemExit("Android manifest was not generated.")

xml = manifest.read_text(encoding="utf-8")
permissions = [
    '    <uses-permission android:name="android.permission.INTERNET" />',
    '    <uses-permission android:name="android.permission.CAMERA" />',
    '    <uses-permission android:name="android.permission.RECORD_AUDIO" />',
    '    <uses-permission android:name="android.permission.MODIFY_AUDIO_SETTINGS" />',
]
features = [
    '    <uses-feature android:name="android.hardware.camera.any" android:required="false" />',
    '    <uses-feature android:name="android.hardware.microphone" android:required="false" />',
]
for item in permissions + features:
    if item.split('android:')[1].split('=')[0] not in xml:
        xml = xml.replace("<application", item + "\n    <application", 1)
manifest.write_text(xml, encoding="utf-8")

variables = Path("android/variables.gradle")
if variables.exists():
    data = variables.read_text(encoding="utf-8")
    data, count = re.subn(r"(targetSdkVersion\s*=\s*)\d+", r"\g<1>36", data)
    if count:
        variables.write_text(data, encoding="utf-8")
        print("Android target SDK set to 36.")
    else:
        print("No targetSdkVersion setting found in variables.gradle; using Capacitor defaults.")

print("Camera and microphone permissions declared. Runtime permission prompts remain controlled by Android.")
