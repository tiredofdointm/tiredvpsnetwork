# Cart

3 endpoint(s). [Back to index](README.md)

## Endpoints

- [GET /cart](#get-cart) — Get Cart Items
- [POST /cart](#post-cart) — Add Item to Cart
- [DELETE /cart](#delete-cart) — Delete Item From Cart

### GET `/cart`

**Get Cart Items**

Operation ID: `Cart.Get`

Returns the list of items currently in your cart.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `category_id` | query | [CategoryIDModel](models.md#categoryidmodel) | no | Accounts category. |
| `page` | query | integer | no | The number of the page to display results from.<br>_min: 1_ |
| `pmin` | query | number | no | Minimal price of account (Inclusive).<br>_min: 0.01_ |
| `pmax` | query | number | no | Maximum price of account (Inclusive).<br>_min: 0.01_ |
| `title` | query | string | no | The word or words contained in the account title. |
| `order_by` | query | string | no | Order by.<br>_one of: `price_to_up`, `price_to_down`, `pdate_to_down`, `pdate_to_up`, `pdate_to_down_upload`, `pdate_to_up_upload`, `edate_to_up`, `edate_to_down`, `ddate_to_up`, `ddate_to_down`, `auto_buy_diff_to_up`, `auto_buy_diff_to_down`_ |
| `tag_id[]` | query | array<integer> | no | List of tag ids (Tag list is available via **GET /me**). |
| `not_tag_id[]` | query | array<integer> | no | List of tag ids that won't be included (Tag list is available via **GET /me**). |
| `public_tag_id[]` | query | array<integer> | no | List of tag ids (Tag list is available via **GET /me**). |
| `not_public_tag_id[]` | query | array<integer> | no | List of tag ids that won't be included (Tag list is available via **GET /me**). |
| `origin[]` | query | string | no | List of account origins.<br>_one of: `brute`, `phishing`, `stealer`, `autoreg`, `personal`, `resale`, `dummy`, `self_registration`, `retrieve_via_support`_ |
| `not_origin[]` | query | array<[ItemOriginModel](models.md#itemoriginmodel)> | no | List of account origins that won't be included.<br>_unique items_ |
| `user_id` | query | integer | no | Search accounts of user. |
| `nsb` | query | boolean | no | Not sold before. |
| `sb` | query | boolean | no | Sold before. |
| `nsb_by_me` | query | boolean | no | Not sold by me before. |
| `sb_by_me` | query | boolean | no | Sold by me before. |
| `currency` | query | string | no | Currency in which the cost of the account will be searched.<br>_one of: `rub`, `uah`, `kzt`, `byn`, `usd`, `eur`, `gbp`, `cny`, `try`, `jpy`, `brl`_ |
| `email_login_data` | query | boolean | no | Has email login data. |
| `email_provider[]` | query | array<string> | no | Email provider.<br>_unique items; items one of: `other`, `rambler`, `outlook`, `firstmail`, `notletters`, `mail_ru`_ |
| `not_email_provider[]` | query | string | no | Email provider.<br>_one of: `other`, `rambler`, `outlook`, `firstmail`, `notletters`, `mail_ru`; unique items_ |
| `parse_same_item_ids` | query | boolean | no | Parse same item ids. |

**Responses**

**`200`** — Successful Response.

Schema: [ItemListModel](models.md#itemlistmodel)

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

### POST `/cart`

**Add Item to Cart**

Operation ID: `Cart.Add`

Adds item to your cart.

Requires authentication. Scope: `market`

**Parameters**

_No parameters._

**Request body**

_Required._

Content-Type: `application/json`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `item_id` | [ItemIDModel](models.md#itemidmodel) | yes |  |

**Responses**

**`200`** — Successful Response.

Schema: object

**`400`** — Error Response.

Schema: object

Example — ItemID not specified.:

```json
{
  "errors": [
    "Please enter a value for the required field 'item_id'."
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
    "You can't buy your own product"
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

**`404`** — Error Response.

Schema: [ErrorModel](models.md#errormodel)

Example — ItemID not specified.:

```json
{
  "errors": [
    "Please enter a value for the required field 'item_id'."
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

### DELETE `/cart`

**Delete Item From Cart**

Operation ID: `Cart.Delete`

Deletes an item from the cart.

Requires authentication. Scope: `market`

**Parameters**

_No parameters._

**Request body**

Content-Type: `application/json`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `item_id` | [ItemIDModel](models.md#itemidmodel) | no |  |

**Responses**

**`200`** — Successful Response.

Schema: object

**`400`** — Error Response.

Schema: object

Example — ItemID not specified.:

```json
{
  "errors": [
    "Please enter a value for the required field 'item_id'."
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

Example — ItemID not specified.:

```json
{
  "errors": [
    "Please enter a value for the required field 'item_id'."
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

**`404`** — Error Response.

Schema: [ErrorModel](models.md#errormodel)

Example — ItemID not specified.:

```json
{
  "errors": [
    "Please enter a value for the required field 'item_id'."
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
