# Account managing

1 endpoint(s). [Back to index](README.md)

## Endpoints

- [POST /items/bulk-action](#post-itemsbulk-action) — Execute bulk actions on items

### POST `/items/bulk-action`

**Execute bulk actions on items**

Operation ID: `Managing.BulkAction`

Executes bulk actions on items.

Requires authentication. Scope: `market`

**Parameters**

_No parameters._

**Request body**

Content-Type: `application/json`

Schema: [BulkSelection](models.md#bulkselection)

**Responses**

**`200`** — Successful response.

Schema: object

**`400`** — Bad request.

Schema: [ErrorModel](models.md#errormodel)

Example — Category not found.:

```json
{
  "errors": [
    "No action selected"
  ],
  "system_info": {
    "rate_limit": {
      "limit": 0,
      "remaining": 0,
      "reset": 0
    },
    "visitor_id": 0,
    "time": 0,
    "log_id": 0
  }
}
```

---
