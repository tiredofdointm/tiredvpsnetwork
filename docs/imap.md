# IMAP

2 endpoint(s). [Back to index](README.md)

## Endpoints

- [POST /imap](#post-imap) — Create IMAP Configuration
- [DELETE /imap](#delete-imap) — Delete IMAP Configuration

### POST `/imap`

**Create IMAP Configuration**

Operation ID: `Imap.Create`

Create an IMAP configuration for a domain.

Requires authentication. Scope: `market`

**Parameters**

_No parameters._

**Request body**

Content-Type: `application/json`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `domain` | string | yes | Domain to delete IMAP configuration for. |
| `imap_server` | string | yes | IMAP server address. |
| `port` | integer | yes | IMAP server port. |
| `secure` | boolean | yes | Whether to use a secure connection. |

**Responses**

**`200`** — Successful Response.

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

### DELETE `/imap`

**Delete IMAP Configuration**

Operation ID: `Imap.Delete`

Delete an IMAP configuration for a domain.

Requires authentication. Scope: `market`

**Parameters**

_No parameters._

**Request body**

Content-Type: `application/json`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `domain` | string | yes | Domain to delete IMAP configuration for. |

**Responses**

**`200`** — Successful Response.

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

**`403`** — Error Response.

Schema: [ErrorModel](models.md#errormodel)

Example — No permission:

```json
{
  "errors": [
    "You do not have permission to view this page or perform this action."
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
