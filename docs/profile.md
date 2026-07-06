# Profile

2 endpoint(s). [Back to index](README.md)

## Endpoints

- [GET /me](#get-me) — Get Profile
- [PUT /me](#put-me) — Edit Market Settings

### GET `/me`

**Get Profile**

Operation ID: `Profile.Get`

Displays info about your profile.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `fields_include` | query | array<string> | no | List of hidden fields to include.<br>_items one of: `*`, `searchHistory`, `savedSearch`_ |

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

### PUT `/me`

**Edit Market Settings**

Operation ID: `Profile.Edit`

Change settings about your profile on the market.

Requires authentication. Scope: `market`

**Parameters**

_No parameters._

**Request body**

Content-Type: `application/json`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `user` | object | no |  |
| `option` | object | no |  |
| `allow_accept_accounts` | array<string> | no | Usernames who can transfer market accounts to you. Separate values with a comma. |
| `telegram_api_id` | string | no | Telegram api id. |
| `telegram_api_hash` | string | no | Telegram api hash. |
| `telegram_device_model` | string | no | Telegram device model. |
| `telegram_system_version` | string | no | Telegram system version. |
| `telegram_app_version` | string | no | Telegram app version. |
| `telegram_lang_pack` | string | no | Telegram lang pack. |
| `telegram_lang_code` | string | no | Telegram lang code. |
| `telegram_system_lang_code` | string | no | Telegram system lang code. |
| `clear_telegram_client` | boolean | no | Clear Telegram data. |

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
