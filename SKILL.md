---
name: matlas-search
description: Mathematical semantic search using Matlas.ai — search for theorems, lemmas, definitions, and mathematical statements from 8M+ statements extracted from 435K peer-reviewed papers and 1.9K textbooks spanning 1826–2025. Use when the user needs to find mathematical results, verify existing theorems, discover related work, identify historical origins of mathematical concepts, or ground reasoning in published mathematical literature. Also use for any query involving theorem retrieval, mathematical fact-checking, or literature search in pure and applied mathematics.
---

# Matlas Search

Search mathematical statements via [matlas.ai](https://matlas.ai), a semantic search engine for mathematics built on a corpus of 8.07 million statements from 435K peer-reviewed papers and 1.9K textbooks.

## API Overview

- **Base URL:** `https://matlas.ai`
- **Primary endpoint:** `POST /api/search`
- **Health check:** `GET /api/health`
- **Feedback:** `POST /api/feedback`
- **No authentication required**

## Search Workflow

### 1. Formulate the query

Use natural language to describe the mathematical concept. Matlas performs semantic retrieval, so exact wording is not required.

**Effective queries:**
- "fixed point theorem in Banach spaces"
- "existence and uniqueness of solutions to ordinary differential equations"
- "prime number distribution asymptotic behavior"
- "cohomology of algebraic varieties"

### 2. Execute the search

**Using the bundled script:**

```bash
python scripts/search.py "your query here" --num_results 10 --format markdown
```

Note: `num_results` must be at least 10.

**Direct API call:**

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

### 3. Interpret results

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

### 4. Provide feedback (optional)

Submit relevance feedback to improve the system:

```python
import json, urllib.request

payload = json.dumps({
    "candidate_id": "<candidate_id_from_result>",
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

- **API documentation:** https://matlas.ai/docs
- **Technical report:** https://frenzymath.com/blog/matlas/
- **Search script:** `scripts/search.py` — CLI tool for searching and formatting results

## Limitations

- Corpus covers 180 journals selected by ICM citation criteria plus textbooks; not all mathematical literature
- Papers span 1826–2025; very recent results may be limited by publication delays
- Statements are extracted via automated pipeline; rare extraction errors possible
