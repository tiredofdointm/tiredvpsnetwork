# Account purchasing

6 endpoint(s). [Back to index](README.md)

## Endpoints

- [POST /{item_id}/fast-buy](#post-item_idfast-buy) — Fast Buy Account
- [POST /{item_id}/check-account](#post-item_idcheck-account) — Check Account
- [POST /{item_id}/confirm-buy](#post-item_idconfirm-buy) — Confirm Buy
- [POST /{item_id}/discount](#post-item_iddiscount) — Discount Request
- [PUT /{item_id}/discount](#put-item_iddiscount) — Approve/Decline Discount Request
- [DELETE /{item_id}/discount](#delete-item_iddiscount) — Cancel Discount Request

### POST `/{item_id}/fast-buy`

**Fast Buy Account**

Operation ID: `Purchasing.FastBuy`

Check and buy account.

> ❗️ If you receive a "retry_request" error, you should repeat the same request (up to a maximum of 100 times).

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `item_id` | path | integer | yes | Item id. |

**Request body**

Content-Type: `application/json`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `price` | number | no | Current price of account in your currency. |
| `balance_id` | integer | no | Balance ID that will be used to purchase specified item. |

**Responses**

**`200`** — Successful Response.

Schema: object

**`400`** — Error Response.

Schema: [ErrorModel](models.md#errormodel)

Example — Not enough balance to buy.:

```json
{
  "errors": [
    "You do not have enough money to buy this product. <b><a href=\"market/balance/deposit?amount={amount}\" target=\"_blank\">Add credit</a></b>"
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

Schema: object

Example — Retry request error:

```json
{
  "errors": [
    "retry_request"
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

### POST `/{item_id}/check-account`

**Check Account**

Operation ID: `Purchasing.Check`

Checking account for validity.

> ❗️ If you receive a "retry_request" error, you should repeat the same request (up to a maximum of 100 times).

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `item_id` | path | integer | yes | Item id. |

**Responses**

**`200`** — Successful Response.

Schema: object

**`400`** — Error Response.

Schema: [ErrorModel](models.md#errormodel)

Example — Not enough balance to buy.:

```json
{
  "errors": [
    "You do not have enough money to buy this product. <b><a href=\"market/balance/deposit?amount={amount}\" target=\"_blank\">Add credit</a></b>"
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

Schema: object

Example — Retry request error:

```json
{
  "errors": [
    "retry_request"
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

### POST `/{item_id}/confirm-buy`

**Confirm Buy**

Operation ID: `Purchasing.Confirm`

Confirm buy.

> ❗️ This method doesn't check account for validity. If you want to confirm validity before buying, you should use [FastBuy](https://lzt-market.readme.io/reference/purchasingfastbuy) method

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `item_id` | path | integer | yes | Item id. |

**Request body**

Content-Type: `application/json`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `price` | integer | no | Current price of account in your currency. |
| `balance_id` | integer | no | Balance ID that will be used to purchase specified item. |

**Responses**

**`200`** — Successful Response.

Schema: object

**`400`** — Error Response.

Schema: [ErrorModel](models.md#errormodel)

Example — Not enough balance to buy.:

```json
{
  "errors": [
    "You do not have enough money to buy this product. <b><a href=\"market/balance/deposit?amount={amount}\" target=\"_blank\">Add credit</a></b>"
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

### POST `/{item_id}/discount`

**Discount Request**

Operation ID: `Purchasing.DiscountRequest`

Request a discount for the specified item.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `item_id` | path | integer | yes | Item id. |

**Request body**

Content-Type: `application/json`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `discount_price` | number | yes | Requested discounted price. |
| `message` | string | no | Message to the seller. |

**Responses**

**`200`** — Successful Response.

Schema: object

**`400`** — Error Response.

Schema: [ErrorModel](models.md#errormodel)

Example — Seller have added you in buyers blacklist.:

```json
{
  "errors": [
    "Seller have added you in buyers blacklist."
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

### PUT `/{item_id}/discount`

**Approve/Decline Discount Request**

Operation ID: `Purchasing.DiscountReview`

Approve/Decline a discount request.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `item_id` | path | integer | yes | Item id. |

**Request body**

Content-Type: `application/json`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `user_id` | integer | yes | User ID. |
| `action` | string | no | Approve/Reject requested discount.<br>_one of: `approve`, `reject`_ |
| `discount_price` | number | no | Offer a different discount for an amount other than what the user requested. Uses your default currency. |
| `message` | string | no | This message will be shown in buyer discount review notification.<br>_maxLen: 255_ |

**Responses**

**`200`** — Successful Response.

Schema: object

**`400`** — Error Response.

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

**`404`** — Error Response.

Schema: [ErrorModel](models.md#errormodel)

Example — Item ID not found.:

```json
{
  "errors": [
    "Requested item not found"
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

### DELETE `/{item_id}/discount`

**Cancel Discount Request**

Operation ID: `Purchasing.DiscountCancel`

Cancel a requested discount for the specified item.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `item_id` | path | integer | yes | Item id. |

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
