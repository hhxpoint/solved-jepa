#!/usr/bin/env python3
"""Fetch the newest JEPA-related papers from arXiv and write a Markdown snapshot."""

import argparse
import datetime as dt
import re
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

API = "https://export.arxiv.org/api/query"
NS = {"a": "http://www.w3.org/2005/Atom"}


def fetch(query: str, max_results: int) -> bytes:
    params = urllib.parse.urlencode(
        {
            "search_query": query,
            "sortBy": "submittedDate",
            "sortOrder": "descending",
            "max_results": max_results,
        }
    )
    req = urllib.request.Request(
        f"{API}?{params}", headers={"User-Agent": "solved-jepa-tracker/1.0"}
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.read()


def parse(xml_bytes: bytes):
    root = ET.fromstring(xml_bytes)
    rows = []
    for entry in root.findall("a:entry", NS):
        raw_id = entry.find("a:id", NS).text.split("/abs/")[-1]
        paper_id = re.sub(r"v\d+$", "", raw_id)
        title = " ".join(entry.find("a:title", NS).text.split())
        published = entry.find("a:published", NS).text[:10]
        authors = [a.find("a:name", NS).text for a in entry.findall("a:author", NS)]
        rows.append((paper_id, raw_id, published, title, authors))
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--query", default="all:JEPA")
    parser.add_argument("--max", type=int, default=30)
    parser.add_argument("--out", default="docs/latest-arxiv.md")
    args = parser.parse_args()

    rows = parse(fetch(args.query, args.max))
    now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines = [
        "# 最新 JEPA 相关 arXiv 论文",
        "",
        f"> 自动生成：{now} · 查询 `{args.query}` · 按提交时间倒序，共 {len(rows)} 篇。",
        "> 重新生成：`python scripts/fetch_latest_jepa.py`",
        "",
        "| 提交日期 | arXiv | 标题 | 作者 |",
        "| --- | --- | --- | --- |",
    ]
    for paper_id, raw_id, published, title, authors in rows:
        author_text = ", ".join(authors[:3]) + (" et al." if len(authors) > 3 else "")
        title_cell = title.replace("|", "\\|")
        lines.append(
            f"| {published} | [{paper_id}](https://arxiv.org/abs/{raw_id}) | {title_cell} | {author_text} |"
        )
    lines.append("")
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {len(rows)} papers to {out}")


if __name__ == "__main__":
    main()
