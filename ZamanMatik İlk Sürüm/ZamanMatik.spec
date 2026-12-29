import argparse
from pathlib import Path


root = Path(SPECPATH)
icon = str(root / "assets" / "icon.ico")
app_name = "ZamanMatik"
parser = argparse.ArgumentParser()
parser.add_argument("--release-dir", type=Path)
release = parser.parse_args().release_dir

datas = [(icon, "assets"), (str(root / "licenses"), "licenses")]
for name in ("LICENSE", "README.md", "THIRD_PARTY.md"):
    datas.append((str(root / name), "."))
if release:
    datas.append((str(release / "licenses"), "licenses"))

a = Analysis(
    [str(root / "main.py")],
    pathex=[str(root)],
    binaries=[],
    datas=datas,
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=["winshell", "win32com"],
    noarchive=False,
)
pyz = PYZ(a.pure)
exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name=app_name,
    console=False,
    strip=False,
    upx=False,
    icon=icon,
)
