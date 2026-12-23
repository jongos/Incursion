"""Build in memory, optionally export or check a local candidate."""
import argparse
from hashlib import sha256
from io import BytesIO
import re
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

from validate import ROOT, read, require, validate


def filename(root):
    version = read(root / "VERSION", 64).strip()
    require(re.fullmatch(r"v\d+\.\d+\.\d+", version), "Invalid VERSION")
    name = f"incursion-{version}.zip"
    intro = read(root / "README.md")
    require(set(re.findall(r"v\d+\.\d+\.\d+", intro)) == {version}
            and name in intro and f"Candidate {version}" in intro, "README drift")
    first = re.search(r"^## (.*)$", read(root / "CHANGELOG.md"), re.M)
    require(first and first[1] == version, "Changelog drift")
    require(f"/downloads/{name}" in read(root / "docs/index.html", 24576), "Landing page drift")
    return name


def build(files):
    buf = BytesIO()
    with ZipFile(buf, "w") as archive:
        for path, data in sorted(files.items()):
            entry = ZipInfo(path)
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, data, compress_type=ZIP_DEFLATED)
    return buf.getvalue()


def digest(data, name):
    return sha256(data).hexdigest() + "  " + name


def verify(data, name, sidecar, files):
    require(len(data) <= 24576, "ZIP over budget")
    require(sidecar.strip() == digest(data, name), "Checksum mismatch")
    with ZipFile(BytesIO(data)) as archive:
        require(archive.namelist() == sorted(files), "Archive inventory mismatch")
        for entry in archive.infolist():
            expected = files[entry.filename]
            require(entry.file_size == len(expected) and
                    entry.external_attr >> 16 == 0o100644 and
                    archive.read(entry) == expected, entry.filename)


def main():
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    files = validate()
    name = filename(ROOT)
    data = build(files)
    verify(data, name, digest(data, name), files)
    if args.write or args.verify:
        folder = ROOT / ("dist" if args.write else "downloads")
        require(not folder.is_symlink() and folder.resolve().parent == ROOT, "Unsafe archive directory")
        package = folder / name
        checksum = folder / (name + ".sha256")
        if args.write:
            folder.mkdir(exist_ok=True)
            require(not checksum.exists() and not checksum.is_symlink(), "Existing checksum")
            with package.open("xb") as output:
                output.write(data)
            with checksum.open("x", encoding="ascii", newline="\n") as output:
                print(digest(data, name), file=output)
        require(not package.is_symlink() and package.stat().st_size <= 24576, "Invalid ZIP")
        data = package.read_bytes()
        verify(data, name, read(checksum, 256), files)
    print(len(data), "bytes", digest(data, name))


if __name__ == "__main__":
    main()
