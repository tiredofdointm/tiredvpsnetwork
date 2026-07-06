# Tags

5 endpoint(s). [Back to index](README.md)

## Endpoints

- [GET /user/tags](#get-usertags) — Get All Tags
- [POST /user/tags](#post-usertags) — Create Tag
- [PUT /user/tags](#put-usertags) — Update Tag
- [DELETE /user/tags](#delete-usertags) — Delete Tag
- [POST /user/tags/order](#post-usertagsorder) — Reorder Tags

### GET `/user/tags`

**Get All Tags**

Operation ID: `Managing.TagsList`

Returns a list of your tags.

Requires authentication. Scope: `market`

**Parameters**

_No parameters._

**Responses**

**`200`** — Successful Response.

Schema: object

---

### POST `/user/tags`

**Create Tag**

Operation ID: `Managing.TagsCreate`

Creates Tag.

Requires authentication. Scope: `market`

**Parameters**

_No parameters._

**Request body**

Content-Type: `application/json`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `title` | string | yes | _maxLen: 16_ |
| `bc` | string | yes | Background Color |

**Responses**

**`200`** — Successful Response.

Schema: object

**`403`** — Tag limit exceeded.

Schema: object

Example — Tags limit exceeded:

```json
{
  "errors": [
    "{x} – maximum tags to have"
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

### PUT `/user/tags`

**Update Tag**

Operation ID: `Managing.TagsEdit`

Updates a specified tag.

Requires authentication. Scope: `market`

**Parameters**

_No parameters._

**Request body**

Content-Type: `application/json`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `tag_id` | integer | yes |  |
| `title` | string | yes | _maxLen: 16_ |
| `bc` | string | yes | Background Color |

**Responses**

**`200`** — Successful Response.

Schema: object

**`404`** — Tag not found.

Schema: [ErrorModel](models.md#errormodel)

---

### DELETE `/user/tags`

**Delete Tag**

Operation ID: `Managing.TagsDelete`

Deletes a tag.

Requires authentication. Scope: `market`

**Parameters**

_No parameters._

**Request body**

Content-Type: `application/json`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `tag_id` | integer | yes |  |

**Responses**

**`200`** — Successful Response.

Schema: object

**`404`** — Tag not found.

Schema: [ErrorModel](models.md#errormodel)

---

### POST `/user/tags/order`

**Reorder Tags**

Operation ID: `Managing.TagsOrder`

Reorder your tags.

> ❗️ Tags missing from `tag_order` will be deleted (even from the items).

Requires authentication. Scope: `market`

**Parameters**

_No parameters._

**Request body**

Content-Type: `application/json`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `tag_order` | array<integer> | yes | Array of tag IDs in the desired order. |

**Responses**

**`200`** — Successful Response.

Schema: object

**`403`** — No tags to reorder or invalid ordering.

Schema: [ErrorModel](models.md#errormodel)

```json
{
  "errors": [
    "No tags provided."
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
