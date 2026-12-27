"""Verify the six plain-text inputs for Reading public inventories.

The chapter contains both the pinned source links and the analysis code.
Download and extraction are opt-in. No file is imported or executed.
"""
import argparse
import hashlib
from pathlib import Path
import re
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / "local" / "inventories"
SHA256 = {
    "metagenome_assemblies.csv": "5666fba1823fe0ff049089ae6ea98f564f0e67379d19d7439d43e4eb75d7a250",
    "metadata.yaml": "528259a47988f2bc44b7cf7d4db5e33aa1cad7fd93d08b689dc5b09f1a25bb9c",
    "models.py": "cd69c5b808de82e897dc3ba918d6846002d6f6be05b4180ac4f3fc150b0893f5",
    "database-schema.md": "edbe1e174c645a99f9f78a2c1f09ae9f09c1c67cf56d5036d898cd25f47e7926",
    "atb_agc_files.tsv": "9348871d54609c739906d25b9352d7d164a063bd8d9b84fa5bd4400dd17cc6f7",
    "Proteins.md": "bcaf5d41178a2bda3900a8f16ef6a748302cf2bf61df7fff4225c55b237c48be",
}


def sources(chapter):
    """Use only GitHub file links with full revision IDs, ignoring line anchors."""
    pattern = r"https://github\.com/([\w.-]+/[\w.-]+)/blob/([0-9a-f]{40}/[\w./-]+)"
    links = {}
    for repository, path in re.findall(pattern, chapter):
        name = Path(path).name
        if name in SHA256:
            url = f"https://raw.githubusercontent.com/{repository}/{path}"
            if name in links and links[name] != url:
                raise ValueError(f"Conflicting revisions of {name}")
            links[name] = url
    if links.keys() != SHA256.keys():
        raise ValueError(f"Missing pinned links for {sorted(SHA256.keys() - links.keys())}")
    return links


def check_input(name, url, download):
    # Keep the schema declaration as plain text outside Python's import path.
    dest = CACHE / ("models.py.txt" if name == "models.py" else name)
    if dest.exists():
        data = dest.read_bytes()
    elif download:
        with urlopen(url, timeout=45) as response:
            data = response.read(1_000_000)  # Each published inventory is under 200 kB.
    else:
        raise FileNotFoundError(f"Missing {dest}. Use --download to fetch missing inputs.")
    if hashlib.sha256(data).hexdigest() != SHA256[name]:
        raise ValueError(f"Checksum mismatch for {name}. Check the revision and local copy.")
    if not dest.exists():
        dest.parent.mkdir(parents=True, exist_ok=True)
        with dest.open("xb") as out:
            out.write(data)
    print(f"Verified {dest.relative_to(ROOT)}")
    return dest


def extract(chapter, files):
    """Save exactly one example per verified file. Leave local edits intact."""
    blocks = re.findall(r"^```(python|bash)\n(.*?)^```$", chapter, re.MULTILINE | re.DOTALL)
    for path in files:
        # The tutorial commands use 'sh'. Only the computational examples mention a file.
        matches = [(lang, text) for lang, text in blocks if path.relative_to(ROOT).as_posix() in text]
        if len(matches) != 1:
            raise ValueError(f"Expected one example for {path.name}")
        lang, text = matches[0]
        suffix = ".py" if lang == "python" else ".sh"
        dest = path.with_name("read-" + path.name.partition(".")[0] + suffix)
        if dest.exists():
            if dest.read_text(encoding="utf-8") != text:
                raise ValueError(f"Move the previous example before extracting {dest.name}")
        else:
            with dest.open("x", encoding="utf-8") as out:
                out.write(text)
        print(f"Review {dest.relative_to(ROOT)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--download", action="store_true", help="fetch missing text files from GitHub")
    parser.add_argument("--extract", action="store_true", help="save a copy of each example for review")
    args = parser.parse_args()
    chapter = (ROOT / "docs" / "inventories.md").read_text(encoding="utf-8")
    files = [check_input(name, url, args.download) for name, url in sources(chapter).items()]
    if args.extract:
        extract(chapter, files)


if __name__ == "__main__":
    main()
