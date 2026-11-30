#!/usr/bin/env python3
"""Reference checker for CV.md character budgets.

Usage:
  python3 scripts/check_cvmd.py --self-test
  python3 scripts/check_cvmd.py examples/early-career.md examples/experienced.md
"""

from __future__ import annotations

import argparse
import calendar
import re
import sys
from dataclasses import dataclass
from datetime import date, datetime, timezone
from pathlib import Path

DECLARATION_RE = re.compile(
    r"^<!-- cv-md: "
    r"version=(?P<version>\d+\.\d+\.\d+); "
    r"spec=(?P<spec>[^;]+); "
    r"start=(?P<start>\d{4}-\d{2}-\d{2}); "
    r"asof=(?P<asof>\d{4}-\d{2}-\d{2}); "
    r"budget=(?P<budget>\d+); "
    r"used=(?P<used>\d+); "
    r"unit=chars -->$"
)
H2_RE = re.compile(r"^## (?!#)(.+)$")
H3_RE = re.compile(r"^### (?!#)")
FIELD_RE = re.compile(r"^\*\*[^*]+:\*\*")

SECTION_SUMMARY = "Professional Summary"
SECTION_EXPERIENCE = "Professional Experience"
SECTION_PROJECTS = "Independent Projects"


@dataclass
class Problem:
    severity: str
    message: str


def anniversary(start: date, year: int) -> date:
    """Anniversary of start in year. 29 February falls on 28 February in a non-leap year."""
    try:
        return start.replace(year=year)
    except ValueError:
        return date(year, 2, 28)


def career_years(start: date, asof: date) -> int:
    """Career duration in years, rounding any partial year up."""
    if asof < start:
        raise ValueError("start is later than asof")
    year_delta = asof.year - start.year
    completed = year_delta if asof >= anniversary(start, asof.year) else year_delta - 1
    if asof == anniversary(start, start.year + completed):
        return completed
    return completed + 1


def character_budget(years: int) -> int:
    return min(80000, 8000 + 2000 * years)


def split_declaration(text: str) -> tuple[str, str]:
    """Return (measured body, declaration line).

    Strips a BOM, normalizes newlines to LF, and drops the declaration,
    the line break before it, and one trailing line break.
    """
    if text.startswith("\ufeff"):
        text = text[1:]
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    if text.endswith("\n"):
        text = text[:-1]
    if "\n" not in text:
        raise ValueError("document has no conformance declaration on its own final line")
    body, declaration = text.rsplit("\n", 1)
    return body, declaration


def parse_declaration(line: str) -> dict[str, str]:
    match = DECLARATION_RE.match(line)
    if match is None:
        raise ValueError("final line is not a valid character budget declaration")
    return match.groupdict()


def section_bodies(body: str) -> list[tuple[str, str]]:
    """Level-2 ATX sections as (title, body). The body excludes the heading line."""
    sections: list[tuple[str, str]] = []
    title: str | None = None
    lines: list[str] = []
    for line in body.split("\n"):
        heading = H2_RE.match(line)
        if heading:
            if title is not None:
                sections.append((title, "\n".join(lines)))
            title = heading.group(1).strip()
            lines = []
        elif title is not None:
            lines.append(line)
    if title is not None:
        sections.append((title, "\n".join(lines)))
    return sections


def atx_items(section_body: str) -> list[str]:
    """Level-3 items inside a section body.

    An item starts at its heading line and stops before the line break that
    introduces the next level-2 or level-3 heading. Section bodies passed here
    contain no level-2 headings, so the next item heading is the boundary.
    """
    lines = section_body.split("\n")
    starts = [index for index, line in enumerate(lines) if H3_RE.match(line)]
    items: list[str] = []
    for position, start in enumerate(starts):
        end = starts[position + 1] if position + 1 < len(starts) else len(lines)
        items.append("\n".join(lines[start:end]))
    return items


def item_fields(item: str) -> list[str]:
    """Fields inside an experience item.

    A field is a line beginning with `**Label:**`. Separating blank lines
    between fields belong to neither field.
    """
    lines = item.split("\n")
    starts = [index for index, line in enumerate(lines) if FIELD_RE.match(line)]
    fields: list[str] = []
    for position, start in enumerate(starts):
        end = starts[position + 1] if position + 1 < len(starts) else len(lines)
        block = lines[start:end]
        while block and block[-1] == "":
            block.pop()
        fields.append("\n".join(block))
    return fields


def _parse_date(value: str, label: str) -> date:
    try:
        return date.fromisoformat(value)
    except ValueError as error:
        raise ValueError(f"{label} is not a real calendar date") from error


def check_document(text: str, today: date | None = None) -> tuple[list[Problem], dict[str, str]]:
    """Check one document. Returns problems and the parsed declaration fields."""
    problems: list[Problem] = []
    if today is None:
        today = datetime.now(timezone.utc).date()

    try:
        body, declaration = split_declaration(text)
    except ValueError as error:
        return [Problem("error", str(error))], {}

    if "TBD" in declaration or "YYYY-MM-DD" in declaration:
        return [
            Problem(
                "error",
                "declaration uses placeholders; this file is not a conforming CV.md document",
            )
        ], {}

    try:
        fields = parse_declaration(declaration)
    except ValueError as error:
        return [Problem("error", str(error))], {}

    version = fields["version"]
    if f"/v{version}/" not in fields["spec"]:
        problems.append(
            Problem(
                "error",
                f"spec URL does not identify git tag v{version}",
            )
        )
    if not fields["spec"].startswith("https://raw.githubusercontent.com/"):
        problems.append(
            Problem(
                "warning",
                "spec URL is not a raw Markdown link; a raw URL is preferred",
            )
        )

    try:
        start = _parse_date(fields["start"], "start")
        asof = _parse_date(fields["asof"], "asof")
    except ValueError as error:
        problems.append(Problem("error", str(error)))
        return problems, fields

    if start > asof:
        problems.append(Problem("error", "start is later than asof"))
    elif asof > today:
        problems.append(
            Problem(
                "error",
                f"asof {asof.isoformat()} is later than the UTC date {today.isoformat()}",
            )
        )
    else:
        years = career_years(start, asof)
        expected_budget = character_budget(years)
        declared_budget = int(fields["budget"])
        declared_used = int(fields["used"])
        measured = len(body)
        if declared_budget != expected_budget:
            problems.append(
                Problem(
                    "error",
                    f"declared budget {declared_budget} does not match calculated budget {expected_budget} for {years} years",
                )
            )
        if declared_used != measured:
            problems.append(
                Problem(
                    "error",
                    f"measured {measured} characters; declaration says used={declared_used}",
                )
            )
        if declared_used > declared_budget:
            problems.append(
                Problem(
                    "error",
                    f"used {declared_used} exceeds budget {declared_budget}",
                )
            )

    for title, section in section_bodies(body):
        if title == SECTION_SUMMARY:
            count = len(section)
            if count > 1200:
                problems.append(
                    Problem(
                        "warning",
                        f"professional summary is {count} characters; recommended maximum is 1200",
                    )
                )
        elif title == SECTION_EXPERIENCE:
            items = atx_items(section)
            if len(items) > 20:
                problems.append(
                    Problem("error", f"{len(items)} experience items; maximum is 20")
                )
            for item in items:
                heading = item.split("\n", 1)[0]
                if len(item) > 3200:
                    problems.append(
                        Problem(
                            "error",
                            f"experience item is {len(item)} characters; maximum is 3200 ({heading})",
                        )
                    )
                labels = item_fields(item)
                if len(labels) > 10:
                    problems.append(
                        Problem(
                            "error",
                            f"experience item has {len(labels)} fields; maximum is 10 ({heading})",
                        )
                    )
                for field in labels:
                    if len(field) > 800:
                        label = field.split("\n", 1)[0]
                        problems.append(
                            Problem(
                                "error",
                                f"experience field is {len(field)} characters; maximum is 800 ({label})",
                            )
                        )
        elif title == SECTION_PROJECTS:
            for project in atx_items(section):
                if len(project) > 1600:
                    heading = project.split("\n", 1)[0]
                    problems.append(
                        Problem(
                            "warning",
                            f"independent project is {len(project)} characters; recommended maximum is 1600 ({heading})",
                        )
                    )

    return problems, fields


def _sample_document(used: int, **overrides: str) -> str:
    values = {
        "version": "0.1.1",
        "spec": "https://raw.githubusercontent.com/luismyth/cv-md/v0.1.1/SPEC.md",
        "start": "2026-01-01",
        "asof": "2026-01-01",
        "budget": "8000",
        "used": str(used),
        "unit": "chars",
    }
    values.update(overrides)
    declaration = (
        "<!-- cv-md: "
        f"version={values['version']}; "
        f"spec={values['spec']}; "
        f"start={values['start']}; "
        f"asof={values['asof']}; "
        f"budget={values['budget']}; "
        f"used={values['used']}; "
        "unit=chars -->"
    )
    body = "# A Person\n\n## Professional Summary\n\nShort summary."
    return f"{body}\n{declaration}\n"


def self_test() -> int:
    failures: list[str] = []

    def expect(condition: bool, message: str) -> None:
        if not condition:
            failures.append(message)

    cases = [
        (date(2026, 1, 1), date(2026, 1, 1), 0),
        (date(2026, 1, 1), date(2026, 1, 2), 1),
        (date(2021, 1, 1), date(2026, 1, 1), 5),
        (date(2021, 1, 1), date(2026, 1, 2), 6),
        (date(2003, 9, 1), date(2026, 11, 30), 24),
        (date(2024, 9, 1), date(2026, 11, 30), 3),
        (date(2024, 2, 29), date(2025, 2, 28), 1),
        (date(2024, 2, 29), date(2025, 2, 27), 1),
        (date(2024, 2, 29), date(2028, 2, 29), 4),
        (date(2024, 2, 29), date(2028, 3, 1), 5),
    ]
    for start, asof, years in cases:
        got = career_years(start, asof)
        expect(got == years, f"years({start}, {asof}) = {got}, expected {years}")
        expect(calendar.isleap(2024) and not calendar.isleap(2025), "leap-year fixture is wrong")

    expect(character_budget(0) == 8000, "budget for 0 years")
    expect(character_budget(24) == 56000, "budget for 24 years")
    expect(character_budget(3) == 14000, "budget for 3 years")
    expect(character_budget(40) == 80000, "budget cap")

    try:
        career_years(date(2026, 1, 2), date(2026, 1, 1))
        expect(False, "start after asof should fail")
    except ValueError:
        pass

    body = "# A Person\n\n## Professional Summary\n\nShort summary."
    text = _sample_document(len(body))
    problems, _fields = check_document(text, today=date(2026, 11, 30))
    expect(not any(item.severity == "error" for item in problems), f"sample document errors: {problems}")

    bom = "\ufeff" + text.replace("\n", "\r\n")
    problems, _fields = check_document(bom, today=date(2026, 11, 30))
    expect(not any(item.severity == "error" for item in problems), f"BOM/CRLF errors: {problems}")

    problems, _fields = check_document(
        _sample_document(len(body), budget="1"),
        today=date(2026, 11, 30),
    )
    expect(any("calculated budget" in item.message for item in problems), "budget mismatch not reported")

    problems, _fields = check_document(
        _sample_document(0),
        today=date(2026, 11, 30),
    )
    expect(any("measured" in item.message for item in problems), "used mismatch not reported")

    problems, _fields = check_document(
        _sample_document(len(body), asof="2026-12-01"),
        today=date(2026, 11, 30),
    )
    expect(any("later than the UTC date" in item.message for item in problems), "future asof not reported")

    long_field = "**Scope:** " + ("x" * 800)
    document = "# A Person\n\n## Professional Experience\n\n### Role\n\n" + long_field
    declaration = (
        "<!-- cv-md: version=0.1.1; "
        "spec=https://raw.githubusercontent.com/luismyth/cv-md/v0.1.1/SPEC.md; "
        "start=2026-01-01; asof=2026-01-01; budget=8000; used="
        + str(len(document))
        + "; unit=chars -->\n"
    )
    problems, _fields = check_document(document + "\n" + declaration, today=date(2026, 11, 30))
    expect(
        any("experience field" in item.message for item in problems),
        f"over-long field not reported: {problems}",
    )

    if failures:
        for message in failures:
            print(f"self-test failed: {message}", file=sys.stderr)
        return 1
    print("self-test: ok")
    return 0


def check_path(path: Path, today: date) -> int:
    text = path.read_text(encoding="utf-8")
    problems, fields = check_document(text, today=today)
    errors = [item for item in problems if item.severity == "error"]
    warnings = [item for item in problems if item.severity == "warning"]
    for item in problems:
        print(f"{path}: {item.severity}: {item.message}", file=sys.stderr if item.severity == "error" else sys.stdout)
    if errors:
        return 1
    if fields:
        print(
            f"{path}: ok (years budget {fields['budget']}, used {fields['used']})"
        )
    else:
        print(f"{path}: ok")
    if warnings:
        return 0
    return 0


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Check CV.md character-budget conformance.")
    parser.add_argument("paths", nargs="*", type=Path, help="CV.md files to check")
    parser.add_argument("--self-test", action="store_true", help="Run the built-in algorithm tests")
    args = parser.parse_args(argv)

    status = 0
    if args.self_test:
        status = self_test()
    if not args.paths and not args.self_test:
        parser.error("provide at least one file, or pass --self-test")

    today = datetime.now(timezone.utc).date()
    for path in args.paths:
        if check_path(path, today) != 0:
            status = 1
    return status


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
