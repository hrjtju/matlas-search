# Matlas API Reference

## Endpoints

### Health Check

```
GET /api/health
```

Returns service status.

**Response:**
```json
{"status": "ok"}
```

---

### Search

```
POST /api/search
```

Semantic search for mathematical statements.

**Request Body:**

| Field | Type | Required | Default | Description |
|-------|------|----------|---------|-------------|
| `query` | string | Yes | — | Natural language search query |
| `num_results` | integer | No | 10 | Maximum results to return (min: 10, max: unknown) |

**Example Request:**
```json
{
  "query": "fixed point theorem in Banach spaces",
  "num_results": 5
}
```

**Response:** Array of `SearchResult` objects.

```json
[
  {
    "type": "book",
    "entity_name": "Functional Analysis",
    "doi": "10.1007/978-3-642-58869-8",
    "title": "Functional Analysis",
    "authors": "Walter Rudin",
    "journal": "",
    "year": "1991",
    "statement": "Theorem (Banach Fixed-Point Theorem). Let $(X,d)$ be a complete metric space and $T: X \\to X$ a contraction...",
    "candidate_id": "abc123"
  }
]
```

**Response Fields:**

| Field | Type | Description |
|-------|------|-------------|
| `type` | string | `"book"` or `"paper"` |
| `entity_name` | string | Book title or internal paper identifier |
| `doi` | string | DOI of the source document |
| `title` | string | Title of the paper or book |
| `authors` | string | Author names |
| `journal` | string | Journal name (empty for books) |
| `year` | string | Publication year |
| `statement` | string | The mathematical statement text, recursively unfolded for self-containment |
| `candidate_id` | string | Unique identifier for the statement |

**Error Response (422 Validation Error):**
```json
{
  "detail": [
    {
      "loc": ["body", "query"],
      "msg": "field required",
      "type": "value_error.missing"
    }
  ]
}
```

---

### Feedback

```
POST /api/feedback
```

Submit relevance feedback for a search result.

**Request Body:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `candidate_id` | string | Yes | The `candidate_id` from a search result |
| `feedback` | string | Yes | `"relevant"` or `"irrelevant"` |

**Example Request:**
```json
{
  "candidate_id": "abc123",
  "feedback": "relevant"
}
```

**Response:** `200 OK` with no body on success.

---

## Schemas

### SearchRequest
```json
{
  "query": "string",
  "num_results": 10
}
```

### SearchResult
```json
{
  "type": "book",
  "entity_name": "string",
  "doi": "string",
  "title": "string",
  "authors": "string",
  "journal": "string",
  "year": "string",
  "statement": "string",
  "candidate_id": "string"
}
```

### FeedbackRequest
```json
{
  "candidate_id": "string",
  "feedback": "string"
}
```

### ValidationError
```json
{
  "detail": [
    {
      "loc": ["string"],
      "msg": "string",
      "type": "string"
    }
  ]
}
```
