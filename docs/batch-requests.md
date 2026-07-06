# Batch requests

1 endpoint(s). [Back to index](README.md)

## Endpoints

- [POST /batch](#post-batch) — Batch

### POST `/batch`

**Batch**

Operation ID: `Batch`

Execute multiple API requests at once (separated by comma). Maximum batch jobs is 10.
Following methods are unavailable in Batch:
- GET /{item_id}/image
- /item/fast-sell

Requires authentication. Scope: `market`

**Parameters**

_No parameters._

**Request body**

_Required._

Content-Type: `application/json`

Schema: array<object>

**Responses**

**`200`** — Successful Response.

Schema: object

**`400`** — Error Response.

Schema: object

**`401`** — Unauthorized

Schema: object

Example — Unauthorized:

```json
{
  "errors": [
    "Invalid or expired access token."
  ]
}
```

---
