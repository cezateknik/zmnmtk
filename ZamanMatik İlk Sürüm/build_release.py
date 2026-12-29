"""Build the standalone Windows executable with embedded license notices."""
import hashlib
from importlib import metadata
import json
from pathlib import Path
import shutil
import ssl
import subprocess
import sys
import tarfile
from tempfile import TemporaryDirectory


ROOT = Path(__file__).resolve().parent
SPEC = ROOT / "ZamanMatik.spec"
DIST = ROOT / "dist"


def source_archives():
    cache = ROOT / "build" / "sources"
    cache.mkdir(parents=True, exist_ok=True)
    for url, expected in json.loads((ROOT / "sources.json").read_text(encoding="utf-8")):
        name = url.rsplit("/", 1)[1]
        if not name.startswith(("qt", "PyQt5-")):
            continue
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


def collect_notices(archives, licenses):
    licenses.mkdir()
    shutil.copyfile(Path(sys.base_prefix) / "LICENSE.txt", licenses / "Python.txt")
    for package in ("PyQt5-Qt5", "PyQt5-sip", "requests", "certifi", "charset-normalizer",
                    "idna", "urllib3", "pyinstaller", "setuptools", "packaging"):
        dist = metadata.distribution(package)
        files = [f for f in dist.files if f.name.lower().startswith(("license", "notice", "copying"))]
        if not files:
            raise FileNotFoundError(f"No notices for {package}")
        notices = [f"{f}\n\n{f.read_text(encoding='utf-8-sig')}" for f in files]
        (licenses / f"{package}-{dist.version}.txt").write_text(
            "\n\n".join(notices), encoding="utf-8"
        )

    # Read upstream notices directly. No archive paths are extracted to disk.
    with (licenses / "Qt-Third-Party.txt").open("w", encoding="utf-8") as out:
        for path in archives:
            with tarfile.open(path, mode="r|*") as archive:
                for member in archive:
                    if not member.isfile():
                        continue
                    basename = member.name.rsplit("/", 1)[-1].lower()
                    if member.name == "PyQt5-5.15.11/LICENSE":
                        (licenses / "PyQt5.txt").write_bytes(archive.extractfile(member).read())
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
    with TemporaryDirectory(dir=ROOT / "build") as staging:
        release = Path(staging)
        licenses = release / "licenses"
        collect_notices(archives, licenses)
        for directory in (ROOT / "licenses", licenses):
            for path in directory.glob("*.txt"):
                path.read_text(encoding="utf-8-sig")
        if not (licenses / "PyQt5.txt").is_file():
            raise FileNotFoundError("PyQt5 license")
        subprocess.run([sys.executable, "-m", "PyInstaller", str(SPEC),
                        "--", "--release-dir", staging], cwd=ROOT, check=True)
    print(DIST / "ZamanMatik.exe")


if __name__ == "__main__":
    build()
