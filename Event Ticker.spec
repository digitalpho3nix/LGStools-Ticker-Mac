# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['ticker_app.py'],
    pathex=[],
    binaries=[],
    datas=[('icon.png', '.'), ('LICENSE.txt', '.'), ('LGPL-3.0.txt', '.'), ('GPL-3.0.txt', '.')],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='Event Ticker',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=['icon.png'],
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='Event Ticker',
)
app = BUNDLE(
    coll,
    name='Event Ticker.app',
    icon='icon.png',
    bundle_identifier='com.eventticker.app',
)
