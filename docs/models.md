# Data Models

Schemas referenced by request and response bodies. [Back to index](README.md)

## Index

- [ItemOriginModel](#itemoriginmodel)
- [DiscountModel](#discountmodel)
- [CategoryIDModel](#categoryidmodel)
- [UserModel](#usermodel)
- [TagsModel](#tagsmodel)
- [TagModel](#tagmodel)
- [BalanceModel](#balancemodel)
- [ExtraModel](#extramodel)
- [ConfirmationCodeModel](#confirmationcodemodel)
- [CurrencyModel](#currencymodel)
- [DatePeriodModel](#dateperiodmodel)
- [YesNoNoMatterScheme](#yesnonomatterscheme)
- [ItemListModel](#itemlistmodel)
- [ItemFromListModel](#itemfromlistmodel)
- [ItemModel](#itemmodel)
- [ItemIDModel](#itemidmodel)
- [InvoiceModel](#invoicemodel)
- [Resp_SystemInfo](#resp_systeminfo)
- [ErrorModel](#errormodel)
- [StatusModel](#statusmodel)
- [BulkSelection](#bulkselection)

## ItemOriginModel

Account origin.

Type: string

_one of: `brute`, `phishing`, `stealer`, `autoreg`, `personal`, `resale`, `dummy`, `self_registration`, `retrieve_via_support`_

---

## DiscountModel

Type: `object`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `category_id` | integer | yes |  |
| `discount_id` | integer | yes |  |
| `discount_percent` | integer | yes |  |
| `discount_user_id` | integer | yes |  |
| `max_price` | integer | yes |  |
| `min_price` | integer | yes |  |
| `user_id` | integer | yes |  |

---

## CategoryIDModel

Accounts category.

Type: integer

_one of: `1`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12`, `13`, `14`, `15`, `16`, `17`, `18`, `19`, `20`, `22`, `24`, `28`, `30`, `31`_

---

## UserModel

Type: `object`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `active_items_count` | integer | yes |  |
| `activity_visible` | boolean | yes |  |
| `age` | integer | yes |  |
| `balance` | string | yes |  |
| `balances` | array<object> | yes |  |
| `bump_item_period` | integer | yes |  |
| `can_edit` | boolean | yes |  |
| `can_follow` | boolean | yes |  |
| `can_ignore` | boolean | yes |  |
| `can_post_profile` | boolean | yes |  |
| `can_view_profile` | boolean | yes |  |
| `can_view_profile_posts` | boolean | yes |  |
| `can_warn` | boolean | yes |  |
| `contest_count` | integer | yes |  |
| `conv_welcome_message` | string | yes |  |
| `convertedBalance` | integer | yes |  |
| `convertedDeposit` | integer | yes |  |
| `convertedHold` | integer | yes |  |
| `currency` | string | yes |  |
| `currencyPhrase` | string | yes |  |
| `custom_account_download_format` | string | yes |  |
| `custom_fields` | object | yes |  |
| `custom_title` | string | yes |  |
| `deposit` | integer | yes |  |
| `dob` | object | yes |  |
| `feedback_data` | object | yes |  |
| `hold` | string | yes |  |
| `homepage` | string | yes |  |
| `imap_data` | object | yes |  |
| `is_admin` | boolean | yes |  |
| `is_banned` | boolean | yes |  |
| `is_followed` | boolean | yes |  |
| `is_ignored` | boolean | yes |  |
| `is_moderator` | boolean | yes |  |
| `is_staff` | boolean | yes |  |
| `is_super_admin` | boolean | yes |  |
| `joined_date` | integer | yes |  |
| `last_activity` | integer | yes |  |
| `like2_count` | integer | yes |  |
| `like_count` | integer | yes |  |
| `location` | string | yes |  |
| `market_custom_title` | string | yes |  |
| `max_discount_percent` | integer | yes |  |
| `message_count` | integer | yes |  |
| `paid_mail_left` | integer | yes |  |
| `public_tags` | array<object> | yes |  |
| `register_date` | integer | yes |  |
| `rendered` | object | yes |  |
| `restore_count` | integer | yes |  |
| `restore_data` | object | yes |  |
| `short_link` | string | yes |  |
| `sold_items_count` | integer | yes |  |
| `tags` | [TagsModel](models.md#tagsmodel) | yes |  |
| `telegram_client` | object | yes |  |
| `trophy_points` | integer | yes |  |
| `user_allow_ask_discount` | boolean | yes |  |
| `user_id` | integer | yes |  |
| `user_title` | string | yes |  |
| `username` | string | yes |  |
| `view_url` | string | yes |  |
| `visible` | boolean | yes |  |
| `warning_points` | integer | yes |  |

---

## TagsModel

Type: array of [TagModel](models.md#tagmodel)

---

## TagModel

Type: `object`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `tag_id` | integer | yes |  |
| `title` | string | yes |  |
| `isDefault` | boolean | yes |  |
| `forOwnedAccountsOnly` | boolean | yes |  |
| `bc` | string | yes |  |

---

## BalanceModel

Type: `object`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `balance` | string | yes |  |
| `balance_id` | integer | yes |  |
| `custom_title` | any | yes |  |
| `fullTitle` | string | yes |  |
| `merchant_id` | integer | yes |  |
| `title` | string | yes |  |
| `type` | string | yes |  |
| `user_id` | integer | yes |  |

---

## ExtraModel

Type: `object`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `proxy` | string | no | Proxy line format ip:port:user:pass (prioritize over proxy_id parameter). |
| `close_item` | boolean | no | If set, the item will be closed **item_state = closed**. |
| `region` | string | no | Region. Required if you want to upload WoT account. Optional if you want to upload miHoYo or Riot account. |
| `service` | string | no | Service. Required if you want to upload VPN, gift or LLM.<br>_one of: `windscribeVPN`, `tunnelbearVPN`, `vanishVPN`, `mullvadVPN`, `PIAVPN`, `AdguardVPN`, `pureVPN`, `ultraVPN`, `cyberghostVPN`, `vyprVPN`, `hotspotShieldVPN`, `planetVPN`, `telegram`, `discord`, `discord_trial`, `chatgpt`, `claude`, `cursor`, `grok`_ |
| `system` | string | no | Supercell system. Required if you want to upload Supercell account.<br>_one of: `laser`, `scroll`, `magic`_ |
| `confirmationCode` | string | no | Code from email (in case of problems). Optional if you want to upload Supercell account. |
| `cookies` | string | no | Cookies. Required if you want to upload Fortnite, Epic Games, Social Club, Instagram, TikTok or Cursor account. |
| `login_without_cookies` | boolean | no | Login without cookies. Optional if you want to upload Instagram account. |
| `cookie_login` | boolean | no | Cookie login. Optional. Used only if you want to upload TikTok account. |
| `mfa_file` | string | no | Steam mafile. Optional. Used only if you want to upload Steam account. |
| `dota2_mmr` | integer | no | Dota 2 MMR. Optional. Used only if you want to upload Steam account. |
| `uplay_games` | boolean | no | Select this game (Far Cry, R6S, etc) if it can be played on a selling account. Optional. Used only if you want to upload Steam account. |
| `ea_games` | boolean | no | Select this game (FIFA, Battlefield, etc) if it can be played on a selling account. Optional. Used only if you want to upload Steam account. |
| `ark` | boolean | no | Select this game (ARK: Survival Evolved) if it can be played on a selling account. Optional. Used only if you want to upload Steam account. |
| `ark_ascended` | boolean | no | Select this game (ARK: Survival Ascended) if it can be played on a selling account. Optional. Used only if you want to upload Steam account. |
| `warframe` | boolean | no | Select this game (Warframe) if it can be played on a selling account. Optional. Used only if you want to upload Steam account. |
| `the_quarry` | boolean | no | Select this game (The Quarry *No Trial*) if it can be played on a selling account. Optional. Used only if you want to upload Steam account. |
| `brawlhalla` | boolean | no | Select this game (Brawlhalla) if it can be played on a selling account. Optional. Used only if you want to upload Steam account. |
| `genshin_currency` | integer | no | Genshin Impact Primogems count. Optional. Used only if you want to upload miHoYo account. |
| `honkai_currency` | integer | no | Honkai Star Rail Stellar Jade count. Optional. Used only if you want to upload miHoYo account. |
| `zenless_currency` | integer | no | Zenless Zone Zero Polychrome count. Optional. Used only if you want to upload miHoYo account. |
| `password` | string | no | Telegram 2FA Password. Optional. Used only if you want to upload Telegram account. |
| `telegramClient` | string | no | Telegram client. Optional. Used only if you want to upload Telegram account. |
| `telegramJson` | string | no | Contents of session.json file. Optional. Used only if you want to upload Telegram account. |
| `checkChannels` | boolean | no | Check channels. Optional. Used only if you want to upload Telegram account. |
| `checkSpam` | boolean | no | Check spam. Optional. Used only if you want to upload Telegram account. |
| `checkHypixelBan` | boolean | no | Check ban on Hypixel. Optional. Used only if you want to upload Minecraft account. |

---

## ConfirmationCodeModel

Type: `object`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `item` | [ItemModel](models.md#itemmodel) | yes |  |
| `codeData` | object | yes |  |

---

## CurrencyModel

Type: string

_one of: `rub`, `uah`, `kzt`, `byn`, `usd`, `eur`, `gbp`, `cny`, `try`, `jpy`, `brl`_

---

## DatePeriodModel

In what notation is time measured.

Type: string

_one of: `day`, `month`, `year`_

---

## YesNoNoMatterScheme

Type: string

_one of: `yes`, `no`, `nomatter`_

---

## ItemListModel

Type: `object`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `items` | array<[ItemFromListModel](models.md#itemfromlistmodel)> | yes |  |
| `totalItems` | integer | yes |  |
| `totalItemsPrice` | any | yes |  |
| `hasNextPage` | boolean | yes |  |
| `perPage` | integer | yes |  |
| `page` | integer | yes |  |
| `searchUrl` | string | yes |  |
| `stickyItems` | array<[ItemFromListModel](models.md#itemfromlistmodel)> | yes |  |
| `system_info` | [Resp_SystemInfo](models.md#resp_systeminfo) | yes |  |

---

## ItemFromListModel

Type: `object`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `item_id` | integer | no | _default: `0`_ |
| `item_state` | string | no | _default: `active`_ |
| `category_id` | integer | no | _default: `0`_ |
| `published_date` | integer | no | _default: `0`_ |
| `title` | string | no | _default: `Title`_ |
| `description` | string | no | _default: `Description`_ |
| `price` | integer | no | _default: `0`_ |
| `update_stat_date` | integer | no | _default: `0`_ |
| `refreshed_date` | integer | no | _default: `0`_ |
| `view_count` | integer | no | _default: `0`_ |
| `is_sticky` | integer | no | _default: `0`_ |
| `item_origin` | string | no | _default: `string`_ |
| `extended_guarantee` | integer | no | _default: `0`_ |
| `nsb` | integer | no | _default: `0`_ |
| `allow_ask_discount` | integer | no | _default: `0`_ |
| `title_en` | string | no | _default: `Title EN`_ |
| `description_en` | string | no | _default: `Description EN`_ |
| `item_domain` | string | no | _default: `string`_ |
| `resale_item_origin` | string | no | _default: `string`_ |
| `isIgnored` | integer | no | _default: `0`_ |
| `guarantee` | boolean | no | _default: `null`_ |
| `canViewLoginData` | boolean | no | _default: `false`_ |
| `canUpdateItemStats` | boolean | no | _default: `false`_ |
| `canViewEmailLoginData` | boolean | no | _default: `false`_ |
| `showGetEmailCodeButton` | boolean | no | _default: `false`_ |
| `canOpenItem` | boolean | no | _default: `false`_ |
| `canCloseItem` | boolean | no | _default: `false`_ |
| `canEditItem` | boolean | no | _default: `false`_ |
| `canDeleteItem` | boolean | no | _default: `false`_ |
| `canStickItem` | boolean | no | _default: `false`_ |
| `canUnstickItem` | boolean | no | _default: `false`_ |
| `bumpSettings` | object | no |  |
| `canBumpItem` | boolean | no | _default: `false`_ |
| `canBuyItem` | boolean | no | _default: `false`_ |
| `rub_price` | integer | no | _default: `0`_ |
| `price_currency` | string | no | _default: `rub`_ |
| `canValidateAccount` | boolean | no | _default: `false`_ |
| `canResellItemAfterPurchase` | boolean | no | _default: `false`_ |
| `canViewAccountLink` | boolean | no | _default: `false`_ |
| `itemOriginPhrase` | string | no | _default: `string`_ |
| `tags` | array<string> | no |  |
| `note_text` | string | no | _default: `null`_ |
| `description_html` | string | no | _default: `Description HTML`_ |
| `description_html_en` | string | no | _default: `Description HTML EN`_ |
| `seller` | object | no |  |

---

## ItemModel

Type: `object`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `item_id` | integer | yes |  |
| `item_state` | string | yes |  |
| `category_id` | integer | yes |  |
| `published_date` | integer | yes |  |
| `title` | string | yes |  |
| `description` | string | yes |  |
| `price` | integer | yes |  |
| `update_stat_date` | integer | yes |  |
| `refreshed_date` | integer | yes |  |
| `edit_date` | integer | yes |  |
| `pending_deletion_date` | integer | yes |  |
| `view_count` | integer | yes |  |
| `is_sticky` | integer | yes |  |
| `item_origin` | string | yes |  |
| `extended_guarantee` | integer | yes |  |
| `nsb` | integer | yes |  |
| `allow_ask_discount` | integer | yes |  |
| `title_en` | string | yes |  |
| `description_en` | string | yes |  |
| `email_type` | string | yes |  |
| `email_provider` | string | yes |  |
| `item_domain` | string | yes |  |
| `resale_item_origin` | string | yes |  |
| `auto_bump_period` | integer | yes |  |
| `guarantee_duration` | integer | yes |  |
| `rub_price` | integer | yes |  |
| `discount` | boolean | yes |  |
| `feedback_data` | string | yes |  |
| `max_discount_percent` | integer | yes |  |
| `priceWithSellerFee` | number | yes |  |
| `category` | object | yes |  |
| `guarantee` | object | yes |  |
| `canViewLoginData` | boolean | yes |  |
| `canViewTempEmail` | boolean | yes |  |
| `canUpdateItemStats` | boolean | yes |  |
| `canReportItem` | boolean | yes |  |
| `canViewItemViews` | boolean | yes |  |
| `canManagePublicTag` | boolean | yes |  |
| `canViewEmailLoginData` | boolean | yes |  |
| `copyFormatData` | object | yes |  |
| `showGetEmailCodeButton` | boolean | yes |  |
| `canOpenItem` | boolean | yes |  |
| `canCloseItem` | boolean | yes |  |
| `canEditItem` | boolean | yes |  |
| `canDeleteItem` | boolean | yes |  |
| `canStickItem` | boolean | yes |  |
| `canUnstickItem` | boolean | yes |  |
| `canBumpItem` | boolean | yes |  |
| `canNotBumpItemReason` | string | yes |  |
| `canAutoBump` | boolean | yes |  |
| `buyer` | object | yes |  |
| `isPersonalAccount` | boolean | yes |  |
| `canBuyItem` | boolean | yes |  |
| `price_currency` | string | yes |  |
| `priceWithSellerFeeLabel` | string | yes |  |
| `canValidateAccount` | boolean | yes |  |
| `canResellItem` | boolean | yes |  |
| `canViewAccountLink` | boolean | no |  |
| `accountLinks` | array<object> | yes |  |
| `accountLink` | string | yes |  |
| `imagePreviewLinks` | object | yes |  |
| `emailLoginUrl` | string | yes |  |
| `canChangePassword` | boolean | yes |  |
| `canChangeEmailPassword` | boolean | yes |  |
| `uniqueKeyExists` | boolean | yes |  |
| `itemOriginPhrase` | string | yes |  |
| `sold_items_category_count` | integer | yes |  |
| `restore_items_category_count` | integer | yes |  |
| `tags` | array<any> | yes |  |
| `public_tag` | object | yes |  |
| `note_text` | string | yes |  |
| `descriptionHtml` | string | yes |  |
| `descriptionEnHtml` | string | yes |  |
| `descriptionPlain` | string | yes |  |
| `descriptionEnPlain` | string | yes |  |
| `seller` | object | yes |  |

---

## ItemIDModel

Item id.

Type: integer

---

## InvoiceModel

Type: `object`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `additional_data` | string | yes |  |
| `amount` | integer | yes |  |
| `comment` | string | yes |  |
| `expires_at` | integer | yes |  |
| `invoice_date` | integer | yes |  |
| `invoice_id` | integer | yes |  |
| `is_test` | boolean | yes |  |
| `merchant_id` | integer | yes |  |
| `paid_date` | integer | yes |  |
| `payer_user_id` | integer | yes |  |
| `payment_id` | string | yes |  |
| `resend_attempts` | integer | yes |  |
| `status` | string | yes |  |
| `url` | string | yes |  |
| `url_callback` | string | yes |  |
| `url_success` | string | yes |  |
| `user_id` | integer | yes |  |

---

## Resp_SystemInfo

Type: `object`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `rate_limit` | object | yes |  |
| `visitor_id` | integer | yes |  |
| `time` | integer | yes |  |
| `log_id` | integer | yes |  |

---

## ErrorModel

Type: `object`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `errors` | array<string> | no |  |
| `system_info` | [Resp_SystemInfo](models.md#resp_systeminfo) | no |  |

---

## StatusModel

Type: `object`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `status` | string | yes | _default: `ok`_ |
| `message` | string | yes |  |
| `system_info` | [Resp_SystemInfo](models.md#resp_systeminfo) | yes |  |

---

## BulkSelection

_One of the following:_

_Variant 1 — BulkSelection by item_ids_

Type: `object`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `item_ids` | array<integer> | yes | Array of item IDs.<br>_minItems: 1; maxItems: 5000_ |

_Variant 2 — BulkSelection by search and destination_

Type: `object`

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `search` | string | yes | Search string. |
| `destination` | string | yes | Destination context.<br>_one of: ``, `cart`, `fave`, `orders`_ |

---
