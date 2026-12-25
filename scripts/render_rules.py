import argparse
import re
import sys
from pathlib import Path


INTRO = (
    "# Agent Building Rules\n\n"
    "The **project owner** is the person or team authorized to approve scope and releases. "
    "The **coordinator** maintains shared records and verifies outcomes. "
    "An **executor** works on one assigned ticket in a fresh context. "
    "One person can coordinate a project and also do the work."
)


def render(text, owner=None):
    headings = re.findall(r"^## BR-(\d+) · ", text, re.MULTILINE)
    if headings != [f"{number:02d}" for number in range(1, 10)]:
        raise ValueError("expected BR-01 through BR-09 in order")
    approval = re.compile(
        r"^(## BR-(\d+) · [^\n]+\n\n)"
        r"\*\*Approved by (.+?) · \d{4}-\d{2}-\d{2} · Active for projects covered by BR-01\.\*\*\n\n",
        re.MULTILINE,
    )
    notices = approval.findall(text)
    if notices:
        if [number for _, number, _ in notices] != headings[1:]:
            raise ValueError("incomplete legacy approval annotations")
        if owner is None:
            owner = notices[0][2]
        if any(name != owner for _, _, name in notices):
            raise ValueError("conflicting source owners")
        text = approval.sub(r"\1", text)
    if re.search(r"^\s*\**Approved by\b|Active for projects covered by BR-01", text, re.MULTILINE | re.IGNORECASE):
        raise ValueError("malformed approval annotation")
    if not owner or owner != owner.strip() or not owner.isprintable():
        raise ValueError("provide the exact source owner with --owner")
    for private, public in (
        (f"Ask {owner} before", "Ask the project owner before"),
        (f". {owner} decides", ". The project owner decides"),
        (f"for {owner}'s decision", "for the project owner’s decision"),
    ):
        if private not in text:
            raise ValueError("missing or inconsistent source owner reference")
        text = text.replace(private, public)
    if owner in text:
        raise ValueError("unresolved source owner")
    text = text.replace("# Project building rules\n\n", INTRO + "\n\n", 1)
    text = re.sub(r"^\*\*Scope · [\d-]+ · ", "**", text, flags=re.MULTILINE)
    text = re.sub(r"^## (BR-\d+) · ", r"## \1: ", text, flags=re.MULTILINE)
    text = text.replace(" & ", " and ")
    text = re.sub(r" \([ABCD]\d+\)(?=\.\*\*|$)", "", text, flags=re.MULTILINE)
    text = text.replace("Wayfinder combo (optional)", "Specification-based planning (optional)")
    text = text.replace("the local Wayfinder material, approved specification", "the approved specification")
    text = text.replace("Cursor owns the UI", "the frontend developer owns the UI")
    text = text.replace(" · Cursor · ", " · Frontend developer · ")
    if not text.startswith(INTRO) or "**Scope ·" in text:
        raise ValueError("unrecognized source format or unresolved annotation")
    return (text.rstrip("\n") + "\n").encode("utf-8")


def main():
    parser = argparse.ArgumentParser(description="Render the public edition from reviewed rules.")
    parser.add_argument("source", type=Path)
    parser.add_argument("--owner", action="append", default=[], metavar="NAME",
                        help="exact owner name in the source; optional for complete legacy annotations")
    parser.add_argument("--check", action="store_true", help="compare with the public edition instead of printing")
    args = parser.parse_args()
    if len(args.owner) > 1:
        parser.error("specify --owner only once")
    try:
        result = render(args.source.read_text(encoding="utf-8"), args.owner[0] if args.owner else None)
        if args.check:
            public = Path(__file__).resolve().parents[1] / "BUILDING_RULES.md"
            if result != public.read_bytes():
                parser.error("public edition differs from the rendered source")
        else:
            sys.stdout.buffer.write(result)
    except (ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
