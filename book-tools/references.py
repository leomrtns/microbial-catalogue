"""Build the offline reference lists in docs/*.md from references.bib.

Use the small UTF-8 BibTeX subset described in AGENTS.md. Report unsupported
entries rather than silently dropping a citation or rendering it incorrectly.
"""

import argparse
from pathlib import Path
import re
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
HEADING = "\n## References\n"
CITATION = re.compile(r"\]\(#ref-([a-z0-9-]+)\)")


def bibliography(path):
    records = {}
    allowed = {"author", "year", "suffix", "title", "note", "journal", "doi", "url", "related"}
    for entry in path.read_text(encoding="utf-8").strip().split("\n\n"):
        header, *lines, end = entry.splitlines()
        match = re.fullmatch(r"@(?:article|misc)\{([a-z0-9-]+),", header)
        if not match or end != "}":
            raise ValueError(f"Invalid entry at {header}")
        key = match[1]
        fields = {}
        for line in lines:
            item = re.fullmatch(r"  (\w+) = \{([^{}]+)\},?", line)
            if not item or item[1] not in allowed or item[1] in fields:
                raise ValueError(f"Invalid field in {key}: {line}")
            fields[item[1]] = item[2]
        if key in records or not {"year", "journal"} <= fields.keys():
            raise ValueError(f"Duplicate key or incomplete reference: {key}")
        if len(fields.keys() & {"doi", "url"}) != 1 or len(fields.keys() & {"note", "title"}) != 1:
            raise ValueError(f"Supply one title or descriptive note and one DOI or URL for {key}")
        records[key] = fields
    return records


def reference(key, fields):
    names = fields.get("author", "").split(" and ")
    if names[-1] == "others":
        author = ", ".join(names[:-1]) + " et al."
    elif len(names) > 1:
        author = ", ".join(names[:-1]) + " and " + names[-1]
    else:
        author = names[0]
    # Brackets mark a subject description where the verbatim title is unavailable.
    title = fields["title"] if "title" in fields else f'[{fields["note"]}]'
    year = fields["year"] + fields.get("suffix", "")
    work = f"{author} ({year}). {title}" if author else f"{title} ({year})"
    if "doi" in fields:
        doi = fields["doi"]
        link = f"[doi:{doi}](https://doi.org/{quote(doi)})"
    else:
        link = f'[Source]({fields["url"]})'
    if "related" in fields:
        link += f' · [Study notes]({fields["related"]})'
    return f'<a id="ref-{key}"></a>{work}. *{fields["journal"]}*. {link}'


def build(path, records):
    old = path.read_text(encoding="utf-8")
    body, _, generated = old.partition(HEADING)
    # Never overwrite prose accidentally added beneath a reference list.
    if any(line and not line.startswith('<a id="ref-') for line in generated.splitlines()):
        raise ValueError(f"Unexpected content under References in {path.name}")
    body = body.rstrip()
    keys = set(CITATION.findall(body))
    if not keys:
        raise ValueError(f"{path.name} has no citations")
    if missing := keys - records.keys():
        raise ValueError(f"Unknown citations in {path.name}: {sorted(missing)}")
    # DataCite links for the Zenodo, Figshare, Edinburgh and CNGB deposits are intentional.
    paper = (r'https?://(?:www\.)?(?:biorxiv\.org|pubmed\.ncbi|pmc\.ncbi|academic\.oup|'
             r'doi\.org/(?!10\.(?:5281|6084|7488|26036)/))|\.pdf\)')
    if re.search(paper, body, re.IGNORECASE):
        raise ValueError(f"Check for an external paper link in {path.name}")
    refs = [reference(key, records[key]) for key in sorted(keys)]
    return old, body + HEADING + "\n\n".join(refs) + "\n", keys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail on stale references without writing files")
    args = parser.parse_args()
    records = bibliography(Path(__file__).with_name("references.bib"))
    cited = set()
    pending = {}
    for path in sorted((ROOT / "docs").glob("*.md")):
        if path.name in {"README.md", "_sidebar.md"}:
            continue
        old, new, keys = build(path, records)
        cited.update(keys)
        if old != new:
            pending[path] = new
    if pending and args.check:
        raise SystemExit("Rebuild references in " + ", ".join(p.name for p in pending))
    for path, new in pending.items():
        path.write_text(new, encoding="utf-8")
    print(f"{len(cited)} works cited. Updated {len(pending)} chapters.")


if __name__ == "__main__":
    main()
