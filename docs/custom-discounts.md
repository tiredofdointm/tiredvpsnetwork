# Custom Discounts

4 endpoint(s). [Back to index](README.md)

## Endpoints

- [GET /custom-discounts](#get-custom-discounts) — Get Custom Discounts
- [POST /custom-discounts](#post-custom-discounts) — Create Custom Discount
- [PUT /custom-discounts](#put-custom-discounts) — Edit Custom Discount
- [DELETE /custom-discounts](#delete-custom-discounts) — Delete Custom Discount

### GET `/custom-discounts`

**Get Custom Discounts**

Operation ID: `CustomDiscounts.Get`

Get a list of custom discounts.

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

### POST `/custom-discounts`

**Create Custom Discount**

Operation ID: `CustomDiscounts.Create`

Creates a new custom discount.

Requires authentication. Scope: `market`

**Parameters**

_No parameters._

**Request body**

Content-Type: `application/json`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `user_id` | integer | yes | User ID. |
| `category_id` | [CategoryIDModel](models.md#categoryidmodel) | yes |  |
| `discount_percent` | number | yes | Discount percent to apply.<br>_min: 1; max: 99_ |
| `min_price` | number | yes | Minimum accounts price for which the discount applies.<br>_min: 0_ |
| `max_price` | number | no | Maximum accounts price for which the discount applies.<br>_min: 0_ |
| `currency` | [CurrencyModel](models.md#currencymodel) | no |  |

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

### PUT `/custom-discounts`

**Edit Custom Discount**

Operation ID: `CustomDiscounts.Edit`

Edit an existing custom discount.

Requires authentication. Scope: `market`

**Parameters**

_No parameters._

**Request body**

Content-Type: `application/json`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `discount_id` | integer | yes | ID of the discount to edit. |
| `discount_percent` | number | no | Discount percent to apply.<br>_min: 1_ |
| `min_price` | number | no | Minimum price for which the discount applies.<br>_min: 0_ |
| `max_price` | number | no | Maximum price for which the discount applies.<br>_min: 0_ |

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

### DELETE `/custom-discounts`

**Delete Custom Discount**

Operation ID: `CustomDiscounts.Delete`

Delete an existing custom discount.

Requires authentication. Scope: `market`

**Parameters**

_No parameters._

**Request body**

Content-Type: `application/json`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `discount_id` | integer | yes | ID of the discount to delete. |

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
