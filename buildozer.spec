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

[buildozer]
log_level = 2
warn_on_root = 1

[android]
android.permissions = INTERNET
android.api = 35
android.minapi = 23
android.archs = arm64-v8a
android.build_tools_version = 35.0.0
