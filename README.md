# Matlas Search Skill

A skill for performing semantic search on mathematical literature via [matlas.ai](https://matlas.ai).

## Overview

This skill enables searching across 8.07 million mathematical statements extracted from 435K peer-reviewed papers and 1.9K textbooks spanning 1826 to 2025. Matlas is a semantic search engine — queries can be expressed in natural language without requiring exact mathematical notation.

## When to Use

- Finding theorems, lemmas, propositions, or definitions
- Verifying whether a mathematical result already exists
- Discovering related work in a mathematical area
- Identifying the historical origin of a theorem
- Grounding mathematical reasoning in published literature

## Quick Start

### Search

```bash
# Markdown output
python scripts/search.py "fixed point theorem in Banach spaces" --num_results 10 --format markdown

# JSON output
python scripts/search.py "spectral theorem for self-adjoint operators" --num_results 10 --format json
```

### Direct API Usage

```python
import json, urllib.request

payload = json.dumps({
    "query": "fixed point theorem in Banach spaces",
    "num_results": 10
}).encode("utf-8")

req = urllib.request.Request(
    "https://matlas.ai/api/search",
    data=payload,
    method="POST",
    headers={"Content-Type": "application/json"}
)

with urllib.request.urlopen(req) as resp:
    results = json.loads(resp.read().decode("utf-8"))
```

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/search` | POST | Semantic search for mathematical statements |
| `/api/feedback` | POST | Submit relevance feedback for results |
| `/api/health` | GET | Service health check |

**Authentication:** None required.

### Search Request

```json
{
  "query": "string",
  "num_results": 10
}
```

- `query` (required): Natural language search query
- `num_results` (optional, default 10, minimum 10): Number of results to return

### Search Result

Each result contains:

| Field | Description |
|-------|-------------|
| `type` | `"book"` or `"paper"` |
| `entity_name` | Book title or paper identifier |
| `doi` | DOI of the source document |
| `title` | Title of the paper or book |
| `authors` | Author names |
| `journal` | Journal name (papers only) |
| `year` | Publication year |
| `statement` | The mathematical statement text (unfolded for self-containment) |
| `candidate_id` | Internal statement identifier |

### Feedback Request

```python
import json, urllib.request

payload = json.dumps({
    "candidate_id": "<candidate_id_from_search_result>",
    "feedback": "relevant"  # or "irrelevant"
}).encode("utf-8")

req = urllib.request.Request(
    "https://matlas.ai/api/feedback",
    data=payload,
    method="POST",
    headers={"Content-Type": "application/json"}
)
urllib.request.urlopen(req)
```

## Search Tips

- **Be specific:** "spectral radius of compact operators on Hilbert spaces" outperforms "operator theory"
- **Include context:** Mention the domain (e.g., "in algebraic geometry", "for PDEs")
- **Use mathematical terminology:** Technical terms improve retrieval accuracy
- **Try paraphrases:** Semantic search benefits from varied phrasing if initial results are insufficient

## Resources

- **API Docs:** https://matlas.ai/docs
- **Technical Report:** https://frenzymath.com/blog/matlas/
- **Skill Files:**
  - `SKILL.md` — Main skill instructions
  - `scripts/search.py` — CLI search tool
  - `references/api_reference.md` — Detailed API reference

## Data Coverage

- **Papers:** 435K papers from 180 journals (selected by ICM citation criteria), 1826–2025
- **Textbooks:** 1.9K textbooks from Springer, Princeton, Cambridge, Oxford, and AMS
- **Statements:** 8.07 million mathematical statements with dependency graphs
- **Unfolding:** Statements are recursively unfolded for self-containment

## Limitations

- Corpus covers 180 ICM-selected journals plus textbooks; not all mathematical literature
- Very recent results (2024–2025) may be limited by publication delays
- Statements are extracted via automated pipeline; rare extraction errors possible
