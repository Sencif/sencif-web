"""Render one documented traceability matrix as Markdown, CSV and PDF."""

import argparse
import csv
import io
import hashlib
import json
import os
import re
from itertools import groupby
from pathlib import Path, PurePosixPath
from urllib.parse import quote
from xml.sax.saxutils import escape


FIELDS = (
    "requirement_id", "requirement_title", "requirement_text", "requirement_source",
    "iteration", "intention", "use_case_id", "use_case_title", "task_id", "task_title",
    "task_status", "implementation", "verification_status", "verification", "notes", "sources",
)
REQUIREMENT_FIELDS = FIELDS[:4]
ROUTE_FIELDS = ("iteration", "intention", "use_case_id", "task_id")
DETAIL_FIELDS = ("iteration", "intention", "use_case_id", "use_case_title", "task_status",
                 "implementation", "verification_status", "verification", "notes")
LABEL_KEYS = ("title", "filename", "project", "scope", "requirements", "rows",
              "no_task", "no_trace", "empty", "page")


def report_labels(model):
    return model["labels"]


def field_labels(model):
    return model["field_labels"]


def validate_labels(data, key, expected):
    labels = data.get(key)
    if not isinstance(labels, dict) or set(labels) != set(expected):
        raise ValueError('Invalid or incomplete label map: ' + key)
    if any(not isinstance(value, str) or not value.strip() or any(ord(char) < 32 for char in value)
           for value in labels.values()):
        raise ValueError('Labels must be nonempty, single-line text: ' + key)
    # Return labels in schema order, regardless of JSON key order.
    return {name: labels[name].strip() for name in expected}


def load_model(path):
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(data, dict) or not isinstance(data.get("rows"), list):
        raise ValueError("The model must contain a rows list.")
    for field in ("project", "scope"):
        if not isinstance(data.get(field), str) or not data[field].strip():
            raise ValueError(f"The {field} field must contain text.")

    data["labels"] = validate_labels(data, "labels", LABEL_KEYS)
    data["field_labels"] = validate_labels(data, "field_labels", FIELDS)
    filename = data["labels"]["filename"]
    if not re.fullmatch(r"[\w-]+", filename) or filename.startswith("-") or re.fullmatch(
            r"(?:CON|PRN|AUX|NUL|COM[1-9]|LPT[1-9])", filename, re.IGNORECASE):
        raise ValueError('Invalid report filename stem.')

    routes = set()
    requirements = {}
    rows = []
    for index, raw in enumerate(data["rows"], 1):
        if not isinstance(raw, dict) or raw.keys() - set(FIELDS):
            raise ValueError(f"Row {index}: unknown fields or invalid format.")
        row = {key: raw.get(key, "") for key in FIELDS if key != "sources"}
        if any(not isinstance(value, str) for value in row.values()):
            raise ValueError(f"Row {index}: expected text in the matrix fields.")
        row = {key: value.strip() for key, value in row.items()}
        sources = raw.get("sources", [])
        if not isinstance(sources, list) or not all(isinstance(value, str) for value in sources):
            raise ValueError(f"Row {index}: sources must contain a list of paths.")
        row["sources"] = list(dict.fromkeys(source.strip() for source in sources if source.strip()))
        requirement_id = row["requirement_id"]
        if not requirement_id or not row["requirement_source"]:
            raise ValueError(f"Row {index}: the requirement ID or source is missing.")

        card = tuple(row[key] for key in REQUIREMENT_FIELDS)
        if requirements.setdefault(requirement_id, card) != card:
            raise ValueError(f"Row {index}: inconsistent record for {requirement_id}.")
        route = (requirement_id, *(row[key] for key in ROUTE_FIELDS))
        if route in routes:
            raise ValueError(f"Row {index}: duplicate relationship for {requirement_id}.")
        routes.add(route)

        for source in [row["requirement_source"], *row["sources"]]:
            name = source.partition("#")[0]
            relative = PurePosixPath(name)
            if not relative.parts or relative.is_absolute() or ".." in relative.parts:
                raise ValueError(f"Row {index}: path outside the project: {source}")
            if "\\" in name or ":" in name or any(ord(char) < 32 for char in name):
                raise ValueError(f"Row {index}: invalid POSIX path: {source}")
        rows.append(row)

    data["rows"] = sorted(rows, key=lambda row: (row["requirement_id"], *(row[key] for key in ROUTE_FIELDS)))
    return data


def report_groups(model):
    return groupby(model["rows"], key=lambda row: row["requirement_id"])


def requirement_heading(row):
    return " · ".join(filter(None, (row["requirement_id"], row["requirement_title"])))


def route_heading(row, model):
    task = " · ".join(filter(None, (row["task_id"], row["task_title"])))
    if task:
        return task
    if any(row[key] for key in ROUTE_FIELDS[:-1]):
        return report_labels(model)["no_task"]
    return report_labels(model)["no_trace"]


def report_summary(model):
    count = len({row["requirement_id"] for row in model["rows"]})
    labels = report_labels(model)
    return f"{labels['requirements']}: {count} · {labels['rows']}: {len(model['rows'])}"


def row_details(row, model):
    for key in DETAIL_FIELDS:
        if row[key]:
            yield field_labels(model)[key], row[key]


def csv_safe(value):
    # Force spreadsheet programs to treat formula-like values as text.
    if value.lstrip().startswith(("=", "+", "-", "@")) or value.startswith(("\t", "\r", "\n")):
        return "'" + value
    return value


def render_csv(model):
    stream = io.StringIO(newline="")
    writer = csv.writer(stream)
    writer.writerow([csv_safe(value) for value in (report_labels(model)["project"], report_labels(model)["scope"], *field_labels(model).values())])
    for row in model["rows"]:
        cells = [model["project"], model["scope"], *(row[key] for key in FIELDS if key != "sources")]
        cells.append("\n".join(row["sources"]))
        writer.writerow([csv_safe(value) for value in cells])
    return stream.getvalue().encode("utf-8-sig")


def inline_markdown(value):
    cleaned = " ".join(value.split())
    return re.sub(r"([\\\x60*_\[\]<>~&])", r"\\\1", cleaned)


def markdown_source(source, project_root, output_dir):
    label = inline_markdown(source)
    name, _, fragment = source.partition("#")
    path = project_root / name
    if not path.is_file():
        return label
    try:
        relative = Path(os.path.relpath(path, output_dir)).as_posix()
    except ValueError:
        return label
    link = quote(relative, safe="/")
    if fragment:
        link += "#" + quote(fragment, safe="")
    return f"[{label}]({link})"


def render_markdown(model, project_root, output_dir):
    labels = report_labels(model)
    fields = field_labels(model)
    parts = [
        f"# {inline_markdown(labels['title'])}",
        f"**{inline_markdown(labels['project'])}** · {inline_markdown(model['project'])}",
        f"**{inline_markdown(labels['scope'])}** · {inline_markdown(model['scope'])}",
        inline_markdown(report_summary(model)),
    ]
    if not model["rows"]:
        parts.append(inline_markdown(labels["empty"]))

    for _, group in report_groups(model):
        rows = list(group)
        requirement = rows[0]
        parts.append(f"## {inline_markdown(requirement_heading(requirement))}")
        if requirement["requirement_text"]:
            parts.append(inline_markdown(requirement["requirement_text"]))
        source = markdown_source(requirement["requirement_source"], project_root, output_dir)
        parts.append(f"**{inline_markdown(fields['requirement_source'])}** · {source}")
        for row in rows:
            parts.append(f"### {inline_markdown(route_heading(row, model))}")
            details = [f"- **{inline_markdown(label)}** · {inline_markdown(value)}" for label, value in row_details(row, model)]
            if row["sources"]:
                sources = [markdown_source(path, project_root, output_dir) for path in row["sources"]]
                details.append(f"- **{inline_markdown(fields['sources'])}** · {', '.join(sources)}")
            if details:
                parts.append("\n".join(details))

    return ("\n\n".join(parts) + "\n").encode("utf-8")


def render_pdf(model, font=None, bold_font=None):
    import reportlab
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.platypus import KeepTogether, Paragraph, SimpleDocTemplate

    font_dir = Path(reportlab.__file__).parent / "fonts"
    regular_path = Path(font or font_dir / "Vera.ttf").resolve()
    bold_path = Path(bold_font or font_dir / "VeraBd.ttf").resolve()
    regular_name = "Report-" + hashlib.sha256(str(regular_path).encode()).hexdigest()[:12]
    bold_name = "Report-" + hashlib.sha256(str(bold_path).encode()).hexdigest()[:12] + "-Bold"
    pdfmetrics.registerFont(TTFont(regular_name, str(regular_path)))
    pdfmetrics.registerFont(TTFont(bold_name, str(bold_path)))
    pdfmetrics.registerFontFamily(regular_name, normal=regular_name, bold=bold_name)
    values = [model["project"], model["scope"], *(value for key, value in report_labels(model).items() if key != "filename"),
              *field_labels(model).values(), "0123456789 · ,"]
    for row in model["rows"]:
        values.extend(row[key] for key in FIELDS if key != "sources")
        values.extend(row["sources"])
    characters = {char for value in values for char in value if not char.isspace()}
    for name in (regular_name, bold_name):
        glyphs = pdfmetrics.getFont(name).face.charToGlyph
        missing = sorted(char for char in characters if not glyphs.get(ord(char)))
        if missing:
            raise ValueError('PDF font lacks characters; choose compatible --font and --bold-font or another renderer: ' + " ".join(f"U+{ord(char):04X}" for char in missing[:12]))


    ink = colors.HexColor("#17344A")
    muted = colors.HexColor("#44586B")
    body = ParagraphStyle("Body", fontName=regular_name, fontSize=9.25, leading=14, textColor=ink, spaceAfter=5)
    heading = ParagraphStyle("Requirement", parent=body, fontName=bold_name, fontSize=14, leading=19,
                             spaceBefore=15, spaceAfter=7, keepWithNext=True)
    title = ParagraphStyle("Title", parent=heading, fontSize=22, leading=28, spaceBefore=0, spaceAfter=12)
    route = ParagraphStyle("Route", parent=heading, fontSize=10.5, leading=15, spaceBefore=8, spaceAfter=4)
    detail = ParagraphStyle("Detail", parent=body, leftIndent=12, spaceAfter=4)
    source_style = ParagraphStyle("Source", parent=detail, fontSize=8, leading=12, textColor=muted)
    labels = report_labels(model)
    fields = field_labels(model)
    story = [Paragraph(escape(labels["title"]), title)]

    def paragraph(value, style=body, label=""):
        text = escape(value).replace("\n", "<br/>")
        prefix = f"<b>{escape(label)}</b> · " if label else ""
        return Paragraph(prefix + text, style)

    story.extend([
        paragraph(model["project"], label=labels["project"]),
        paragraph(model["scope"], label=labels["scope"]),
        paragraph(report_summary(model)),
    ])
    if not model["rows"]:
        story.append(paragraph(labels["empty"]))

    for _, group in report_groups(model):
        rows = list(group)
        requirement = rows[0]
        story.append(paragraph(requirement_heading(requirement), heading))
        if requirement["requirement_text"]:
            story.append(paragraph(requirement["requirement_text"]))
        story.append(paragraph(requirement["requirement_source"], source_style, fields["requirement_source"]))
        for row in rows:
            route_parts = [paragraph(route_heading(row, model), route)]
            route_parts.extend(paragraph(value, detail, label) for label, value in row_details(row, model))
            if row["sources"]:
                route_parts.append(paragraph("\n".join(row["sources"]), source_style, fields["sources"]))
            story.append(KeepTogether(route_parts))

    def page_number(canvas, document):
        canvas.setStrokeColor(colors.HexColor("#CCD7DF"))
        canvas.line(document.leftMargin, 38, A4[0] - document.rightMargin, 38)
        canvas.setFillColor(muted)
        canvas.setFont(regular_name, 8)
        canvas.drawRightString(A4[0] - document.rightMargin, 24, f"{labels['page']} {document.page}")

    stream = io.BytesIO()
    document = SimpleDocTemplate(
        stream, pagesize=A4, title=labels["title"], author=model["project"],
        leftMargin=52, rightMargin=52, topMargin=46, bottomMargin=55,
    )
    document.build(story, onFirstPage=page_number, onLaterPages=page_number)
    return stream.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", type=Path)
    parser.add_argument("--project-root", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--formats", nargs="+", choices=("md", "csv", "pdf"), default=("md", "csv", "pdf"))
    parser.add_argument("--font", type=Path, help='Regular TrueType font for PDF')
    parser.add_argument("--bold-font", type=Path, help='Bold TrueType font for PDF')
    args = parser.parse_args()
    root = args.project_root.resolve()
    out = args.out.resolve()
    if not root.is_dir():
        parser.error(f"The project root does not exist: {root}")

    renderers = {
        "md": lambda model: render_markdown(model, root, out),
        "csv": render_csv,
        "pdf": lambda model: render_pdf(model, args.font, args.bold_font),
    }
    try:
        model = load_model(args.model)
        paths = {fmt: out / f"{report_labels(model)['filename']}.{fmt}" for fmt in dict.fromkeys(args.formats)}
        for path in paths.values():
            if path.exists() or path.is_symlink():
                raise FileExistsError(f"The output already exists: {path}")
        outputs = {fmt: renderers[fmt](model) for fmt in paths}
        out.mkdir(parents=True, exist_ok=True)
        for fmt, path in paths.items():
            with path.open("xb") as stream:
                stream.write(outputs[fmt])
            print(path)
    except ModuleNotFoundError as exc:
        if exc.name and exc.name.startswith("reportlab"):
            parser.error("To generate PDF, use an interpreter with ReportLab or select --formats md csv.")
        raise
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
