#!/bin/bash
# Start the sunrise lamp. rpi_ws281x needs root, so the venv's Python is called directly with sudo.
DIR="$(cd "$(dirname "$0")" && pwd)"
VENV="${VENV:-$DIR/../ws2812-env}"

sudo pkill -f "$DIR/app.py" 2>/dev/null
sudo "$VENV/bin/python3" "$DIR/app.py" >> "$DIR/app.log" 2>&1
