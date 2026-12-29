from pathlib import Path
import shutil


root = Path(SPECPATH)
icon = str(root / "assets" / "icon.ico")
app_name = "ZamanMatik"

a = Analysis(
    [str(root / "main.py")],
    pathex=[str(root)],
    binaries=[],
    datas=[(icon, "assets")],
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
    [],
    exclude_binaries=True,
    name=app_name,
    console=False,
    strip=False,
    upx=False,
    icon=icon,
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    name=app_name,
    strip=False,
    upx=False,
)

# The license dialog looks beside the executable, not under _internal.
app = Path(DISTPATH) / app_name
for name in ("LICENSE", "README.md", "THIRD_PARTY.md"):
    shutil.copyfile(root / name, app / name)
shutil.copytree(root / "licenses", app / "licenses", dirs_exist_ok=True)
