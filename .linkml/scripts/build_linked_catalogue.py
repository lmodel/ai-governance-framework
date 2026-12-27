#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml"]
# ///
"""Write the linked form of the catalogue from FINOS's files in this repository.

The linked form is src/ai_governance_framework/data/aigf-<edition>.linked.yaml. It
holds what the catalogue holds, with one change. Each entry of a reference file has
an identifier that holds across the files: the prefix the SSSOM sets bind for the
file, a colon, and the entry's key. A page names those identifiers in one list,
cites, where the catalogue keeps one list of keys for each file, and an entry names
its successor the same way. Like the catalogue, it leaves the entries' titles in
FINOS's files.

Usage::

    python scripts/build_linked_catalogue.py          # write the linked form
    python scripts/build_linked_catalogue.py --check  # exit 1 when it differs
"""

from __future__ import annotations

import argparse
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _script(name: str):
    spec = importlib.util.spec_from_file_location(
        name, Path(__file__).parent / f"{name}.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def entry_id(stem: str, key: str) -> str:
    """The identifier of one entry of one reference file."""
    return f"{_script('build_sssom_mappings').object_prefix(stem)}:{key}"


def linked_path(edition: str) -> Path:
    data = ROOT / "src" / "ai_governance_framework" / "data"
    return data / f"aigf-{edition}.linked.yaml"


def linked_page(page: dict, stems: list[str]) -> dict:
    """A page's record with its lists of keys as one list of identifiers, in the
    order of the reference files."""
    slots = {stem.replace("-", "_") + "_references": stem for stem in stems}
    record = {key: value for key, value in page.items() if key not in slots}
    cites = [
        entry_id(stem, key)
        for slot, stem in slots.items()
        for key in page.get(slot) or []
    ]
    if cites:
        record["cites"] = cites
    return record


def linked(catalogue: dict, references: dict[str, dict]) -> dict:
    """The linked form of a catalogue, given the reference files by stem."""
    stems = list(references)
    result = {}
    for key, value in catalogue.items():
        if key == "reference_indexes":
            result["reference_entries"] = [
                {
                    "entry_id": entry_id(stem, entry_key),
                    "reference_file": stem,
                    "lens": reference["lens"],
                    **(
                        {"successor": entry_id(stem, entry["superseded_by"])}
                        if entry.get("superseded_by")
                        else {}
                    ),
                }
                for stem, reference in references.items()
                for entry_key, entry in reference["entries"].items()
            ]
        elif key in ("risks", "mitigations", "use_cases"):
            result[key] = [linked_page(page, stems) for page in value]
        else:
            result[key] = value
    return result


def render(builder, data: dict) -> str:
    return (
        "# Written by scripts/build_linked_catalogue.py from FINOS's files. Do not edit it.\n"
        + builder.render(data).split("\n", 1)[1]
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--check", action="store_true", help="Exit 1 when the linked form differs"
    )
    args = parser.parse_args(argv)
    builder = _script("build_catalogue")
    catalogue = builder.catalogue(builder.read_yaml(builder.SCHEMA))
    text = render(builder, linked(catalogue, builder.reference_files()))
    path = linked_path(catalogue["version"])
    if args.check:
        if not path.is_file() or path.read_text(encoding="utf-8") != text:
            print(
                f"{path.relative_to(ROOT)} differs from FINOS's files.", file=sys.stderr
            )
            return 1
        print(f"{path.relative_to(ROOT)} matches FINOS's files.")
        return 0
    path.write_text(text, encoding="utf-8")
    print(f"Wrote {path.relative_to(ROOT)}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
