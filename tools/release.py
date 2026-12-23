"""Check the release tree, then optionally build both ZIP files from an allowlist."""

import argparse
from hashlib import sha256
from html import unescape
from io import BytesIO
from pathlib import Path
import re
import struct
import subprocess
import sys
from unicodedata import normalize
from urllib.parse import unquote
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import zlib

ROOT = Path(__file__).resolve().parents[1]
VERSION = "0.3.1"
STABLE = "0.3.1"  # Version linked from the installation guides.
SLUG = "baishi-inn"
SKILL = f"skills/{SLUG}/"
RUNTIME = (
    "SKILL.md", "agents/openai.yaml", "LICENSE", "NOTICE",
    "references/team.md", "references/people.md", "references/project.md",
    "references/acceptance.md", "references/host.md", "references/experience.md",
)
PORTRAITS = tuple(f"docs/crew/{i:02}.png" for i in range(1, 13))
PAGES = {"README.md": "zh", "README.en.md": "en"}
CHECKS = ("tests/check_workshop.py", "tests/check_dispatch.py", "tests/check_experience.py",
          "tests/check_quote.py")
DISPATCH = "examples/dispatch/TASK.md"
GUIDES = {"README.md": "docs/clients.md", "README.en.md": "docs/clients.en.md"}
# The GIFs and matching static panels are reviewed together before updating these digests.
DEMO_SHA256 = {
    "docs/demo/workshop-zh.gif": "1c67db53c92c5172f9aaa33cb6f1f9b204899888fb46f3814b09c8ec99636bd9",
    "docs/demo/workshop-zh.png": "1dd5aa2fc828184c74295cd61ce5219d6822b4f347662883b612242b20ea9c7b",
    "docs/demo/workshop-en.gif": "72983221534da82a7be17ab878ef4ca930d694f0ac1480d53866a47167da04f8",
    "docs/demo/workshop-en.png": "b7de0c048b0dac869d2e31b28fe4bb59e13e3ade9ffc14b296571b35ce8d18b2",
}
GIFS = tuple(name for name in DEMO_SHA256 if name.endswith(".gif"))
IMAGES = {
    **{name: (2416, 1940) for name in DEMO_SHA256 if name.endswith(".png")},
    "docs/banner.png": (1536, 448),
    "docs/handoff.png": (1600, 756),
    "docs/social-preview.png": (1280, 640),
    "docs/crew/overview.png": (1152, 648),
    **dict.fromkeys(PORTRAITS, (1200, 800)),
}
SOURCE = (
    ".gitattributes", ".gitignore", "LICENSE", "README.md", "README.en.md",
    ".github/workflows/check.yml", ".github/ISSUE_TEMPLATE/01-problem.yml",
    ".github/ISSUE_TEMPLATE/02-improvement.yml", ".github/ISSUE_TEMPLATE/03-experience.yml",
    "docs/acceptance-scenarios.md", "docs/experience.md", "examples/experience/candidate.json",
    "CHANGELOG.md", "ACKNOWLEDGEMENTS.md", "tools/release.py",
    "CONTRIBUTING.md", "ROADMAP.md", "examples/README.md", "examples/README.en.md",
    "examples/quote/README.md", "examples/quote/quote.py", "examples/quote/replay.py",
    *GUIDES.values(), "docs/crew.md", "docs/validation.md", *CHECKS,
    DISPATCH, "examples/dispatch/expected/r1.json", "examples/dispatch/expected/r2.json",
    "examples/dispatch/expected/r3.json", "examples/dispatch/expected/pickup.txt",
    "examples/workshop/TASK.md", "examples/workshop/source.json",
    "examples/workshop/draft/notices.txt", "examples/workshop/draft/schedule.json",
    "examples/workshop/expected/notices.txt", "examples/workshop/expected/schedule.json",
) + tuple(IMAGES) + GIFS + tuple(SKILL + path for path in RUNTIME)


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


# Keep checks on the same text that goes into the archives, before link diagnostics.
EMAIL = re.compile(r"[\w.+%-]{1,64}@(?:[a-z0-9-]+\.)+[a-z]{2,}(?![a-z0-9-])", re.I)
PHONE = re.compile(
    r"(?<![a-z0-9])(?:"
    r"(?:86[ -]?)?1[3-9]\d[ -]?\d{4}[ -]?\d{4}"  # mainland mobile
    r"|(?:\(0\d{2,3}\)|0\d{2,3})[ -]?\d{7,8}"    # landline with area code
    r"|\+[1-9](?:[ ().-]*\d){7,14}"               # international prefix
    r"|(?:tel|sms):\s*[\d(](?:[ ()-]*\d){6,14}"
    r")(?![a-z0-9])", re.I
)
# Require a labelled ID or a direct contact route, not a service name alone.
ID_SEP = r"""["'`]?[ \t]*[:=][ \t]*["'`]?"""
SOCIAL = re.compile(
    rf"(?<![a-z0-9])(?:微信|WeChat)(?:(?:号|\s*ID)(?:{ID_SEP}|\s+)|{ID_SEP})"
    r"[a-z][a-z0-9_-]{5,19}(?![a-z0-9_-])"
    rf"|(?<![a-z0-9])QQ(?:号码?)?(?:{ID_SEP}|\s+)[1-9]\d{{4,11}}(?!\d|\.\d)"
    r"|(?<![a-z0-9.-])(?:https?://)?(?:"
    r"(?:weixin\.qq\.com/r|u\.wechat\.com|work\.weixin\.qq\.com/ca|qm\.qq\.com/q)/[\w-]+"
    r"|wpa\.qq\.com/msgrd\?[^\s]*\buin=\d+|qm\.qq\.com/cgi-bin/qm/qr\?|wa\.me/\d+"
    r"|(?:t|telegram)\.me/(?!share/|proxy\b)[a-z][a-z0-9_]{4,})"
    r"|(?:weixin://dl/chat\?|mqqwpa://im/chat\?)[^\s]+", re.I
)


def check_contacts(name, text):
    """Flag likely contacts without logging the value or the source line."""
    for number, line in enumerate(text.splitlines(), 1):
        line = normalize("NFKC", unescape(unquote(line)))
        if "@" in line:
            for match in EMAIL.finditer(line):
                address = match.group().lower()
                if address.endswith("@users.noreply.github.com") or address == "noreply@github.com":
                    continue
                raise SystemExit(f"{name}:{number}: possible email")
            line = EMAIL.sub(" ", line)  # A GitHub account ID can resemble a phone number.
        if PHONE.search(line):
            raise SystemExit(f"{name}:{number}: possible phone")
        if SOCIAL.search(line):
            raise SystemExit(f"{name}:{number}: possible social contact")


def read_tree():
    files = {}
    for name in SOURCE:
        path = ROOT / name
        require(path.resolve() == path and path.is_file(), f"Check file: {name}")
        files[name] = path.read_bytes()
        require(files[name], f"Empty file: {name}")
        if name not in IMAGES and name not in GIFS:
            text = files[name].decode("utf-8")
            check_contacts(name, text)
            require(not text.startswith("\ufeff"), f"UTF-8 BOM: {name}")
            require("\r" not in text and text.endswith("\n"), f"Expected LF: {name}")
    print(f"PASS {len(files) - len(IMAGES) - len(GIFS)} UTF-8 texts with LF")
    return files


def check_png(name, data, size):
    """Check PNG headers and chunk integrity without an image library."""
    header = b"\x89PNG\r\n\x1a\n" + struct.pack(">I4sII", 13, b"IHDR", *size)
    require(data.startswith(header), f"Expected PNG {size}: {name}")
    if name in PORTRAITS:
        require(data[25:26] == b"\x02", f"Expected RGB portrait: {name}")
    offset = 8
    has_image = False
    while offset + 12 <= len(data):
        length, tag = struct.unpack_from(">I4s", data, offset)
        end = offset + 8 + length
        require(end + 4 <= len(data), f"Truncated PNG chunk: {name}")
        crc = zlib.crc32(data[offset + 4:end])
        require(crc == struct.unpack_from(">I", data, end)[0], f"PNG CRC error: {name}")
        offset = end + 4
        if tag == b"IDAT" and length:
            has_image = True
        if tag == b"IEND":
            require(has_image and not length and offset == len(data), f"Invalid PNG: {name}")
            return
    raise ValueError(f"Missing PNG end: {name}")


def check_gallery(files):
    for name, digest in DEMO_SHA256.items():
        require(sha256(files[name]).hexdigest() == digest, f"Unreviewed demo: {name}")
    for page, language in PAGES.items():
        stem = re.escape(f"docs/demo/workshop-{language}")
        text = files[page].decode("utf-8")
        animation = rf"\[!\[[^\]\n]+\]\({stem}\.gif\)\]\({stem}\.png\)"
        still = rf"\[[^!\]\n]+\]\({stem}\.png\)"
        require(re.search(animation, text), f"Check linked animation in {page}")
        require(re.search(still, text), f"Check standalone six-panel link in {page}")
    for name, size in IMAGES.items():
        check_png(name, files[name], size)
    require(len(files["docs/social-preview.png"]) < 1_000_000, "Social preview too large")
    require(len({files[p] for p in PORTRAITS}) == len(PORTRAITS), "Duplicate portrait")

    # The first column of the public roster gives the role, then an optional alias.
    people = files[SKILL + "references/people.md"].decode("utf-8")
    rows = [line for line in people.splitlines() if line.startswith("|")][2:]
    roles = [line.split("|")[1].split("·")[0].strip() for line in rows]
    require(len(roles) == len(set(roles)) == len(PORTRAITS), "Check public roster")
    gallery = files["docs/crew.md"].decode("utf-8")
    sections = re.split(r"^### +(.+)$", gallery, flags=re.M)
    titles = [f"{i:02} {role}" for i, role in enumerate(roles, 1)]
    require([h.strip() for h in sections[1::2]] == titles, "Check crew headings against roster")
    for title, body, path in zip(titles, sections[2::2], PORTRAITS):
        images = re.findall(r"!\[[^\]\n]+\]\((crew/[0-9]+\.png)\)", body)
        require(images == [path.removeprefix("docs/")], f"Check portrait for {title}")
    print(f"PASS {len(IMAGES)} PNGs, {len(GIFS)} GIFs, {len(roles)} crew headings and portrait links in roster order")


def heading_anchors(markdown):
    # GitHub-style fragments for the plain Markdown headings used in this tree.
    anchors = set()
    for heading in re.findall(r"^#{1,6} +(.+)$", markdown, re.M):
        base = re.sub(r"[^\w -]", "", heading.strip().lower()).replace(" ", "-")
        slug = base
        index = 1
        while slug in anchors:
            slug = f"{base}-{index}"
            index += 1
        anchors.add(slug)
    return anchors


def check_links(files):
    count = 0
    for name, data in files.items():
        if not name.endswith(".md"):
            continue
        targets = set()
        body = re.sub(r"<!--.*?-->", "", data.decode("utf-8"), flags=re.S)
        for href in re.findall(r"\]\(([^)]+)\)", body):
            if href.startswith("https://"):
                continue
            rel, _, anchor = href.partition("#")
            target = (ROOT / name).parent / rel if rel else ROOT / name
            key = target.resolve().relative_to(ROOT).as_posix()
            require(key in files, f"{name} -> {href}")
            targets.add(key)
            if anchor:
                anchors = heading_anchors(files[key].decode("utf-8"))
                require(unquote(anchor) in anchors, f"{name} -> {href}")
            if name.startswith(SKILL):
                require(key.startswith(SKILL), f"Link outside install package: {href}")
            count += 1
        if name in GUIDES:
            for entry in ("examples/" + name, "examples/quote/README.md", "docs/handoff.png",
                          "CONTRIBUTING.md", "ROADMAP.md"):
                require(entry in targets, f"{name} missing {entry}")
            download = f"https://github.com/Class-end/{SLUG}/releases/download/v{STABLE}/"
            require(f"]({download}{SLUG}-{STABLE}-skill.zip)" in body, f"Check download in {name}")
            require(GUIDES[name] in targets, f"Missing matching client guide in {name}")
            require("docs/acceptance-scenarios.md" in targets, f"Missing exercises in {name}")
            require(DISPATCH in targets, f"Missing dispatch exercise in {name}")
            require("docs/experience.md" in targets, f"Missing casebook guide in {name}")
            for artifact in ("skill.zip", "source.zip"):
                require(f"{SLUG}-{STABLE}-{artifact}" in body, f"Check {artifact} in {name}")
            require("docs/crew.md" in targets, f"Missing crew guide link in {name}")
    print(f"PASS {count} local references")


def build_version(files):
    """Label each development tree without requiring Git or a clock."""
    if VERSION == STABLE:
        return VERSION
    require(VERSION.endswith("-dev"), "Unreleased version must end in -dev")
    digest = sha256()
    for path in sorted(files):
        digest.update(path.encode("utf-8") + b"\0" + sha256(files[path]).digest())
    return f"{VERSION}.{digest.hexdigest()[:12]}"


def archive(entries, folder):
    # Fixed entry ordering, timestamp and file mode for repeatable local builds.
    stream = BytesIO()
    with ZipFile(stream, "w") as z:
        for path, data in sorted(entries.items()):
            info = ZipInfo(folder + "/" + path, (2026, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            z.writestr(info, data, compress_type=ZIP_DEFLATED)
    with ZipFile(stream) as z:
        require(z.testzip() is None, "CRC error")
        require(len(z.namelist()) == len(entries), "Unexpected archive size")
        for name, data in entries.items():
            require(z.read(folder + "/" + name) == data, f"ZIP differs: {name}")
    return stream.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", action="store_true", help="Build archives in dist/v<build>/")
    args = parser.parse_args()
    files = read_tree()
    require(files["LICENSE"] == files[SKILL + "LICENSE"], "Check MIT license")
    require(files[SKILL + "NOTICE"].splitlines()[0].endswith(f"Baishi Inn {VERSION}".encode()),
            "Check NOTICE version")
    for guide in GUIDES.values():
        require(f"{SLUG}-{STABLE}-skill.zip".encode() in files[guide], f"Check version in {guide}")
    require(f"## {VERSION}" in files["CHANGELOG.md"].decode().splitlines(), "Missing changelog entry")
    check_gallery(files)
    check_links(files)
    for script in CHECKS:
        if subprocess.run([sys.executable, "-B", "-X", "utf8", str(ROOT / script)]).returncode:
            sys.exit(f"{script} failed. No archives written.")
    # Package only the same revision that was just checked.
    for name, data in files.items():
        require((ROOT / name).read_bytes() == data, f"Changed during checks: {name}")
    runtime = {n: files[SKILL + n] for n in RUNTIME}
    print(f"PASS {len(runtime)} skill files, {len(files)} source files")
    if args.build:
        version = build_version(files)
        dest = ROOT / "dist" / f"v{version}"
        require(dest.resolve() == dest, "Check output folder")
        dest.mkdir(parents=True, exist_ok=True)
        base = f"{SLUG}-{version}"
        outputs = {
            base + "-skill.zip": archive(runtime, SLUG),
            base + "-source.zip": archive(files, base),
        }
        manifest = "".join(f"{sha256(data).hexdigest()}  {name}\n"
                           for name, data in outputs.items())
        outputs["SHA256SUMS.txt"] = manifest.encode("ascii")
        for name, data in outputs.items():
            path = dest / name
            require(not path.is_symlink(), f"Refusing linked output: {name}")
            if path.exists():
                require(path.read_bytes() == data, f"Existing {name} differs. Move it first.")
        for name, data in outputs.items():
            path = dest / name
            if not path.exists():
                with path.open("xb") as f:
                    f.write(data)
        print(f"PASS archives in {dest.relative_to(ROOT).as_posix()}/")
        print(manifest, end="")


if __name__ == "__main__":
    main()
