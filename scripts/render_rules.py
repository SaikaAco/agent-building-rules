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


def render(text):
    headings = re.findall(r"^## BR-(\d+) · ", text, re.MULTILINE)
    if headings != [f"{number:02d}" for number in range(1, 10)]:
        raise ValueError("expected annotated BR-01 through BR-09 in order")
    approval = re.compile(
        r"^\*\*Approved by (.+?) · [\d-]+ · Active for projects covered by BR-01\.\*\*\n\n",
        re.MULTILINE,
    )
    owners = approval.findall(text)
    if len(owners) != 8 or len(set(owners)) != 1:
        raise ValueError("unexpected approval annotations")
    owner = owners[0]
    text = approval.sub("", text)
    text = text.replace("# Project building rules\n\n", INTRO + "\n\n", 1)
    text = re.sub(r"^\*\*Scope · [\d-]+ · ", "**", text, flags=re.MULTILINE)
    text = re.sub(r"^## (BR-\d+) · ", r"## \1: ", text, flags=re.MULTILINE)
    text = text.replace(" & ", " and ")
    text = re.sub(r" \([ABCD]\d+\)(?=\.\*\*|$)", "", text, flags=re.MULTILINE)
    text = text.replace("Wayfinder combo (optional)", "Specification-based planning (optional)")
    text = text.replace("the local Wayfinder material, approved specification", "the approved specification")
    text = text.replace("Cursor owns the UI", "the frontend developer owns the UI")
    text = text.replace(" · Cursor · ", " · Frontend developer · ")
    text = text.replace(f"Ask {owner} before", "Ask the project owner before")
    text = text.replace(f"{owner} decides", "The project owner decides")
    text = text.replace(f"for {owner}'s decision", "for the project owner’s decision")
    if not text.startswith(INTRO) or owner in text or "**Scope ·" in text:
        raise ValueError("unrecognized source format or unresolved annotation")
    return (text.rstrip("\n") + "\n").encode("utf-8")


def main():
    parser = argparse.ArgumentParser(description="Render the public edition from reviewed annotated rules.")
    parser.add_argument("source", type=Path)
    parser.add_argument("--check", action="store_true", help="compare with the public edition instead of printing")
    args = parser.parse_args()
    try:
        result = render(args.source.read_text(encoding="utf-8"))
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
