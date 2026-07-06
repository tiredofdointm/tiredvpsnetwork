# Categories

3 endpoint(s). [Back to index](README.md)

## Endpoints

- [GET /category](#get-category) — Get Categories
- [GET /{categoryName}/params](#get-categorynameparams) — Get Category Search Params
- [GET /{categoryName}/games](#get-categorynamegames) — Get Category Games

### GET `/category`

**Get Categories**

Operation ID: `Category.List`

Display category list.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `top_queries` | query | boolean | no | Display top queries for per category. |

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

### GET `/{categoryName}/params`

**Get Category Search Params**

Operation ID: `Category.Params`

Displays search parameters for a category.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `categoryName` | path | string | yes | Category name.<br>_one of: `steam`, `fortnite`, `mihoyo`, `riot`, `telegram`, `supercell`, `ea`, `world-of-tanks`, `wot-blitz`, `epicgames`, `gifts`, `minecraft`, `escape-from-tarkov`, `socialclub`, `uplay`, `discord`, `tiktok`, `instagram`, `llm`, `battlenet`, `vpn`, `roblox`, `warface`, `hytale`; default: `steam`_ |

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

### GET `/{categoryName}/games`

**Get Category Games**

Operation ID: `Category.Games`

Displays a list of games in the category.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `categoryName` | path | string | yes | Category name.<br>_one of: `steam`, `fortnite`, `mihoyo`, `riot`, `telegram`, `supercell`, `ea`, `world-of-tanks`, `wot-blitz`, `epicgames`, `gifts`, `minecraft`, `escape-from-tarkov`, `socialclub`, `uplay`, `discord`, `tiktok`, `instagram`, `llm`, `battlenet`, `vpn`, `roblox`, `warface`, `hytale`; default: `steam`_ |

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
