"""Build the Windows folder and redistribution ZIP."""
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
RELEASE_API = "https://api.github.com/repos/cezateknik/zmnmtk/releases/tags/qt-pyqt5-5.15.2-kaynak"
RELEASE_SOURCES = {
    "qt-everywhere-src-5.15.2.tar.xz":
        "sha256:3a530d1b243b5dec00bc54937455471aaa3e56849d2593edb8ded07228202240",
    "PyQt5-5.15.11.tar.gz":
        "sha256:fda45743ebb4a27b4b1a51c6d8ef455c4c1b5d610c90d2934c7802b5c1557c52",
    "pyqt5_sip-12.20.2.tar.gz":
        "sha256:c62db22bf7ef3a82e196f01276e103523128b3ebbd5c8240811cb4bc4d609aee",
}


def published_sources():
    # Keep the local copies if anonymous access or any asset check fails.
    try:
        response = subprocess.check_output([
            "curl.exe", "--proto", "=https", "--fail", "--silent", "--show-error",
            "--max-time", "20", RELEASE_API,
        ])
        release = json.loads(response)
        available = {a["name"]: a.get("digest") for a in release["assets"]
                     if a["state"] == "uploaded"}
        if not release["draft"] and RELEASE_SOURCES.items() <= available.items():
            return True
    except (OSError, subprocess.CalledProcessError, ValueError, KeyError, TypeError):
        pass
    print("GitHub release not verified; including all source archives in ZIP.")
    return False


def hosted_archive(path):
    # The full Qt source release covers the individual 5.15.2 modules.
    return path.name in RELEASE_SOURCES or path.match("qt*-everywhere-src-5.15.2.tar.xz")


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
    hosted = published_sources()
    for path in archives:
        if not (hosted and hosted_archive(path)):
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
