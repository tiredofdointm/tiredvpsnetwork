# Proxy

3 endpoint(s). [Back to index](README.md)

## Endpoints

- [GET /proxy](#get-proxy) — Get Proxy
- [POST /proxy](#post-proxy) — Add Proxy
- [DELETE /proxy](#delete-proxy) — Delete Proxy

### GET `/proxy`

**Get Proxy**

Operation ID: `Proxy.Get`

Gets your proxy list.

Requires authentication. Scope: `market`

**Parameters**

_No parameters._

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

### POST `/proxy`

**Add Proxy**

Operation ID: `Proxy.Add`

Add single proxy or proxy list.


To add single proxy use this parameters:


+ **proxy_ip** (required) - proxy ip or host
+ **proxy_port** (required) - proxy port
+ **proxy_user** (optional) - proxy username
+ **proxy_pass** (optional) - proxy password

To add proxy list use this parameters:


+ **proxy_row** (required) - proxy list in String format ip:port:user:pass. Each proxy must be start with new line (use \n separator)

Requires authentication. Scope: `market`

**Parameters**

_No parameters._

**Request body**

_Required._

Content-Type: `application/json`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `proxy_ip` | string | no | Proxy ip or host. Required if **proxy_row** is not specified. |
| `proxy_port` | integer | no | Proxy port. Required if **proxy_row** is not specified. |
| `proxy_user` | string | no | Proxy username. Required if **proxy_row** is not specified. |
| `proxy_pass` | string | no | Proxy password. Required if **proxy_row** is not specified. |
| `proxy_row` | string | no | Proxy list in String format ip:port:user:pass. Each proxy must be start with new line (use \r\n separator) |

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

### DELETE `/proxy`

**Delete Proxy**

Operation ID: `Proxy.Delete`

Delete single or all proxies.

Requires authentication. Scope: `market`

**Parameters**

_No parameters._

**Request body**

Content-Type: `application/json`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `proxy_id` | integer | no | Id of an existing proxy. |
| `delete_all` | boolean | no | Delete all proxies. |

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

Example — Requested proxy server not found:

```json
{
  "errors": [
    "Requested proxy server not found"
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

**`404`** — Proxy Not Found.

Schema: object

---
