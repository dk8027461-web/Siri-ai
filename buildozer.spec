[app]
title = Siri AI
package.name = siridhananjay
package.domain = org.dhananjay
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 1.0
requirements = python3==3.11.9,kivy==master,requests,urllib3,chardet,idna,certifi,pyjnius
orientation = portrait
fullscreen = 0
android.permissions = INTERNET,RECORD_AUDIO,CALL_PHONE,CAMERA
android.api = 33
android.minapi = 24
android.build_tools_version = 33.0.2
android.accept_sdk_license = True
android.archs = arm64-v8a
android.allow_backup = True
p4a.branch = develop

[buildozer]
log_level = 2
warn_on_root = 0
