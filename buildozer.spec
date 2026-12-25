[app]
title = AI TRADING PRO
package.name = aitradingpro
package.domain = uz.aitradingpro
source.dir = app
source.include_exts = py,png,jpg,kv,atlas
version = 0.2.0
requirements = python3,kivy==2.3.0,requests,certifi,urllib3,charset-normalizer,idna
orientation = portrait
fullscreen = 0

android.permissions = INTERNET
android.api = 34
android.minapi = 23
android.ndk = 25b
android.archs = arm64-v8a
android.sdk_path = /usr/local/lib/android/sdk
android.skip_update = True
android.accept_sdk_license = True
p4a.branch = v2024.01.21

[buildozer]
log_level = 2
warn_on_root = 1
