#!/bin/sh
# Builds the app for the iOS Simulator into app/ios/App/build (ignored). Prints the path of App.app at the end.
set -e
cd "$(dirname "$0")"
xcodebuild -project App.xcodeproj -scheme App -configuration Debug \
  -destination 'generic/platform=iOS Simulator' -derivedDataPath build/dd \
  CODE_SIGNING_ALLOWED=NO build 2>&1 | tee build/build.log | grep -E 'error:|warning: .*\.swift|BUILD (SUCCEEDED|FAILED)'
ls -d "$PWD"/build/dd/Build/Products/Debug-iphonesimulator/App.app
