#!/usr/bin/env python3
"""
Matlas.ai mathematical semantic search client.

Usage:
    python search.py "natural language query" [--num_results N] [--format json|markdown]
    python search.py --health

Examples:
    python search.py "fixed point theorem in Banach spaces" --num_results 5
    python search.py "Riemann hypothesis proof attempts" --format markdown
    python search.py --health
"""

import argparse
import json
import sys
import urllib.request
import urllib.error
from typing import Optional

BASE_URL = "https://matlas.ai"


def health_check() -> dict:
    """Check API health status."""
    req = urllib.request.Request(
        f"{BASE_URL}/api/health",
        method="GET",
        headers={"Accept": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=10) as resp:
        return json.loads(resp.read().decode("utf-8"))


def search(query: str, num_results: int = 10) -> list[dict]:
    """
    Search mathematical statements via Matlas.ai API.

    Args:
        query: Natural language search query (e.g., "fixed point theorem in Banach spaces")
        num_results: Number of results to return (default: 10)

    Returns:
        List of search result dictionaries with keys:
        - type: Source type ("book" or "paper")
        - entity_name: Book title or paper identifier
        - doi: DOI of the source
        - title: Title of the paper/book
        - authors: Author names
        - journal: Journal name (for papers)
        - year: Publication year
        - statement: The mathematical statement text
        - candidate_id: Internal identifier for the statement
    """
    payload = json.dumps({"query": query, "num_results": num_results}).encode("utf-8")
    req = urllib.request.Request(
        f"{BASE_URL}/api/search",
        data=payload,
        method="POST",
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8"))


def format_markdown(results: list[dict], query: str) -> str:
    """Format search results as Markdown."""
    lines = [
        f"# Matlas Search Results",
        f"",
        f"**Query:** {query}",
        f"**Results:** {len(results)}",
        f"",
        "---",
        f"",
    ]
    for i, r in enumerate(results, 1):
        source_type = r.get("type", "unknown")
        title = r.get("title", "Untitled")
        authors = r.get("authors", "Unknown")
        year = r.get("year", "n.d.")
        journal = r.get("journal", "")
        doi = r.get("doi", "")
        statement = r.get("statement", "")
        entity = r.get("entity_name", "")

        lines.append(f"## Result {i}: {title}")
        lines.append(f"")
        lines.append(f"- **Type:** {source_type}")
        lines.append(f"- **Authors:** {authors}")
        lines.append(f"- **Year:** {year}")
        if journal:
            lines.append(f"- **Journal:** {journal}")
        if entity:
            lines.append(f"- **Source:** {entity}")
        if doi:
            lines.append(f"- **DOI:** {doi}")
        lines.append(f"")
        if statement:
            lines.append(f"### Statement")
            lines.append(f"")
            lines.append(f"> {statement}")
            lines.append(f"")
        lines.append("---")
        lines.append(f"")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="Search mathematical statements via Matlas.ai",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s "fixed point theorem" --num_results 5
  %(prog)s "Riemann hypothesis" --format markdown
  %(prog)s --health
        """,
    )
    parser.add_argument("query", nargs="?", help="Natural language search query")
    parser.add_argument(
        "--num_results", type=int, default=10, help="Number of results (default: 10, min: 10)"
    )
    parser.add_argument(
        "--format", choices=["json", "markdown"], default="json", help="Output format"
    )
    parser.add_argument(
        "--health", action="store_true", help="Check API health status"
    )
    args = parser.parse_args()

    if args.health:
        try:
            result = health_check()
            print(json.dumps(result, indent=2, ensure_ascii=False))
            sys.exit(0)
        except urllib.error.URLError as e:
            print(f"Health check failed: {e}", file=sys.stderr)
            sys.exit(1)

    if not args.query:
        parser.error("Query is required (unless using --health)")

    if args.num_results < 10:
        parser.error("num_results must be at least 10")

    try:
        results = search(args.query, num_results=args.num_results)
    except urllib.error.HTTPError as e:
        print(f"API error: {e.code} {e.reason}", file=sys.stderr)
        try:
            body = json.loads(e.read().decode("utf-8"))
            print(json.dumps(body, indent=2, ensure_ascii=False), file=sys.stderr)
        except Exception:
            pass
        sys.exit(1)
    except urllib.error.URLError as e:
        print(f"Connection error: {e.reason}", file=sys.stderr)
        sys.exit(1)

    if args.format == "markdown":
        print(format_markdown(results, args.query))
    else:
        print(json.dumps(results, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
