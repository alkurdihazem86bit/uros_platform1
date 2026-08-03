#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List


@dataclass
class ReportItem:
    name: str
    value: Any


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def read_json(path: Path) -> Dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def build_items(data: Dict[str, Any]) -> List[ReportItem]:
    items = []
    for key in sorted(data.keys()):
        items.append(ReportItem(name=key, value=data[key]))
    return items


def render_markdown(title: str, items: List[ReportItem], source: str) -> str:
    lines = [
        f"# {title}",
        "",
        f"- Generated UTC: {utc_now()}",
        f"- Source: {source}",
        "",
        "## Summary",
        "",
    ]
    for item in items:
        lines.append(f"- **{item.name}**: {item.value}")
    lines.extend(["", "## Raw Items", ""])
    for item in items:
        lines.append(f"### {item.name}")
        lines.append("")
        lines.append(f"{item.value}")
        lines.append("")
    return "\n".join(lines)


def render_json(title: str, items: List[ReportItem], source: str) -> Dict[str, Any]:
    return {
        "title": title,
        "generated_utc": utc_now(),
        "source": source,
        "items": [asdict(item) for item in items],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate a controlled Phase 3 report")
    parser.add_argument("--input", required=True, help="Input JSON file")
    parser.add_argument("--output-md", required=True, help="Output Markdown file")
    parser.add_argument("--output-json", required=True, help="Output JSON file")
    parser.add_argument("--title", default="U-ROS Phase 3 Report", help="Report title")
    args = parser.parse_args()

    input_path = Path(args.input)
    output_md = Path(args.output_md)
    output_json = Path(args.output_json)

    data = read_json(input_path)
    items = build_items(data)

    output_md.parent.mkdir(parents=True, exist_ok=True)
    output_json.parent.mkdir(parents=True, exist_ok=True)

    output_md.write_text(render_markdown(args.title, items, str(input_path)), encoding="utf-8")
    output_json.write_text(
        json.dumps(render_json(args.title, items, str(input_path)), ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    print(f"Markdown report written to {output_md}")
    print(f"JSON report written to {output_json}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())