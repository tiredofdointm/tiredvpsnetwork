# Payments

12 endpoint(s). [Back to index](README.md)

## Endpoints

- [GET /currency](#get-currency) — Get Currency
- [GET /balance/exchange](#get-balanceexchange) — Get List Of Balances
- [POST /balance/exchange](#post-balanceexchange) — Exchange Balance
- [POST /balance/transfer](#post-balancetransfer) — Transfer Money
- [GET /balance/transfer/fee](#get-balancetransferfee) — Check Transfer Fee
- [POST /balance/transfer/cancel](#post-balancetransfercancel) — Cancel Transfer
- [GET /user/payments](#get-userpayments) — Payments History
- [GET /auto-payments](#get-auto-payments) — Get Auto Payments
- [POST /auto-payment](#post-auto-payment) — Create Auto Payment
- [DELETE /auto-payment](#delete-auto-payment) — Delete Auto Payment
- [GET /balance/payout/services](#get-balancepayoutservices) — Get Payout Services
- [POST /balance/payout](#post-balancepayout) — Create Payout

### GET `/currency`

**Get Currency**

Operation ID: `Payments.Currency`

Get currency list.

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

### GET `/balance/exchange`

**Get List Of Balances**

Operation ID: `Payments.Balance.List`

Returns list of balances.

Requires authentication. Scope: `payment`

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

### POST `/balance/exchange`

**Exchange Balance**

Operation ID: `Payments.BalanceExchange`

Transfer funds from one balance to another.

Requires authentication. Scope: `payment`

**Parameters**

_No parameters._

**Request body**

Content-Type: `application/json`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `from_balance` | string | yes | Source balance type |
| `to_balance` | string | yes | Target balance type |
| `amount` | integer | yes | Amount to exchange |

**Responses**

**`200`** — Successful Response.

Schema: object

**`400`** — Please enter a valid wallet for withdrawal

Schema: [ErrorModel](models.md#errormodel)

Example — Invalid wallet:

```json
{
  "errors": [
    "Please enter a valid wallet for withdrawal"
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

---

### POST `/balance/transfer`

**Transfer Money**

Operation ID: `Payments.Transfer`

Transfer money to any user.

Required scopes:
+ **payment**

Requires authentication. Scope: `payment`

**Parameters**

_No parameters._

**Request body**

Content-Type: `application/json`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `user_id` | integer | no | User id of receiver. If **user_id** specified, **username** is not required. |
| `username` | string | no | Username of receiver. If **username** specified, **user_id** is not required. |
| `amount` | integer | yes | Amount to send in your currency.<br>_min: 1_ |
| `currency` | [CurrencyModel](models.md#currencymodel) | yes |  |
| `comment` | string | no | Transfer comment.<br>_maxLen: 255_ |
| `telegram_deal` | boolean | no | Is the deal happening on Telegram? |
| `telegram_username` | string | no | Telegram username of the user you are dialoguing with. |
| `transfer_hold` | boolean | no | Hold transfer or not. |
| `hold_length_value` | integer | no | Hold length value.<br>_min: 1_ |
| `hold_length_option` | string | no | Hold length option.<br>_one of: `hour`, `day`, `week`, `month`, `year`_ |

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

**`403`** — Forbidden.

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

**`404`** — Not Found.

Schema: [ErrorModel](models.md#errormodel)

Example — Recipient not found:

```json
{
  "errors": [
    "The requested user could not be found."
  ]
}
```

---

### GET `/balance/transfer/fee`

**Check Transfer Fee**

Operation ID: `Payments.Fee`

Get transfer limits and get fee amount for transfer.

Required scopes:
+ **payment**

Requires authentication. Scope: `payment`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `amount` | query | number | no | Amount you want to send in your currency.<br>_min: 1_ |
| `currency` | query | [CurrencyModel](models.md#currencymodel) | yes | Currencн. |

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

### POST `/balance/transfer/cancel`

**Cancel Transfer**

Operation ID: `Payments.Cancel`

Cancels a transfer with a hold that was sent to your account.

Required scopes:
+ **payment**

Requires authentication. Scope: `payment`

**Parameters**

_No parameters._

**Request body**

Content-Type: `application/json`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `payment_id` | integer | yes | Payment id. |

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

**`404`** — Requested payment not found.

Schema: [ErrorModel](models.md#errormodel)

Example — Requested payment not found:

```json
{
  "errors": [
    "Requested payment not found"
  ]
}
```

---

### GET `/user/payments`

**Payments History**

Operation ID: `Payments.History`

Displays list of your payments.

Required scopes:
+ **payment**

Requires authentication. Scope: `payment`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `type` | query | string | no | Type of operation.<br>_one of: `paid_item`, `sold_item`, `withdrawal_balance`, `refilled_balance`, `internal_purchase`, `money_transfer`, `receiving_money`, `claim_hold`, `insurance_deposit`, `paid_mail`, `contest`, `invoice`, `balance_exchange`_ |
| `pmin` | query | number | no | Minimal price of account (Inclusive).<br>_min: 0.01_ |
| `pmax` | query | number | no | Maximum price of account (Inclusive).<br>_min: 0.01_ |
| `currency` | query | [CurrencyModel](models.md#currencymodel) | no | Currency. |
| `page` | query | integer | no | The number of the page to display results from.<br>_min: 1_ |
| `operation_id_lt` | query | integer | no | Id of the operation from which the result begins. |
| `receiver` | query | string | no | Username of user, which receive money from you. |
| `sender` | query | string | no | Username of user, which sent money to you. |
| `is_api` | query | boolean | no | Returns payments that are done via API. |
| `startDate` | query | string | no | Start date of operation (RFC 3339 date format). |
| `endDate` | query | string | no | End date of operation (RFC 3339 date format). |
| `wallet` | query | string | no | Wallet, which used for money payouts. |
| `comment` | query | string | no | Comment for money transfers. |
| `is_hold` | query | boolean | no | Display hold operations. |
| `show_payment_stats` | query | boolean | no | Display payment stats for selected period (outgoing value, incoming value). |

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

### GET `/auto-payments`

**Get Auto Payments**

Operation ID: `AutoPayments.List`

Get auto payments list.

Required scopes:
+ **payment**

Requires authentication. Scope: `payment`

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

### POST `/auto-payment`

**Create Auto Payment**

Operation ID: `AutoPayments.Create`

Creates auto payment.

Required scopes:
+ **payment**

Requires authentication. Scope: `payment`

**Parameters**

_No parameters._

**Request body**

Content-Type: `application/json`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `secret_answer` | string | no | Secret answer. |
| `username_receiver` | string | yes | Username of the payment receiver. |
| `day` | integer | yes | Day of the month for the payment. (Use "0" for the last day of the month)<br>_one of: `0`, `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12`, `13`, `14`, `15`, `16`, `17`, `18`, `19`, `20`, `21`, `22`, `23`, `24`, `25`, `26`, `27`, `28`_ |
| `amount` | number | yes | Amount to be transferred. |
| `currency` | [CurrencyModel](models.md#currencymodel) | no | Currency for the payment. |
| `description` | string | no | Payment description.<br>_maxLen: 255_ |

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

**`403`** — Forbidden

Schema: [ErrorModel](models.md#errormodel)

Example — Secret answer too many attempts:

```json
{
  "errors": [
    "You have entered too many incorrect answers. Please try again later."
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

### DELETE `/auto-payment`

**Delete Auto Payment**

Operation ID: `AutoPayments.Delete`

Deletes an auto payment.

Required scopes:
+ **payment**

Requires authentication. Scope: `payment`

**Parameters**

_No parameters._

**Request body**

Content-Type: `application/json`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `auto_payment_id` | integer | yes | Auto payment ID. |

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

**`404`** — Auto payment not found.

Schema: [ErrorModel](models.md#errormodel)

Example — Auto payment not found:

```json
{
  "errors": [
    "Auto payment not found."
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

### GET `/balance/payout/services`

**Get Payout Services**

Operation ID: `Payments.PayoutServices`

Get a list of available payout services.

Requires authentication. Scope: `payment`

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

### POST `/balance/payout`

**Create Payout**

Operation ID: `Payments.Payout`

Creates a payout request.

Requires authentication. Scope: `payment`

**Parameters**

_No parameters._

**Request body**

Content-Type: `application/json`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `payment_system` | string | yes |  |
| `wallet` | string | yes |  |
| `amount` | number | yes |  |
| `currency` | [CurrencyModel](models.md#currencymodel) | yes |  |
| `include_fee` | boolean | no |  |
| `extra` | object | no |  |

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

**`400`** — Bad Request.

Schema: [ErrorModel](models.md#errormodel)

Example — Incorrect payout provider specified:

```json
{
  "errors": [
    "Choose correct provider for payout"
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
