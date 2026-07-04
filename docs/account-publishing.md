# Account publishing

4 endpoint(s). [Back to index](README.md)

## Endpoints

- [POST /item/fast-sell](#post-itemfast-sell) — Fast Account Upload
- [POST /item/add](#post-itemadd) — Add Account
- [POST /{item_id}/goods/check](#post-item_idgoodscheck) — Check Account Details
- [POST /{item_id}/external-account](#post-item_idexternal-account) — Add an External Account

### POST `/item/fast-sell`

**Fast Account Upload**

Operation ID: `Publishing.FastSell`

Adds and checks the account for validity.

> ❗️ If you receive a "retry_request" error, you should repeat the same request (up to a maximum of 100 times).

Requires authentication. Scope: `market`

**Parameters**

_No parameters._

**Request body**

Content-Type: `application/json`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `title` | string | no | Title of account. If **title** specified and **title_en** is empty, **title_en** will be automatically translated to English language. |
| `title_en` | string | no | English title of account. If **title_en** specified and **title** is empty, **title** will be automatically translated to Russian language. |
| `auto_generate_title` | boolean | no | Generate the title by using AI. |
| `price` | number | yes | Current price of account in your currency.<br>_min: 1_ |
| `category_id` | [CategoryIDModel](models.md#categoryidmodel) | yes |  |
| `currency` | [CurrencyModel](models.md#currencymodel) | yes |  |
| `item_origin` | [ItemOriginModel](models.md#itemoriginmodel) | yes |  |
| `guarantee_duration` | integer | no | Guarantee duration.<br>_one of: `0`, `43200`, `86400`, `259200`_ |
| `allow_ask_discount` | boolean | no | Allow users to ask discount for this account. |
| `proxy_id` | integer | no | Proxy id that will be used to check account. |
| `random_proxy` | boolean | no | Set this parameter to **true** so that the Market will take a random proxy from its pool for each of your requests.<br>Otherwise, if this parameter is set to **false** or not set, the Market will take a specific proxy from its pool, which is predefined for each item.<br>> This parameter only works with proxies from the Market pool. If you want to use your own proxies, use the proxy_id or extra[proxy] parameter. |
| `description` | string | no | Account public description. |
| `information` | string | no | Account private information (visible only for buyer). |
| `login` | string | no | Account login (or email). |
| `password` | string | no | Account password. |
| `login_password` | string | no | Account login data (login:password format). |
| `resell_item_id` | integer | no | Put item id, if you are trying to resell item. This is useful to pass temporary email from reselling item to new item. You will get same temporary email from reselling account. |
| `has_email_login_data` | boolean | no | Required if a **category** is one of list of Required email login data categories. |
| `email_login_data` | string | no | Required if a **category** is one of list of Required email login data categories. Email login data (email:password format). |
| `email_type` | string | no | Email type.<br>_one of: `native`, `autoreg`_ |
| `tfa_secret` | string | no | 2FA secret code. Available for `Instagram` and `Roblox` categories. |
| `extra` | [ExtraModel](models.md#extramodel) | no |  |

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

**`403`** — Error Response.

Schema: object

**`404`** — Error Response.

Schema: [ErrorModel](models.md#errormodel)

Example — Category not found.:

```json
{
  "errors": [
    "The requested category was not found."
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

### POST `/item/add`

**Add Account**

Operation ID: `Publishing.Add`

Adds account on the market.

Required email login data categories:
+ 9 - Fortnite
+ 12 - Epic games
+ 18 - Escape from Tarkov

Requires authentication. Scope: `market`

**Parameters**

_No parameters._

**Request body**

Content-Type: `application/json`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `title` | string | no | Title of account. If **title** specified and **title_en** is empty, **title_en** will be automatically translated to English language. |
| `title_en` | string | no | English title of account. If **title_en** specified and **title** is empty, **title** will be automatically translated to Russian language. |
| `auto_generate_title` | boolean | no | Generate the title by using AI. |
| `price` | number | yes | Current price of account in your currency.<br>_min: 1_ |
| `category_id` | [CategoryIDModel](models.md#categoryidmodel) | yes |  |
| `currency` | [CurrencyModel](models.md#currencymodel) | yes |  |
| `item_origin` | [ItemOriginModel](models.md#itemoriginmodel) | yes |  |
| `guarantee_duration` | integer | no | Guarantee duration.<br>_one of: `0`, `43200`, `86400`, `259200`_ |
| `description` | string | no | Account public description. |
| `information` | string | no | Account private information (visible only for buyer). |
| `forceTempEmail` | boolean | no | Get temporary email if not required by category. Available for Supercell, Fortnite and Epic Games categories. |
| `resell_item_id` | integer | no | Put item id, if you are trying to resell item. This is useful to pass temporary email from reselling item to new item. You will get same temporary email from reselling account. |
| `has_email_login_data` | boolean | no | Required if a **category** is one of list of Required email login data categories. |
| `email_login_data` | string | no | Required if a **category** is one of list of Required email login data categories. Email login data (email:password format). |
| `email_type` | string | no | Email type.<br>_one of: `native`, `autoreg`_ |
| `tfa_secret` | string | no | 2FA secret code. Available for `Instagram` and `Roblox` categories. |
| `allow_ask_discount` | boolean | no | Allow users to ask discount for this account. |
| `proxy_id` | integer | no | Proxy id that will be used to check account. |
| `random_proxy` | boolean | no | Set this parameter to **true** so that the Market will take a random proxy from its pool for each of your requests.<br>Otherwise, if this parameter is set to **false** or not set, the Market will take a specific proxy from its pool, which is predefined for each item.<br>> This parameter only works with proxies from the Market pool. If you want to use your own proxies, use the proxy_id or extra[proxy] parameter. |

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

Example — Category not found.:

```json
{
  "errors": [
    "The requested category was not found."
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

### POST `/{item_id}/goods/check`

**Check Account Details**

Operation ID: `Publishing.Check`

Check and put up to sale not published account OR update account information existing account.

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
| `random_proxy` | boolean | no | Set this parameter to **true** so that the Market will take a random proxy from its pool for each of your requests.<br>Otherwise, if this parameter is set to **false** or not set, the Market will take a specific proxy from its pool, which is predefined for each item.<br>> This parameter only works with proxies from the Market pool. If you want to use your own proxies, use the proxy_id or extra[proxy] parameter. |
| `login` | string | no | Account login (or email). |
| `password` | string | no | Account password. |
| `login_password` | string | no | Account login data (login:password format). |
| `has_email_login_data` | boolean | no | Required if a **category** is one of list of Required email login data categories. |
| `email_login_data` | string | no | Required if a **category** is one of list of Required email login data categories. Email login data (email:password format). |
| `email_type` | string | no | Email type.<br>_one of: `native`, `autoreg`_ |
| `extra` | [ExtraModel](models.md#extramodel) | no |  |

**Responses**

**`200`** — Successful Response.

Schema: object

**`400`** — Bad request

Schema: [ErrorModel](models.md#errormodel)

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

### POST `/{item_id}/external-account`

**Add an External Account**

Operation ID: `Publishing.External`

Check and add an external account to your item.

> ❗️ Please note that if you're linking a Social Club account to Steam, it will update the last activity on your account (This is a limitation of Steam). If Social Club Games does not have a linked account, do not enter any data.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `item_id` | path | integer | yes | Item id. |

**Request body**

Content-Type: `application/json`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | string | yes | External account type.<br>_one of: `socialclub`_ |
| `login` | string | no | Account login data (login:password format). |
| `email_login_data` | string | no | Email login data (email:password format). |
| `cookies` | string | no | Cookies. |

**Responses**

**`200`** — Successful Response.

Schema: object

**`400`** — Unauthorized

Schema: [ErrorModel](models.md#errormodel)

Example — Email details was not specified.:

```json
{
  "errors": [
    "You have specified mail details, but have not specified account details. Please enter your account information."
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
