# Accounts list

6 endpoint(s). [Back to index](README.md)

## Endpoints

- [GET /user/items](#get-useritems) — Get All User Accounts
- [GET /user/orders](#get-userorders) — Get All Purchased Accounts
- [GET /user/item-states](#get-useritem-states) — Get User Items States
- [GET /user/{type}/download](#get-usertypedownload) — Download Accounts Data
- [GET /fave](#get-fave) — Get All Favourites Accounts
- [GET /viewed](#get-viewed) — Get All Viewed Accounts

### GET `/user/items`

**Get All User Accounts**

Operation ID: `List.User`

Displays a list of user accounts.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `user_id` | query | integer | no | User id. |
| `category_id` | query | [CategoryIDModel](models.md#categoryidmodel) | no | Accounts category. |
| `page` | query | integer | no | The number of the page to display results from.<br>_min: 1_ |
| `show` | query | string | no | Account status.<br>_one of: `stickied`, `discount_request`, `in_buyers_favorites`, `active`, `paid`, `closed`, `deleted`, `awaiting`, `pre_active`, `pre_upload`, `pending_deletion`, `closed_inactive`, `auto_bump`_ |
| `delete_reason` | query | string | no | Delete reason. (Only if **show** is set to **deleted**) |
| `title` | query | string | no | The word or words contained in the account title. |
| `pmin` | query | number | no | Minimal price of account (Inclusive).<br>_min: 0.01_ |
| `pmax` | query | number | no | Maximum price of account (Inclusive).<br>_min: 0.01_ |
| `login` | query | string | no | Login. |
| `origin[]` | query | string | no | List of account origins.<br>_one of: `brute`, `phishing`, `stealer`, `autoreg`, `personal`, `resale`, `dummy`, `self_registration`, `retrieve_via_support`_ |
| `not_origin[]` | query | array<[ItemOriginModel](models.md#itemoriginmodel)> | no | List of account origins that won't be included.<br>_unique items_ |
| `order_by` | query | string | no | Order by.<br>_one of: `price_to_up`, `price_to_down`, `pdate_to_down`, `pdate_to_up`, `pdate_to_down_upload`, `pdate_to_up_upload`, `edate_to_up`, `edate_to_down`, `ddate_to_up`, `ddate_to_down`, `auto_buy_diff_to_up`, `auto_buy_diff_to_down`_ |
| `sb` | query | boolean | no | Sold before. |
| `sb_by_me` | query | boolean | no | Sold by me before. |
| `nsb` | query | boolean | no | Not sold before. |
| `nsb_by_me` | query | boolean | no | Not sold by me before. |
| `username` | query | string | no | Username of buyer. (If **show** is **paid**) |
| `published_startDate` | query | string | no | Start date for filtering by publication date. |
| `published_endDate` | query | string | no | End date for filtering by publication date. |
| `filter_by_published_date` | query | boolean | no | Enable filtering by publication date. |
| `paid_startDate` | query | string | no | Start date for filtering by buyer operation date. |
| `paid_endDate` | query | string | no | End date for filtering by buyer operation date. |
| `filter_by_buyer_operation_date` | query | boolean | no | Enable filtering by buyer operation date. |
| `delete_startDate` | query | string | no | Start date for filtering by deletion date. |
| `delete_endDate` | query | string | no | End date for filtering by deletion date. |
| `filter_by_delete_date` | query | boolean | no | Enable filtering by deletion date. |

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

### GET `/user/orders`

**Get All Purchased Accounts**

Operation ID: `List.Orders`

Displays a list of purchased accounts.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `user_id` | query | integer | no | User id. |
| `category_id` | query | [CategoryIDModel](models.md#categoryidmodel) | no | Accounts category. |
| `page` | query | integer | no | The number of the page to display results from.<br>_min: 1_ |
| `show` | query | string | no | Account status.<br>_one of: `stickied`, `discount_request`, `in_buyers_favorites`, `active`, `paid`, `closed`, `deleted`, `awaiting`, `pre_active`, `pre_upload`, `pending_deletion`, `closed_inactive`, `auto_bump`_ |
| `title` | query | string | no | The word or words contained in the account title. |
| `pmin` | query | number | no | Minimal price of account (Inclusive).<br>_min: 0.01_ |
| `pmax` | query | number | no | Maximum price of account (Inclusive).<br>_min: 0.01_ |
| `login` | query | string | no | Login. |
| `origin[]` | query | string | no | List of account origins.<br>_one of: `brute`, `phishing`, `stealer`, `autoreg`, `personal`, `resale`, `dummy`, `self_registration`, `retrieve_via_support`_ |
| `not_origin[]` | query | array<[ItemOriginModel](models.md#itemoriginmodel)> | no | List of account origins that won't be included.<br>_unique items_ |
| `order_by` | query | string | no | Order by.<br>_one of: `price_to_up`, `price_to_down`, `pdate_to_down`, `pdate_to_up`, `pdate_to_down_upload`, `pdate_to_up_upload`, `edate_to_up`, `edate_to_down`, `ddate_to_up`, `ddate_to_down`, `auto_buy_diff_to_up`, `auto_buy_diff_to_down`_ |
| `sb` | query | boolean | no | Sold before. |
| `sb_by_me` | query | boolean | no | Sold by me before. |
| `nsb` | query | boolean | no | Not sold before. |
| `nsb_by_me` | query | boolean | no | Not sold by me before. |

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

### GET `/user/item-states`

**Get User Items States**

Operation ID: `List.States`

Returns the states of user items.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `user_id` | query | integer \| string | no | User ID. |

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

### GET `/user/{type}/download`

**Download Accounts Data**

Operation ID: `List.Download`

Download accounts data in the specified format.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `type` | path | string | yes | The type of account list to download.<br>_one of: `items`, `orders`_ |
| `format` | query | string | no | Format of the downloaded accounts.<br>_one of: `short`, `custom`, `mfa_file_steam_id`, `mfa_file_login`_ |
| `custom_format` | query | string | no | Custom format string for download. (Required if **format** is set to **custom**) |
| `category_id` | query | [CategoryIDModel](models.md#categoryidmodel) | no | Accounts category. |
| `page` | query | integer | no | The number of the page to display results from.<br>_min: 1_ |
| `show` | query | string | no | Account status.<br>_one of: `stickied`, `discount_request`, `in_buyers_favorites`, `active`, `paid`, `closed`, `deleted`, `awaiting`, `pre_active`, `pre_upload`, `pending_deletion`, `closed_inactive`, `auto_bump`_ |
| `delete_reason` | query | string | no | Delete reason. (Only if **show** is set to **deleted**) |
| `title` | query | string | no | The word or words contained in the account title. |
| `pmin` | query | number | no | Minimal price of account (Inclusive).<br>_min: 0.01_ |
| `pmax` | query | number | no | Maximum price of account (Inclusive).<br>_min: 0.01_ |
| `origin[]` | query | string | no | List of account origins.<br>_one of: `brute`, `phishing`, `stealer`, `autoreg`, `personal`, `resale`, `dummy`, `self_registration`, `retrieve_via_support`_ |
| `not_origin[]` | query | array<[ItemOriginModel](models.md#itemoriginmodel)> | no | List of account origins that won't be included.<br>_unique items_ |
| `order_by` | query | string | no | Order by.<br>_one of: `price_to_up`, `price_to_down`, `pdate_to_down`, `pdate_to_up`, `pdate_to_down_upload`, `pdate_to_up_upload`, `edate_to_up`, `edate_to_down`, `ddate_to_up`, `ddate_to_down`, `auto_buy_diff_to_up`, `auto_buy_diff_to_down`_ |
| `sb` | query | boolean | no | Sold before. |
| `sb_by_me` | query | boolean | no | Sold by me before. |
| `nsb` | query | boolean | no | Not sold before. |
| `nsb_by_me` | query | boolean | no | Not sold by me before. |
| `username` | query | string | no | Username of buyer. (If **show** is **paid**) |
| `published_startDate` | query | string | no | Start date for filtering by publication date. |
| `published_endDate` | query | string | no | End date for filtering by publication date. |
| `filter_by_published_date` | query | boolean | no | Enable filtering by publication date. |
| `paid_startDate` | query | string | no | Start date for filtering by buyer operation date. |
| `paid_endDate` | query | string | no | End date for filtering by buyer operation date. |
| `filter_by_buyer_operation_date` | query | boolean | no | Enable filtering by buyer operation date. |
| `delete_startDate` | query | string | no | Start date for filtering by deletion date. |
| `delete_endDate` | query | string | no | End date for filtering by deletion date. |
| `filter_by_delete_date` | query | boolean | no | Enable filtering by deletion date. |

**Responses**

**`200`** — Successful Response.

**`400`** — Error Response.

Schema: [ErrorModel](models.md#errormodel)

Example — Can't download Telegram formats.:

```json
{
  "error": [
    "Downloading TData / .session via API is not supported."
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

### GET `/fave`

**Get All Favourites Accounts**

Operation ID: `List.Favorites`

Displays a list of favourites accounts.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `page` | query | integer | no | The number of the page to display results from.<br>_min: 1_ |
| `show` | query | string | no | Account status.<br>_one of: `stickied`, `discount_request`, `in_buyers_favorites`, `active`, `paid`, `closed`, `deleted`, `awaiting`, `pre_active`, `pre_upload`, `pending_deletion`, `closed_inactive`, `auto_bump`_ |
| `title` | query | string | no | The word or words contained in the account title. |
| `pmin` | query | number | no | Minimal price of account (Inclusive).<br>_min: 0.01_ |
| `pmax` | query | number | no | Maximum price of account (Inclusive).<br>_min: 0.01_ |
| `origin[]` | query | string | no | List of account origins.<br>_one of: `brute`, `phishing`, `stealer`, `autoreg`, `personal`, `resale`, `dummy`, `self_registration`, `retrieve_via_support`_ |
| `not_origin[]` | query | array<[ItemOriginModel](models.md#itemoriginmodel)> | no | List of account origins that won't be included.<br>_unique items_ |
| `order_by` | query | string | no | Order by.<br>_one of: `price_to_up`, `price_to_down`, `pdate_to_down`, `pdate_to_up`, `pdate_to_down_upload`, `pdate_to_up_upload`, `edate_to_up`, `edate_to_down`, `ddate_to_up`, `ddate_to_down`, `auto_buy_diff_to_up`, `auto_buy_diff_to_down`_ |
| `sb` | query | boolean | no | Sold before. |
| `sb_by_me` | query | boolean | no | Sold by me before. |
| `nsb` | query | boolean | no | Not sold before. |
| `nsb_by_me` | query | boolean | no | Not sold by me before. |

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

### GET `/viewed`

**Get All Viewed Accounts**

Operation ID: `List.Viewed`

Displays a list of viewed accounts.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `page` | query | integer | no | The number of the page to display results from.<br>_min: 1_ |
| `show` | query | string | no | Account status.<br>_one of: `stickied`, `discount_request`, `in_buyers_favorites`, `active`, `paid`, `closed`, `deleted`, `awaiting`, `pre_active`, `pre_upload`, `pending_deletion`, `closed_inactive`, `auto_bump`_ |
| `title` | query | string | no | The word or words contained in the account title. |
| `pmin` | query | number | no | Minimal price of account (Inclusive).<br>_min: 0.01_ |
| `pmax` | query | number | no | Maximum price of account (Inclusive).<br>_min: 0.01_ |
| `origin[]` | query | string | no | List of account origins.<br>_one of: `brute`, `phishing`, `stealer`, `autoreg`, `personal`, `resale`, `dummy`, `self_registration`, `retrieve_via_support`_ |
| `not_origin[]` | query | array<[ItemOriginModel](models.md#itemoriginmodel)> | no | List of account origins that won't be included.<br>_unique items_ |
| `order_by` | query | string | no | Order by.<br>_one of: `price_to_up`, `price_to_down`, `pdate_to_down`, `pdate_to_up`, `pdate_to_down_upload`, `pdate_to_up_upload`, `edate_to_up`, `edate_to_down`, `ddate_to_up`, `ddate_to_down`, `auto_buy_diff_to_up`, `auto_buy_diff_to_down`_ |
| `sb` | query | boolean | no | Sold before. |
| `sb_by_me` | query | boolean | no | Sold by me before. |
| `nsb` | query | boolean | no | Not sold before. |
| `nsb_by_me` | query | boolean | no | Not sold by me before. |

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
