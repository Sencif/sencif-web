#!/usr/bin/env python3
"""Validate document structure and requirement identifiers, using only stdlib."""

import argparse
from collections import Counter
from pathlib import Path
import re
import sys


def headings(text):
    """Return ATX headings outside fenced code blocks, with line indexes."""
    result = []
    fence = None
    for index, line in enumerate(text.splitlines()):
        marker = re.match(r"^\s{0,3}(`{3,}|~{3,})(.*)$", line)
        if marker:
            token, rest = marker.groups()
            if fence is None:
                fence = token
            elif token[0] == fence[0] and len(token) >= len(fence) and not rest.strip():
                fence = None
            continue
        match = re.match(r"^(#{1,6})\s+(.+?)\s*#*\s*$", line)
        if match and fence is None:
            result.append((len(match[1]), match[2], index))
    return result


def section_id(text):
    match = re.fullmatch(r"([1-9][0-9]*)\.\s+(\S.*)", text)
    return int(match[1]) if match else None


def numbered_outline(sections):
    return [section_id(text) for text in sections] == list(range(1, 9))


def validate(document, template, draft):
    outline = headings(document)
    expected = headings(template)
    errors = []
    expected_sections = [text for depth, text, _ in expected if depth == 2]
    titles = [text for depth, text, _ in outline if depth == 1]
    model_titles = [text for depth, text, _ in expected if depth == 1]
    if len(model_titles) != 1 or not numbered_outline(expected_sections):
        errors.append('The template must have one level 1 title and eight sections numbered 1 to 8.')
    if len(titles) != 1 or not outline or outline[0][0] != 1:
        errors.append('The document must start with exactly one level 1 title.')
    elif model_titles and re.fullmatch(r"\[.+\] — \S.*", model_titles[0]) and not re.fullmatch(r"\[\S[^\]\n]*\] — \S.*", titles[0]):
        errors.append('The title must have the format [project name] — descriptive title.')

    sections = [(text, line) for depth, text, line in outline if depth == 2]
    if not numbered_outline([text for text, _ in sections]):
        errors.append('The document must have eight level 2 sections numbered 1 to 8 in order.')
    lines = document.splitlines()
    for position, (title, start) in enumerate(sections):
        end = sections[position + 1][1] if position + 1 < len(sections) else len(lines)
        if not "\n".join(lines[start + 1:end]).strip():
            errors.append(f"Empty section: {title}.")

    identifiers = []
    section = None
    for position, (depth, text, line) in enumerate(outline):
        if depth == 2:
            section = text
        if not re.match(r"REQ(?:[-\s]|$)", text, re.IGNORECASE):
            continue
        match = re.fullmatch(r"REQ-([0-9]{3,}) — (\S.*)", text)
        if depth != 3 or not match or int(match[1]) == 0:
            errors.append(f"Invalid requirement heading on line {line + 1}.")
            continue
        identifier = f"REQ-{int(match[1]):03d}"
        identifiers.append(identifier)
        if section_id(section or "") != 2:
            errors.append(f"{identifier} is outside the Functional requirements section.")
        end = outline[position + 1][2] if position + 1 < len(outline) else len(lines)
        if not "\n".join(lines[line + 1:end]).strip():
            errors.append(f"{identifier} has no description.")
    for identifier, count in Counter(identifiers).items():
        if count > 1:
            errors.append(f"Duplicate identifier: {identifier}.")
    if not identifiers and not draft:
        errors.append("The complete definition must include at least one functional requirement.")
    if re.search(r"\{\{[^{}]+\}\}", document):
        errors.append("Unreplaced template placeholders remain.")
    # PENDING is the stable marker; older markers remain supported for existing drafts.
    pending = re.findall(r"\[(?:PENDING|Pending definition|To be confirmed|Pendiente de definir|Por confirmar):[^\]]+\]", document, re.IGNORECASE)
    if pending and not draft:
        errors.append(f"There are {len(pending)} pending decisions; use --draft for a draft.")
    return errors, len(identifiers), len(pending)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("document", type=Path)
    parser.add_argument("--template", type=Path, default=Path(__file__).resolve().parents[1] / "assets" / "project-definition.md")
    parser.add_argument("--draft", action="store_true")
    args = parser.parse_args()
    try:
        errors, requirements, pending = validate(args.document.read_text(encoding="utf-8-sig"), args.template.read_text(encoding="utf-8-sig"), args.draft)
    except (OSError, UnicodeError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2
    for error in errors:
        print(f"ERROR: {error}", file=sys.stderr)
    if errors:
        return 1
    print(f"OK: valid structure; {requirements} requirements; {pending} pending decisions. Semantic content is not validated.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
