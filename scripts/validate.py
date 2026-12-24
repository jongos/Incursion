"""Offline validator for the fixed Incursion package layout."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "incursion"
REFS = {f"references/{name}.md" for name in
        "architecture blending delivery design evidence examples resources synthesis".split()}
EXPECTED = REFS | {"SKILL.md", "agents/openai.yaml"}


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def read(path, limit=8192):
    require(path.is_file() and not path.is_symlink(), f"Missing or linked: {path}")
    require(path.stat().st_size <= 2 * limit, f"Oversized: {path}")
    data = path.read_bytes().replace(b"\r\n", b"\n")
    require(0 < len(data) <= limit and b"\0" not in data, f"Invalid size/text: {path}")
    return data.decode("utf8")


def validate(root=ROOT):
    skill = root / "skills" / "incursion"
    for directory in (root / "skills", skill, skill / "agents", skill / "references"):
        require(directory.is_dir() and not directory.is_symlink(), str(directory))
    paths = {p.relative_to(skill).as_posix() for p in skill.rglob("*")}
    require(paths == EXPECTED | {"agents", "references"}, "Unexpected package inventory")
    files = {name: read(skill / name, 6144 if name in REFS else 4096)
             for name in EXPECTED}
    core = files["SKILL.md"]
    require(re.match(r"---\nname: incursion\ndescription: [^:\n]{20,1024}\n---\n", core),
            "Invalid skill front matter")
    require(re.fullmatch(r'interface:\n  display_name: "Incursion"\n'
                         r'  short_description: "[^"\n]{25,64}"\n',
                         files["agents/openai.yaml"]), "Invalid interface")
    docs = {name: read(root / name) for name in
            ("README.md", "ROADMAP.md", "RESEARCH.md", "CHANGELOG.md", "tests/behavior.md", "tests/results.md", "tests/blind.md",
             "tests/roadmap.md", "tests/next/README.md", "tests/next/behavior.md")}
    for name, body in {**files, **docs}.items():
        if not name.endswith(".md"):
            continue
        require(len(re.findall(r"^# .+", body, re.M)) == 1, name)
        links = set(re.findall(r"\]\(([^)]*)\)", body))
        if name == "SKILL.md":
            require(links == REFS, "Unreachable or extra reference")
        base = skill if name in files else root
        for link in links:
            if link.startswith("https://"):
                continue
            target = (base / name).parent / link
            require(re.fullmatch(r"[A-Za-z0-9_./-]+", link) and
                    target.resolve().is_relative_to(base.resolve()) and target.is_file(),
                    f"Invalid link in {name}: {link}")
    payload = {"incursion/" + k: v.encode("utf8") for k, v in files.items()}
    require(sum(map(len, payload.values())) <= 32768, "Install budget exceeded")
    return payload


if __name__ == "__main__":
    package = validate()
    print(len(package), "files,", sum(map(len, package.values())), "bytes")
