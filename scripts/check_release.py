"""Build in memory, optionally export or check a local candidate."""
import argparse
from hashlib import sha256
from html.parser import HTMLParser
from io import BytesIO
import re
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

from validate import ROOT, read, require, validate


class LandingPage(HTMLParser):
    """Collect targets from the static page without executing any markup."""

    def __init__(self):
        super().__init__()
        self.ids = set()
        self.links = []
        self.buttons = []
        self.text = []

    def handle_data(self, data):
        if data.strip():
            self.text.append(data.strip())

    def handle_starttag(self, tag, attrs):
        fields = dict(attrs)
        if "id" in fields:
            key = fields["id"]
            require(key and key not in self.ids, f"Invalid or repeated id: {key}")
            self.ids.add(key)
        if tag == "a":
            href = fields.get("href")
            require(href, "Missing link destination")
            self.links.append(href)
            if "button" in fields.get("class", "").split():
                self.buttons.append(href)


def check_links(root, intro, name):
    download = f"https://raw.githubusercontent.com/jongos/Incursion/main/downloads/{name}"
    repo = "https://github.com/jongos/Incursion"
    require(f"[Download the skill ZIP]({download})" in intro, "README ZIP destination")
    require(f"[SHA-256 checksum]({repo}/blob/main/downloads/{name}.sha256)" in intro,
            "README checksum destination")
    page = LandingPage()
    page.feed(read(root / "docs/index.html", 24576))
    page.close()
    markup = read(root / "docs/index.html", 24576)
    for asset in ("worlds.webp", "mobile.webp", "incursion.svg"):
        file = root / "docs" / asset
        require(file.is_file() and not file.is_symlink() and 0 < file.stat().st_size <= 256 * 1024
                and f'="{asset}"' in markup, "Missing or oversized page art")
    require("](docs/worlds.webp)" in intro, "Missing README art")
    tagline = "Where Worlds Collide"
    require(f"## {tagline}" in intro and tagline in page.text
            and f"**{tagline}**" in read(root / "skills/incursion/SKILL.md", 4096),
            "Tagline drift")
    example = "skills/incursion/references/examples.md"
    require(f"{repo}/blob/main/{example}" in page.links and (root / example).is_file(),
            "Example destination")
    require(f"{repo}/blob/main/tests/blind.md" in page.links
            and "[Blind comparisons](tests/blind.md)" in intro
            and (root / "tests/blind.md").is_file(), "Comparison destination")
    for link in page.links:
        if link.startswith("#"):
            require(link[1:] in page.ids, f"Broken anchor: {link}")
    require(page.buttons == ["#install", download], "Landing page actions")
    require("#example" in page.links and f"{repo}#install" in page.links,
            "Missing example or install guide")


def filename(root):
    version = read(root / "VERSION", 64).strip()
    require(re.fullmatch(r"v\d+\.\d+\.\d+", version), "Invalid VERSION")
    name = f"incursion-{version}.zip"
    intro = read(root / "README.md")
    require(set(re.findall(r"v\d+\.\d+\.\d+", intro)) == {version}
            and name in intro and f"Candidate {version}" in intro, "README drift")
    first = re.search(r"^## (.*)$", read(root / "CHANGELOG.md"), re.M)
    require(first and first[1] == version, "Changelog drift")
    check_links(root, intro, name)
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


def check_archive(folder, name, files, data=None):
    package = folder / name
    checksum = folder / (name + ".sha256")
    if data is not None:
        folder.mkdir(exist_ok=True)
        require(not checksum.exists() and not checksum.is_symlink(), "Existing checksum")
        with package.open("xb") as output:
            output.write(data)
        with checksum.open("x", encoding="ascii", newline="\n") as output:
            print(digest(data, name), file=output)
    require(not package.is_symlink() and package.stat().st_size <= 24576, "Invalid ZIP")
    data = package.read_bytes()
    verify(data, name, read(checksum, 256), files)
    return data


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
        data = check_archive(folder, name, files, data if args.write else None)
    print(len(data), "bytes", digest(data, name))


if __name__ == "__main__":
    main()
