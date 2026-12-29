"""Build the Windows folder and a self-contained redistribution ZIP."""
import hashlib
from importlib import metadata
import json
from pathlib import Path
import shutil
import ssl
import subprocess
import sys
import tarfile


ROOT = Path(__file__).resolve().parent
SPEC = ROOT / "ZamanMatik.spec"
DIST = ROOT / "dist"
APP = DIST / "ZamanMatik"
SOURCE = APP / "kaynak"
LICENSES = APP / "licenses"


def source_archives():
    cache = ROOT / "build" / "sources"
    cache.mkdir(parents=True, exist_ok=True)
    for url, expected in json.loads((ROOT / "sources.json").read_text(encoding="utf-8")):
        name = url.rsplit("/", 1)[1]
        path = cache / name
        bundled = ROOT / "upstream" / name
        if bundled.is_file():
            path = bundled
        candidate = path
        if not path.is_file():
            candidate = cache / (name + ".part")
            subprocess.run([
                "curl.exe", "--proto", "=https", "--fail", "--location", "--retry", "2",
                "--output", str(candidate), url,
            ], check=True)
        with candidate.open("rb") as stream:
            if hashlib.file_digest(stream, "sha256").hexdigest() != expected:
                raise ValueError(f"SHA-256 mismatch: {candidate}")
        if candidate != path:
            candidate.replace(path)
        yield path


def collect_notices(archives):
    shutil.copyfile(Path(sys.base_prefix) / "LICENSE.txt", LICENSES / "Python.txt")
    for package in ("PyQt5-Qt5", "PyQt5-sip", "requests", "certifi", "charset-normalizer",
                    "idna", "urllib3", "pyinstaller", "setuptools", "packaging"):
        dist = metadata.distribution(package)
        files = [f for f in dist.files if f.name.lower().startswith(("license", "notice", "copying"))]
        if not files:
            raise FileNotFoundError(f"No notices for {package}")
        notices = [f"{f}\n\n{f.read_text(encoding='utf-8-sig')}" for f in files]
        (LICENSES / f"{package}-{dist.version}.txt").write_text(
            "\n\n".join(notices), encoding="utf-8"
        )

    # Read upstream notices directly. No archive paths are extracted to disk.
    with (LICENSES / "Qt-Third-Party.txt").open("w", encoding="utf-8") as out:
        for path in archives:
            if not path.name.startswith(("qt", "PyQt5-")):
                continue
            with tarfile.open(path, mode="r|*") as archive:
                for member in archive:
                    if not member.isfile():
                        continue
                    basename = member.name.rsplit("/", 1)[-1].lower()
                    if member.name == "PyQt5-5.15.11/LICENSE":
                        (LICENSES / "PyQt5.txt").write_bytes(archive.extractfile(member).read())
                    if "/3rdparty/" in member.name and basename.startswith(
                        ("license", "copying", "notice", "copyright", "ftl.txt", "patents")
                    ):
                        data = archive.extractfile(member).read()
                        out.write(f"\n\n{member.name}\n\n")
                        out.write(decode_notice(data))


def decode_notice(data):
    try:
        return data.decode("utf-8-sig")
    except UnicodeDecodeError:
        return data.decode("latin-1")


def build():
    if sys.version_info[:2] != (3, 12) or not ssl.OPENSSL_VERSION.startswith("OpenSSL 3.5.10 "):
        raise RuntimeError("Use the Python and OpenSSL versions in README.md")
    for line in (ROOT / "requirements.txt").read_text(encoding="utf-8").splitlines():
        if "==" in line:
            name, version = line.split("==")
            if metadata.version(name) != version:
                raise RuntimeError(f"Expected {line}")
    archives = list(source_archives())
    subprocess.run([sys.executable, "-m", "PyInstaller", str(SPEC)], cwd=ROOT, check=True)
    (SOURCE / "upstream").mkdir(parents=True)
    for path in archives:
        shutil.copyfile(path, SOURCE / "upstream" / path.name)
    for name in ("main.py", SPEC.name, "build_release.py", "sources.json", "requirements.txt",
                 "README.md", "LICENSE", "THIRD_PARTY.md", "assets/icon.ico"):
        (SOURCE / name).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / name, SOURCE / name)
    for folder in ("logic", "models", "ui", "utils"):
        (SOURCE / folder).mkdir()
        for path in (ROOT / folder).glob("*.py"):
            shutil.copyfile(path, SOURCE / folder / path.name)
    shutil.copytree(ROOT / "licenses", SOURCE / "licenses")
    collect_notices(archives)
    for path in LICENSES.glob("*.txt"):
        path.read_text(encoding="utf-8-sig")
    if not (LICENSES / "PyQt5.txt").is_file():
        raise FileNotFoundError("PyQt5 license")
    print(shutil.make_archive(str(DIST / "ZamanMatik-1.4-Windows"), "zip", DIST, APP.name))


if __name__ == "__main__":
    build()
