#!/bin/zsh
# Install (or replace) the weekly launchd job that runs quarterly_refresh.sh. Remove it with:
#   launchctl bootout gui/$(id -u)/com.canary.quarterly-refresh; rm ~/Library/LaunchAgents/com.canary.quarterly-refresh.plist
set -eu
repo="${0:A:h:h}"; label=com.canary.quarterly-refresh; plist="$HOME/Library/LaunchAgents/$label.plist"
mkdir -p "$repo/logs"
cat > "$plist" <<P
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>Label</key><string>$label</string>
  <key>ProgramArguments</key><array>
    <string>/usr/bin/caffeinate</string><string>-i</string><string>$repo/infra/quarterly_refresh.sh</string>
  </array>
  <key>StartCalendarInterval</key><dict>
    <key>Weekday</key><integer>1</integer><key>Hour</key><integer>10</integer><key>Minute</key><integer>0</integer>
  </dict>
  <key>StandardOutPath</key><string>$repo/logs/refresh.log</string>
  <key>StandardErrorPath</key><string>$repo/logs/refresh.log</string>
</dict></plist>
P
plutil -lint "$plist"
launchctl bootout "gui/$(id -u)/$label" 2>/dev/null || true
launchctl bootstrap "gui/$(id -u)" "$plist"
echo "installed: every Monday at 10:00 (or at the next wake)"
