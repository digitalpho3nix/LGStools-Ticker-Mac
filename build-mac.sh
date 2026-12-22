#!/bin/sh
# Run on a Mac, in the same folder as ticker_app.py
cd "$(dirname "$0")" || exit 1
python3 -m venv .build || exit 1
.build/bin/pip install PySide6 pyinstaller pillow || exit 1
.build/bin/pyinstaller --noconfirm --windowed --name "Event Ticker" \
    --osx-bundle-identifier com.eventticker.app \
    --icon icon.png --add-data "icon.png:." --add-data "LICENSE.txt:." \
    --add-data "LGPL-3.0.txt:." --add-data "GPL-3.0.txt:." ticker_app.py || exit 1
mkdir -p "dist/Event Ticker" || exit 1
rm -rf "dist/Event Ticker/"*
ditto "dist/Event Ticker.app" "dist/Event Ticker/Event Ticker.app" || exit 1
cp LICENSE.txt LGPL-3.0.txt GPL-3.0.txt "dist/Event Ticker/" || exit 1
ditto -c -k --keepParent "dist/Event Ticker" "EventTicker-mac-$(uname -m).zip" || exit 1
echo "Done: EventTicker-mac-$(uname -m).zip"
