#!/usr/bin/env python3
"""
AI Drama Generator - Build Helper Script
This script helps build the APK without Android Studio GUI
"""

import os
import sys
import subprocess
import urllib.request
import zipfile
import shutil
from pathlib import Path

PROJECT_DIR = Path(__file__).parent.absolute()
GRADLE_VERSION = "8.2"
ANDROID_SDK_URL = "https://dl.google.com/android/repository/commandlinetools-linux-11076708_latest.zip"

def check_java():
    """Check if Java is installed"""
    try:
        result = subprocess.run(["java", "-version"], capture_output=True, text=True)
        print(f"✓ Java found: {result.stderr.splitlines()[0]}")
        return True
    except FileNotFoundError:
        print("✗ Java not found. Please install JDK 17+")
        print("  Ubuntu: sudo apt install openjdk-17-jdk")
        print("  macOS: brew install openjdk@17")
        return False

def download_gradle_wrapper():
    """Download Gradle wrapper JAR"""
    gradle_wrapper_dir = PROJECT_DIR / "gradle" / "wrapper"
    gradle_wrapper_dir.mkdir(parents=True, exist_ok=True)
    
    wrapper_jar = gradle_wrapper_dir / "gradle-wrapper.jar"
    if not wrapper_jar.exists():
        print("Downloading Gradle wrapper...")
        # Use a mirror or create minimal wrapper
        print("Note: Using system Gradle if available")
        return False
    return True

def check_android_sdk():
    """Check if Android SDK is available"""
    sdk_path = os.environ.get("ANDROID_HOME") or os.environ.get("ANDROID_SDK_ROOT")
    if sdk_path and Path(sdk_path).exists():
        print(f"✓ Android SDK found: {sdk_path}")
        return True
    
    # Try common locations
    common_paths = [
        Path.home() / "Android" / "Sdk",
        Path("/opt/android-sdk"),
        Path("/usr/lib/android-sdk"),
    ]
    
    for path in common_paths:
        if path.exists():
            print(f"✓ Android SDK found: {path}")
            return True
    
    print("⚠ Android SDK not found")
    print("  Install Android Studio or:")
    print("  Ubuntu: sudo apt install android-sdk")
    print("  Or download from: https://developer.android.com/studio")
    return False

def build_apk():
    """Build the APK using Gradle"""
    print("\n" + "="*50)
    print("Building AI Drama Generator APK")
    print("="*50)
    
    os.chdir(PROJECT_DIR)
    
    # Try to use gradlew first
    gradlew = PROJECT_DIR / "gradlew"
    if gradlew.exists():
        try:
            print("\nRunning: ./gradlew assembleDebug")
            subprocess.run(["./gradlew", "assembleDebug"], check=True)
            print("\n✓ Build successful!")
            apk_path = PROJECT_DIR / "app" / "build" / "outputs" / "apk" / "debug" / "app-debug.apk"
            if apk_path.exists():
                print(f"\nAPK location: {apk_path}")
                return True
        except subprocess.CalledProcessError as e:
            print(f"✗ Gradle build failed: {e}")
        except Exception as e:
            print(f"✗ Error running Gradle: {e}")
    
    # Fallback: try system gradle
    try:
        result = subprocess.run(["gradle", "--version"], capture_output=True, text=True)
        print("\nUsing system Gradle...")
        subprocess.run(["gradle", "assembleDebug"], check=True)
        print("\n✓ Build successful!")
        return True
    except FileNotFoundError:
        print("✗ Neither Gradle wrapper nor system Gradle found")
        print("\nManual build instructions:")
        print("1. Install Android Studio")
        print("2. Open this project folder")
        print("3. Click Build > Build Bundle(s) / APK(s) > Build APK(s)")
        return False
    except subprocess.CalledProcessError as e:
        print(f"✗ Build failed: {e}")
        return False

def main():
    print("AI Drama Generator - Build Helper")
    print("-" * 40)
    
    # Check prerequisites
    has_java = check_java()
    has_sdk = check_android_sdk()
    
    if not has_java:
        print("\n✗ Cannot build without Java")
        sys.exit(1)
    
    print("\nPrerequisites check complete")
    
    # Build
    success = build_apk()
    
    if success:
        print("\n" + "="*50)
        print("SUCCESS! APK ready for installation on Android device")
        print("="*50)
        print("\nTo install:")
        print("1. Transfer APK to your Android device")
        print("2. Enable 'Install from Unknown Sources' in Settings")
        print("3. Tap the APK file to install")
    else:
        print("\n" + "="*50)
        print("Build requires Android Studio")
        print("="*50)
        print("\nQuick setup:")
        print("1. Download Android Studio: https://developer.android.com/studio")
        print("2. Install and open Android Studio")
        print("3. File > Open > Select this project folder")
        print("4. Wait for Gradle sync to complete")
        print("5. Build > Build Bundle(s) / APK(s) > Build APK(s)")
        print("\nThe APK will be in: app/build/outputs/apk/debug/")
    
    return 0 if success else 1

if __name__ == "__main__":
    sys.exit(main())
