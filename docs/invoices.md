# Invoices

3 endpoint(s). [Back to index](README.md)

## Endpoints

- [GET /invoice](#get-invoice) — Get Invoice
- [POST /invoice](#post-invoice) — Create Invoice
- [GET /invoice/list](#get-invoicelist) — Get Invoice List

### GET `/invoice`

**Get Invoice**

Operation ID: `Payments.Invoice.Get`

Get invoice.

Required scopes:
+ **invoice**

Requires authentication. Scope: `market`, `invoice`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `invoice_id` | query | integer | no | Invoice ID. |
| `payment_id` | query | string | no | Payment ID. |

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

**`404`** — Invoice Not Found

Schema: [ErrorModel](models.md#errormodel)

Example — Invoice not found:

```json
{
  "errors": [
    "Invoice not found"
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

### POST `/invoice`

**Create Invoice**

Operation ID: `Payments.Invoice.Create`

Create invoice.

Required scopes:
+ **invoice**

Requires authentication. Scope: `market`, `invoice`

**Parameters**

_No parameters._

**Request body**

Content-Type: `application/json`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `currency` | [CurrencyModel](models.md#currencymodel) | yes | Currency that will be used to create the invoice. |
| `amount` | number | yes | Invoice amount.<br>_min: 0_ |
| `payment_id` | string | yes | Payment ID in your system (must be unique within the merchant / invoices). |
| `comment` | string | yes | Comment to the invoice. |
| `url_success` | string | yes | URL to redirect to after successful payment. |
| `url_callback` | string | no | Callback url. |
| `merchant_id` | integer | yes | Merchant ID. |
| `required_telegram_id` | integer | no | Telegram User ID for which the invoice was created. |
| `required_telegram_username` | string | no | Telegram Username (including @) for which the invoice was created (if any). |
| `lifetime` | number | no | Invoice lifetime.<br>_min: 300; max: 43200; default: `3600`_ |
| `additional_data` | string | no | Additional information for you. |
| `is_test` | boolean | no | Create a test invoice. |

**Responses**

**`200`** — Successful Response.

Schema: object

**`400`** — Bad Request.

Schema: [ErrorModel](models.md#errormodel)

Example — Field not specified.:

```json
{
  "errors": [
    "Please enter a value for the required field 'field'."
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

---

### GET `/invoice/list`

**Get Invoice List**

Operation ID: `Payments.Invoice.List`

Get invoice list.

Required scopes:
+ **invoice**

Requires authentication. Scope: `market`, `invoice`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `page` | query | integer | no | The number of the page to display results from.<br>_min: 1_ |
| `currency` | query | [CurrencyModel](models.md#currencymodel) | no | Currency of the created invoice. |
| `status` | query | string | no | Status of the invoice.<br>_one of: `paid`, `not_paid`_ |
| `amount` | query | number | no | Invoice amount.<br>_min: 0_ |
| `merchant_id` | query | integer | no | Merchant ID. |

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
