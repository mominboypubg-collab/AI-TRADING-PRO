[app]
title = AI TRADING PRO
package.name = aitradingpro
package.domain = uz.aitradingpro
source.dir = app
source.include_exts = py,png,jpg,kv,atlas,json
version = 0.1.0
requirements = python3,kivy,requests
orientation = portrait
fullscreen = 0

android.permissions = INTERNET
android.api = 35
android.minapi = 23
android.archs = arm64-v8a
android.sdk_path = /usr/local/lib/android/sdk
android.skip_update = True
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
