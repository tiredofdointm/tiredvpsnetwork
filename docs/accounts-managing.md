# Accounts managing

44 endpoint(s). [Back to index](README.md)

## Endpoints

- [GET /{item_id}](#get-item_id) — Get Account
- [DELETE /{item_id}](#delete-item_id) — Delete Account
- [GET /claims](#get-claims) — Get Claims
- [POST /claims](#post-claims) — Create Claim
- [POST /bulk/items](#post-bulkitems) — Bulk Get Accounts
- [GET /{item_id}/inventory-value](#get-item_idinventory-value) — Get Account Steam Inventory Value
- [GET /steam-value](#get-steam-value) — Get Steam Inventory Value
- [GET /{item_id}/steam-preview](#get-item_idsteam-preview) — Get Steam HTML
- [PUT /{item_id}/edit](#put-item_idedit) — Edit Account
- [GET /{item_id}/ai-price](#get-item_idai-price) — Get AI Price
- [GET /{item_id}/auto-buy-price](#get-item_idauto-buy-price) — Get Auto Buy Price
- [PUT /{item_id}/note](#put-item_idnote) — Edit Note
- [DELETE /{item_id}/note](#delete-item_idnote) — Delete Note
- [POST /{item_id}/update-inventory](#post-item_idupdate-inventory) — Update Inventory Value
- [POST /{item_id}/bump](#post-item_idbump) — Bump Account
- [POST /{item_id}/auto-bump](#post-item_idauto-bump) — Auto Bump
- [DELETE /{item_id}/auto-bump](#delete-item_idauto-bump) — Disable Auto Bump
- [POST /{item_id}/open](#post-item_idopen) — Open Account
- [POST /{item_id}/close](#post-item_idclose) — Close Account
- [GET /{item_id}/image](#get-item_idimage) — Get Account Image
- [GET /{item_id}/email-code](#get-item_idemail-code) — Get Email Confirmation Code
- [GET /{item_id}/letters](#get-item_idletters) — Get Email Letters by Item ID
- [GET /letters2](#get-letters2) — Get Email Letters
- [GET /{item_id}/mafile](#get-item_idmafile) — Get Mafile
- [POST /{item_id}/mafile](#post-item_idmafile) — Add Mafile
- [DELETE /{item_id}/mafile](#delete-item_idmafile) — Remove Mafile
- [GET /{item_id}/guard-code](#get-item_idguard-code) — Get Mafile Confirmation Code
- [POST /{item_id}/confirm-sda](#post-item_idconfirm-sda) — Confirm SDA
- [GET /{item_id}/telegram-login-code](#get-item_idtelegram-login-code) — Get Telegram Confirmation Code
- [POST /{item_id}/telegram-reset-authorizations](#post-item_idtelegram-reset-authorizations) — Telegram Reset Auth
- [POST /{item_id}/refuse-guarantee](#post-item_idrefuse-guarantee) — Cancel Guarantee
- [POST /{item_id}/decline-video-recording](#post-item_iddecline-video-recording) — Decline Video Recording Request
- [POST /{item_id}/check-guarantee](#post-item_idcheck-guarantee) — Check Guarantee
- [POST /{item_id}/change-password](#post-item_idchange-password) — Change Password
- [GET /{item_id}/temp-email-password](#get-item_idtemp-email-password) — Get Temp Email Password
- [POST /{item_id}/tag](#post-item_idtag) — Add a Tag
- [DELETE /{item_id}/tag](#delete-item_idtag) — Remove a Tag
- [POST /{item_id}/public-tag](#post-item_idpublic-tag) — Add a Public Tag
- [DELETE /{item_id}/public-tag](#delete-item_idpublic-tag) — Remove a Public Tag
- [POST /{item_id}/star](#post-item_idstar) — Favorite
- [DELETE /{item_id}/star](#delete-item_idstar) — Unfavorite
- [POST /{item_id}/stick](#post-item_idstick) — Stick Account
- [DELETE /{item_id}/stick](#delete-item_idstick) — Unstick Account
- [POST /{item_id}/change-owner](#post-item_idchange-owner) — Change Account Owner

### GET `/{item_id}`

**Get Account**

Operation ID: `Managing.Get`

Displays account information.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `item_id` | path | integer | yes | Item id. |
| `parse_same_item_ids` | query | boolean | no | Parse same item ids. |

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

### DELETE `/{item_id}`

**Delete Account**

Operation ID: `Manging.Delete`

Deletes your account from public search. Deletion type is soft. You can restore account after deletion if you want.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `item_id` | path | integer | yes | Item id. |

**Request body**

Content-Type: `application/json`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `reason` | string | yes | Delete reason. |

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

### GET `/claims`

**Get Claims**

Operation ID: `Profile.Claims`

Returns a list of claims filed against you.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `type` | query | string | no | Filter claims by their type.<br>_one of: `market`, `nomarket`_ |
| `claim_state` | query | string | no | Filter claims by their state.<br>_one of: `active`, `solved`, `rejected`, `settled`_ |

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

### POST `/claims`

**Create Claim**

Operation ID: `Managing.CreateClaim`

Create a claim.

Requires authentication. Scope: `market`

**Parameters**

_No parameters._

**Request body**

Content-Type: `application/json`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `item_id` | [ItemIDModel](models.md#itemidmodel) | yes |  |
| `post_body` | string | yes | You should describe what's happened.<br>- describe the situation in a nutshell. If you wish, you can describe the situation in more detail using the "Spoiler" function.<br>- attach screenshots of correspondence. You must upload to the site [Imgur](https://imgur.com/upload)<br>- other evidence;<br>- notify the respondent about the complaint you created, familiarize him with hidden content<br><br>Describe the situation in as much detail as possible. |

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

### POST `/bulk/items`

**Bulk Get Accounts**

Operation ID: `Managing.BulkGet`

Bulk get up to 250 accounts.

Requires authentication. Scope: `market`

**Parameters**

_No parameters._

**Request body**

_Required._

Content-Type: `application/json`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `item_id` | array<[ItemIDModel](models.md#itemidmodel)> | no | Item id.<br>_minItems: 1; maxItems: 250_ |
| `parse_same_item_ids` | boolean | no | Parse same item ids. |

**Responses**

**`200`** — Successful Response.

Schema: object

**`400`** — Limit for 1 request exceeded.

Schema: [ErrorModel](models.md#errormodel)

Example — Limit for 1 request exceeded:

```json
{
  "errors": [
    "Limit for 1 request - {x} accounts"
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

### GET `/{item_id}/inventory-value`

**Get Account Steam Inventory Value**

Operation ID: `Managing.SteamInventoryValue`

Gets Account steam inventory value.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `item_id` | path | integer | yes | Item id. |
| `app_id` | query | integer | no | Application id.<br>_one of: `730`, `578080`, `753`, `570`, `440`, `252490`, `304930`, `232090`, `322330`_ |
| `currency` | query | [CurrencyModel](models.md#currencymodel) | no | Currency in which the inventory value will be returned |
| `ignore_cache` | query | boolean | no | Ignore cache. |

**Responses**

**`200`** — Successful Response.

Schema: object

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

### GET `/steam-value`

**Get Steam Inventory Value**

Operation ID: `Managing.SteamValue`

Gets steam inventory value.
> 📘 This method is rate limited. You can send 20 requests per minute (3s delay between requests)

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `link` | query | string | yes | Link or id of account. Can be [**https://lzt.market/{item-id}/**, **https://steamcommunity.com/id/{steam-name}**, **https://steamcommunity.com/profiles/{steam-id}**, **{steam-id}**]. |
| `app_id` | query | integer | no | Application id.<br>_one of: `730`, `578080`, `753`, `570`, `440`, `252490`, `304930`, `232090`, `322330`_ |
| `currency` | query | [CurrencyModel](models.md#currencymodel) | no | Currency in which the inventory value will be returned |
| `ignore_cache` | query | boolean | no | Ignore cache. |

**Responses**

**`200`** — Successful Response.

Schema: object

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

### GET `/{item_id}/steam-preview`

**Get Steam HTML**

Operation ID: `Managing.SteamPreview`

Returns Steam account profile/games preview.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `item_id` | path | integer | yes | Item id. |
| `type` | query | string | no | Type of page.<br>_one of: `profiles`, `games`_ |

**Responses**

**`200`** — Successful Response.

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

### PUT `/{item_id}/edit`

**Edit Account**

Operation ID: `Managing.Edit`

Edits any details of account.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `item_id` | path | integer | yes | Item id. |

**Request body**

Content-Type: `application/json`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `title` | string | no | Title of account. If **title** specified and **title_en** is empty, **title_en** will be automatically translated to English language. |
| `title_en` | string | no | English title of account. If **title_en** specified and **title** is empty, **title** will be automatically translated to Russian language. |
| `price` | integer | no | Current price of account in your currency.<br>_min: 1_ |
| `currency` | [CurrencyModel](models.md#currencymodel) | no | Using currency for amount. Required if you are trying to change price field. |
| `item_origin` | [ItemOriginModel](models.md#itemoriginmodel) | no |  |
| `email_login_data` | string | no | Email login data (email:password format). |
| `email_type` | string | no | Email type.<br>_one of: `native`, `autoreg`_ |
| `allow_ask_discount` | boolean | no | Allow users to ask discount for this account. |
| `proxy_id` | integer | no | Using proxy id for account checking. See GET or POST /proxy to get or edit proxy list. |
| `description` | string | no | Account public description. |
| `information` | string | no | Account private information (visible only for buyer). |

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

### GET `/{item_id}/ai-price`

**Get AI Price**

Operation ID: `Managing.AIPrice`

Get AI-suggested price for the account.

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

### GET `/{item_id}/auto-buy-price`

**Get Auto Buy Price**

Operation ID: `Managing.AutoBuyPrice`

Get auto buy price for the account.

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

### PUT `/{item_id}/note`

**Edit Note**

Operation ID: `Managing.NoteEdit`

Edits a note for the account.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `item_id` | path | integer | yes | Item id. |

**Request body**

Content-Type: `application/json`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `text` | string | no | Text of note. |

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

### DELETE `/{item_id}/note`

**Delete Note**

Operation ID: `Managing.NoteDelete`

Deletes a note from the account.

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

### POST `/{item_id}/update-inventory`

**Update Inventory Value**

Operation ID: `Managing.SteamUpdateValue`

Update inventory value.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `item_id` | path | integer | yes | Item id. |

**Request body**

Content-Type: `application/json`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `all` | boolean | no | Update the entire Steam inventory. |
| `app_id` | integer | no | Application id.<br>_one of: `730`, `578080`, `753`, `570`, `440`, `252490`, `304930`, `232090`, `322330`_ |
| `authorize` | boolean | no | Parse inventory when authorized (Parse trade banned items). |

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

### POST `/{item_id}/bump`

**Bump Account**

Operation ID: `Managing.Bump`

Bumps account in the search.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `item_id` | path | integer | yes | Item id. |

**Responses**

**`200`** — Successful Response.

Schema: [StatusModel](models.md#statusmodel)

Example — Successful bump:

```json
{
  "status": "ok",
  "message": "The account was raised in the search",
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

**`400`** — Not enough bumps available or other errors.

Schema: [ErrorModel](models.md#errormodel)

Example — No available bumps:

```json
{
  "errors": [
    "You don't have available bumps. You can purchase more bumps in the <a href=\"/account/market\">Market settings</a>."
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

### POST `/{item_id}/auto-bump`

**Auto Bump**

Operation ID: `Managing.AutoBump`

Enables/edits automatic bumping for the specified account.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `item_id` | path | integer | yes | Item id. |

**Request body**

Content-Type: `application/json`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `hour` | integer | yes | Interval in hours<br>_min: 1_ |

**Responses**

**`200`** — Successful Response.

Schema: object

**`400`** — Error Response.

Schema: [ErrorModel](models.md#errormodel)

Example — Invalid bump period:

```json
{
  "errors": [
    "Invalid automatic bump period (hour should be >=1.)"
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

### DELETE `/{item_id}/auto-bump`

**Disable Auto Bump**

Operation ID: `Managing.AutoBumpDisable`

Disables automatic bumping for the specified account.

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

### POST `/{item_id}/open`

**Open Account**

Operation ID: `Managing.Open`

Opens account.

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

### POST `/{item_id}/close`

**Close Account**

Operation ID: `Managing.Close`

Closes account.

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

### GET `/{item_id}/image`

**Get Account Image**

Operation ID: `Managing.Image`

Get account image.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `item_id` | path | integer | yes | Item id. |
| `type` | query | string | yes | Type of image.<br>_one of: `skins`, `pickaxes`, `dances`, `gliders`, `weapons`, `agents`, `buddies`_ |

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

### GET `/{item_id}/email-code`

**Get Email Confirmation Code**

Operation ID: `Managing.EmailCode`

Gets confirmation code or link.

> ❗️ If you receive a "retry_request" error, you should repeat the same request (up to a maximum of 100 times)

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `item_id` | path | integer | yes | Item id. |

**Responses**

**`200`** — Successful Response.

Schema: [ConfirmationCodeModel](models.md#confirmationcodemodel)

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

Example — Letter not found.:

```json
{
  "errors": [
    "No letter was found in the {email} mail.\n1. Try sending the code again.\n2. Make sure you have linked this E-mail to your account.\n3. If you are trying to change your e-mail via the account recovery form, try to change your e-mail by logging in to your account."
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

### GET `/{item_id}/letters`

**Get Email Letters by Item ID**

Operation ID: `Managing.GetLetters`

Returns account letters.

> ❗️ If you receive a "retry_request" error, you should repeat the same request (up to a maximum of 100 times)

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `item_id` | path | integer | yes | Item id. |
| `limit` | query | integer (uint) | no | Number of letters to return.<br>_min: 10; max: 50_ |

**Responses**

**`200`** — Successful Response.

Schema: object

**`400`** — Error Response.

Schema: [ErrorModel](models.md#errormodel)

Example — Email not specified.:

```json
{
  "errors": [
    "Please enter a value for the required field 'email'."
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

Example — Letter not found.:

```json
{
  "errors": [
    "No letter was found in the {email} mail.\n1. Try sending the code again.\n2. Make sure you have linked this E-mail to your account.\n3. If you are trying to change your e-mail via the account recovery form, try to change your e-mail by logging in to your account."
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

### GET `/letters2`

**Get Email Letters**

Operation ID: `Managing.GetLetters2`

Returns account letters.

> ❗️ If you receive a "retry_request" error, you should repeat the same request (up to a maximum of 100 times)

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `email_password` | query | string | no | Email login data (email:password format). Required if both *email* and *password* are not provided. |
| `email` | query | string | no | Email. Required if *email_password* is not provided. |
| `password` | query | string | no | Password. Required if *email_password* is not provided. |
| `limit` | query | integer (uint) | no | Number of letters to return.<br>_min: 10; max: 50_ |

**Responses**

**`200`** — Successful Response.

Schema: object

**`400`** — Error Response.

Schema: [ErrorModel](models.md#errormodel)

Example — Email not specified.:

```json
{
  "errors": [
    "Please enter a value for the required field 'email'."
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

Example — Letter not found.:

```json
{
  "errors": [
    "No letter was found in the {email} mail.\n1. Try sending the code again.\n2. Make sure you have linked this E-mail to your account.\n3. If you are trying to change your e-mail via the account recovery form, try to change your e-mail by logging in to your account."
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

### GET `/{item_id}/mafile`

**Get Mafile**

Operation ID: `Managing.Steam.GetMafile`

Returns steam mafile.
> ❗️ This action is cancelling active account guarantee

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

Example — Authenticator not found.:

```json
{
  "errors": [
    "Authenticator is not added"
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

### POST `/{item_id}/mafile`

**Add Mafile**

Operation ID: `Managing.Steam.AddMafile`

Add a new Steam mafile to the account.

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

### DELETE `/{item_id}/mafile`

**Remove Mafile**

Operation ID: `Managing.Steam.RemoveMafile`

Remove steam mafile.
> ❗️ This will unlink the authenticator from the account and remove mafile from the item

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

Example — Authenticator not found.:

```json
{
  "errors": [
    "Authenticator is not added, deletion is not possible."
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

### GET `/{item_id}/guard-code`

**Get Mafile Confirmation Code**

Operation ID: `Managing.SteamMafileCode`

Gets confirmation code from MaFile (Only for Steam accounts).

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `item_id` | path | integer | yes | Item id. |

**Responses**

**`200`** — Successful Response.

Schema: [ConfirmationCodeModel](models.md#confirmationcodemodel)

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

Example — Authenticator not found.:

```json
{
  "errors": [
    "Authenticator is not added"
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

### POST `/{item_id}/confirm-sda`

**Confirm SDA**

Operation ID: `Managing.SteamSDA`

Confirm steam action. 

 Don't set **id** and **nonce** parameters to get list of available confirmation requests. 

> ❗️ This action is cancelling active account guarantee

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `item_id` | path | integer | yes | Item id. |

**Request body**

Content-Type: `application/json`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | integer | no | Confirmation id. (Required along with **nonce** if you want to confirm action). |
| `nonce` | integer | no | Confirmation nonce. (Required along with **id** if you want to confirm action). |

**Responses**

**`200`** — Successful Response.

Schema: object

**`400`** — Failed to confirm SDA.

Schema: [ErrorModel](models.md#errormodel)

Example — Failed to confirm SDA.:

```json
{
  "errors": [
    "Failed to confirm SDA."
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

### GET `/{item_id}/telegram-login-code`

**Get Telegram Confirmation Code**

Operation ID: `Managing.TelegramCode`

Gets confirmation code from Telegram.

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

### POST `/{item_id}/telegram-reset-authorizations`

**Telegram Reset Auth**

Operation ID: `Managing.TelegramResetAuth`

Resets Telegram authorizations.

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

### POST `/{item_id}/refuse-guarantee`

**Cancel Guarantee**

Operation ID: `Managing.RefuseGuarantee`

Cancel guarantee of account. It can be useful for account reselling.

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

### POST `/{item_id}/decline-video-recording`

**Decline Video Recording Request**

Operation ID: `Managing.DeclineVideoRecording`

Waiver of the requirement to record a video and any claims regarding this account.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `item_id` | path | integer | yes | Item id. |

**Request body**

Content-Type: `application/json`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `i_voluntarily_and_with_full_awareness_of_my_actions_waive_any_claims_regarding_this_item` | boolean | yes | You voluntarily and with full awareness of your actions waive any claims regarding this account. |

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

### POST `/{item_id}/check-guarantee`

**Check Guarantee**

Operation ID: `Managing.CheckGuarantee`

Checks the guarantee and cancels it if there are reasons to cancel it.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `item_id` | path | integer | yes | Item id. |

**Responses**

**`200`** — Successful Response.

Schema: object

**`400`** — There is no reason to cancel the warranty for this account

Schema: [ErrorModel](models.md#errormodel)

Example — No reason to cancel the warranty.:

```json
{
  "errors": [
    "There is no reason to cancel the warranty for this account"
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

### POST `/{item_id}/change-password`

**Change Password**

Operation ID: `Managing.ChangePassword`

Changes password of account.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `item_id` | path | integer | yes | Item id. |

**Request body**

Content-Type: `application/json`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `_cancel` | integer | no | Cancel change password recommendation. It will be helpful, if you don't want to change password and get login data.<br>_one of: `1`_ |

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

### GET `/{item_id}/temp-email-password`

**Get Temp Email Password**

Operation ID: `Managing.TempEmailPassword`

Gets password from temp email of account. After calling of this method, the guarantee will be cancelled and you cannot automatically resell account.
> ❗️ This action is cancelling active account guarantee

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

### POST `/{item_id}/tag`

**Add a Tag**

Operation ID: `Managing.Tag`

Adds a tag to the specified account.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `item_id` | path | integer | yes | Item id. |

**Request body**

Content-Type: `application/json`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `tag_id` | integer | yes | Tag ID. |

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

### DELETE `/{item_id}/tag`

**Remove a Tag**

Operation ID: `Managing.Untag`

Removes a tag from from the specified account.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `item_id` | path | integer | yes | Item id. |

**Request body**

Content-Type: `application/json`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `tag_id` | integer | yes | Tag ID. |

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

### POST `/{item_id}/public-tag`

**Add a Public Tag**

Operation ID: `Managing.PublicTag`

Adds a public tag to the specified account.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `item_id` | path | integer | yes | Item id. |

**Request body**

Content-Type: `application/json`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `tag_id` | integer | yes | Tag ID. |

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

### DELETE `/{item_id}/public-tag`

**Remove a Public Tag**

Operation ID: `Managing.PublicUntag`

Removes a public tag from the specified account.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `item_id` | path | integer | yes | Item id. |

**Request body**

Content-Type: `application/json`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `tag_id` | integer | yes | Tag ID. |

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

### POST `/{item_id}/star`

**Favorite**

Operation ID: `Managing.Favorite`

Adds account to favorites.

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

### DELETE `/{item_id}/star`

**Unfavorite**

Operation ID: `Managing.Unfavorite`

Delete account from favorites.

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

### POST `/{item_id}/stick`

**Stick Account**

Operation ID: `Managing.Stick`

Stick account in the top of search.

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

### DELETE `/{item_id}/stick`

**Unstick Account**

Operation ID: `Managing.Unstick`

Unstick account from the top of search.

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

### POST `/{item_id}/change-owner`

**Change Account Owner**

Operation ID: `Managing.Transfer`

Transfer account to another user.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `item_id` | path | integer | yes | Item id. |

**Request body**

Content-Type: `application/json`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `username` | string | yes | The username of the new account owner. |
| `secret_answer` | string | yes | Secret answer of your account. |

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
