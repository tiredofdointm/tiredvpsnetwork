# Category Search

25 endpoint(s). [Back to index](README.md)

## Endpoints

- [GET /](#get-) — Get Last Accounts
- [GET /steam](#get-steam) — Steam
- [GET /fortnite](#get-fortnite) — Fortnite
- [GET /mihoyo](#get-mihoyo) — miHoYo
- [GET /riot](#get-riot) — Riot
- [GET /telegram](#get-telegram) — Telegram
- [GET /supercell](#get-supercell) — Supercell
- [GET /ea](#get-ea) — EA (Origin)
- [GET /world-of-tanks](#get-world-of-tanks) — World of Tanks
- [GET /wot-blitz](#get-wot-blitz) — WoT Blitz
- [GET /gifts](#get-gifts) — Gifts
- [GET /epicgames](#get-epicgames) — Epic Games
- [GET /escape-from-tarkov](#get-escape-from-tarkov) — Escape from Tarkov
- [GET /socialclub](#get-socialclub) — Social Club
- [GET /uplay](#get-uplay) — Uplay
- [GET /discord](#get-discord) — Discord
- [GET /tiktok](#get-tiktok) — TikTok
- [GET /instagram](#get-instagram) — Instagram
- [GET /battlenet](#get-battlenet) — BattleNet
- [GET /llm](#get-llm) — LLM
- [GET /vpn](#get-vpn) — VPN
- [GET /roblox](#get-roblox) — Roblox
- [GET /warface](#get-warface) — Warface
- [GET /minecraft](#get-minecraft) — Minecraft
- [GET /hytale](#get-hytale) — Hytale

### GET `/`

**Get Last Accounts**

Operation ID: `Category.All`

Displays a list of latest accounts.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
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

### GET `/steam`

**Steam**

Operation ID: `Category.Steam`

Displays a list of accounts in a specific category according to your parameters.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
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
| `email_type[]` | query | array<string> | no | Email type.<br>_unique items; items one of: `autoreg`, `native`, `no`, `no_market`_ |
| `email_provider[]` | query | array<string> | no | Email provider.<br>_unique items; items one of: `other`, `rambler`, `outlook`, `firstmail`, `notletters`, `mail_ru`_ |
| `not_email_provider[]` | query | string | no | Email provider.<br>_one of: `other`, `rambler`, `outlook`, `firstmail`, `notletters`, `mail_ru`; unique items_ |
| `parse_same_item_ids` | query | boolean | no | Parse same item ids. |
| `item_domain` | query | string | no | Domain of native/autoreg email. |
| `game[]` | query | array<integer> | no | List of games. |
| `hours_played` | query | object | no | List of minimum hours played by game. |
| `hours_played_max` | query | object | no | List of maximum hours played by game. |
| `eg` | query | integer | no | Guarantee type.<br>_one of: `-1`, `0`, `1`_ |
| `vac[]` | query | array<integer> | no | List of VAC bans by game. |
| `vac_skip_game_check` | query | boolean | no | Don't check game existence while checking for vac. |
| `rt` | query | string | no | Has community ban.<br>_one of: `yes`, `no`, `nomatter`; default: `no`_ |
| `trade_ban` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Has lifetime trade ban. |
| `trade_limit` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Has temporary trade limit. |
| `daybreak` | query | integer | no | Number of days the account has been offline.<br>_min: 0_ |
| `limit` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Has 5 $ limit. |
| `mafile` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Has .mafile (Steam Guard Authenticator). |
| `reg` | query | integer | no | How old is the account.<br>_min: 0_ |
| `reg_period` | query | string | no | In what notation is time measured.<br>_one of: `day`, `month`, `year`_ |
| `lmin` | query | integer | no | Minimum level.<br>_min: 0_ |
| `lmax` | query | integer | no | Maximum level.<br>_min: 0_ |
| `rmin` | query | integer | no | Minimum rank in CS2 Matchmaking.<br>_min: 1; max: 18_ |
| `rmax` | query | integer | no | Maximum rank in CS2 Matchmaking.<br>_min: 1; max: 18_ |
| `wingman_rmin` | query | integer | no | Minimum rank in CS2 Wingman.<br>_min: 1; max: 18_ |
| `wingman_rmax` | query | integer | no | Maximum rank in CS2 Wingman.<br>_min: 1; max: 18_ |
| `no_vac` | query | boolean | no | Has no VAC ban. |
| `mm_ban` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Has CS2 Matchmaking ban. |
| `balance_min` | query | integer | no | Minimum balance.<br>_min: 0_ |
| `balance_max` | query | integer | no | Maximum balance.<br>_min: 0_ |
| `inv_game` | query | integer | no | Game ID to check inventory price. |
| `inv_min` | query | number | no | Minimum inventory price for game.<br>_min: 0_ |
| `inv_max` | query | number | no | Maximum inventory price for game.<br>_min: 0_ |
| `friends_min` | query | integer | no | Minimum number of friends.<br>_min: 0_ |
| `friends_max` | query | integer | no | Maximum number of friends.<br>_min: 0_ |
| `gmin` | query | integer | no | Minimum number of games.<br>_min: 0_ |
| `gmax` | query | integer | no | Maximum number of games.<br>_min: 0_ |
| `win_count_min` | query | integer | no | Minimum number of wins.<br>_min: 0_ |
| `win_count_max` | query | integer | no | Maximum number of wins.<br>_min: 0_ |
| `medal_id[]` | query | array<integer> | no | List of medal IDs.<br>_items one of: `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12`, `13`, `14`, `15`, `16`, `17`, `18`, `19`, `20`, `21`, `22`, `23`, `24`, `25`, `26`, `27`, `28`, `29`, `30`, `31`, `32`, `33`, `34`, `35`, `36`, `37`, `38`, `39`, `40`, `41`, `42`, `43`, `44`, `45`, `46`, `47`, `48`, `49`, `50`, `51`, `52`, `53`, `99`, `100`, `101`, `102`, `103`, `104`, `105`, … and 125 more_ |
| `medal_operator_or` | query | boolean | no | Search for medals using "OR" instead of "AND". |
| `medal_min` | query | integer | no | Minimum number of medals.<br>_min: 0_ |
| `medal_max` | query | integer | no | Maximum number of medals.<br>_min: 0_ |
| `gift[]` | query | array<string> | no | List of gifts.<br>_items one of: `//N.P.P.D. RUSH//- The milk of Ultraviolet_cis`, `1... 2... 3... KICK IT! (Drop That Beat Like an Ugly Baby)`, `100 Asian Cats Deluxe Edition`, `100% Orange Juice`, `100% Orange Juice_cis`, `12 Labours of Hercules`, `12 Labours of Hercules II: The Cretan Bull`, `12 Labours of Hercules II: The Cretan Bull_cis`, `12 Labours of Hercules III: Girl Power`, `12 Labours of Hercules III: Girl Power_cis`, `12 Labours of Hercules_cis`, `16bit Trader`, `6.0`, `7 Days Blood Moons`, `7 Days to Die`, `7 Days to Die_cis`, `8-Bit Hordes - Soundtrack`, `8BitBoy™`, `911 Operator`, `99 Levels to Hell Soundtrack`, `99 Levels to Hell Soundtrack_cis`, `A Druid's Duel`, `A Game About Digging A Hole`, `A Game About Digging A Hole™`, `A Game of Dwarves`, `A Gay Love Story About Gay Love`, `A Mass of Dead`, `A New Beginning - Final Cut`, `A New Beginning - Final Cut_cis`, `A Short Hike`, `A Story About My Uncle`, `A Total War Saga: FALL OF THE SAMURAI`, `A Valley Without Wind 1 &amp; 2`, `A Way Out`, `A Year Of Rain 2Pack Gift`, `A.R.E.S.: Berzerker Suit`, `ACE COMBAT™ 7: SKIES UNKNOWN`, `AI2U: With You 'Til The End`, `AMOK`, `ARC Raiders`, `ARK: Genesis Season Pass`, `ARK: Scorched Earth - Expansion Pack`, `ARK: Scorched Earth - Expansion Pack_cis`, `ARK: Survival Ascended`, `ARK: Survival Evolved`, `ARK: Survival Evolved_cis`, `ARMA: Cold War Assault`, `ARMA: Cold War Assault_cis`, `ARMORED KITTEN`, `ATLAS`, `AVIÃOZINHO DO TRÁFICO 3:ABRI UM PORTAL PRO INFERNO NA FAVELA TENTANDO REVIVER MIT AIA E PRECISO FECHAR Soundtrack`, `AXYOS`, `AXYOS - Soundtrack`, `AXYOS_cis`, `AaAaAA!!! - A Reckless Disregard for Gravity`, `Abiotic Factor`, `About Love, Hate and the other ones_cis`, `Abyss Odyssey`, `Ace Combat Assault Horizon - Enhanced Edition`, `Ace of Spades: Battle Builder`, … and 3733 more_ |
| `gift_min` | query | integer | no | Minimum number of gifts.<br>_min: 0_ |
| `gift_max` | query | integer | no | Maximum number of gifts.<br>_min: 0_ |
| `recently_hours_min` | query | integer | no | Minimum number of recently played hours.<br>_min: 0_ |
| `recently_hours_max` | query | integer | no | Maximum number of recently played hours.<br>_min: 0_ |
| `country[]` | query | array<string> | no | List of allowed countries. |
| `not_country[]` | query | array<string> | no | List of disallowed countries. |
| `cs2_profile_rank_min` | query | integer | no | Minimum CS2 rank.<br>_min: 1; max: 40_ |
| `cs2_profile_rank_max` | query | integer | no | Maximum CS2 rank.<br>_min: 1; max: 40_ |
| `solommr_min` | query | integer | no | Minimum number of Dota 2 MMR.<br>_min: 0_ |
| `solommr_max` | query | integer | no | Maximum number of Dota 2 MMR.<br>_min: 0_ |
| `d2_game_count_min` | query | integer | no | Minimum number of Dota 2 games.<br>_min: 0_ |
| `d2_game_count_max` | query | integer | no | Maximum number of Dota 2 games.<br>_min: 0_ |
| `d2_win_count_min` | query | integer | no | Minimum number of Dota 2 wins.<br>_min: 0_ |
| `d2_win_count_max` | query | integer | no | Maximum number of Dota 2 wins.<br>_min: 0_ |
| `d2_behavior_min` | query | integer | no | Minimum number of Dota 2 behavior.<br>_min: 0; max: 12000_ |
| `d2_behavior_max` | query | integer | no | Maximum number of Dota 2 behavior.<br>_min: 0; max: 12000_ |
| `faceit_lvl_min` | query | integer | no | Minimum FACEIT level.<br>_min: 1; max: 10_ |
| `faceit_lvl_max` | query | integer | no | Maximum FACEIT level.<br>_min: 1; max: 10_ |
| `points_min` | query | integer | no | Minimum number of Steam points.<br>_min: 0_ |
| `points_max` | query | integer | no | Maximum number of Steam points.<br>_min: 0_ |
| `relevant_gmin` | query | integer | no | Minimum number of relevant games.<br>_min: 0_ |
| `relevant_gmax` | query | integer | no | Maximum number of relevant games.<br>_min: 0_ |
| `last_trans_date` | query | integer | no | How old is last transaction.<br>_min: 0_ |
| `last_trans_date_period` | query | string | no | In what notation is time measured.<br>_one of: `day`, `month`, `year`_ |
| `last_trans_date_later` | query | integer | no | How new is last transaction.<br>_min: 0_ |
| `last_trans_date_period_later` | query | [DatePeriodModel](models.md#dateperiodmodel) | no | In what notation is time measured. |
| `no_trans` | query | boolean | no | Has no transactions. |
| `trans` | query | boolean | no | Has transactions. |
| `gifts_purchase_min` | query | number | no | Minimum amount spent on gifts.<br>_min: 0_ |
| `gifts_purchase_max` | query | number | no | Maximum amount spent on gifts.<br>_min: 0_ |
| `refunds_purchase_min` | query | number | no | Minimum amount of refunds.<br>_min: 0_ |
| `refunds_purchase_max` | query | number | no | Minimum amount of refunds.<br>_min: 0_ |
| `ingame_purchase_min` | query | number | no | Minimum spend amount on in-game purchases.<br>_min: 0_ |
| `ingame_purchase_max` | query | number | no | Maximum spend amount on in-game purchases.<br>_min: 0_ |
| `games_purchase_min` | query | number | no | Minimum spend amount on all purchases.<br>_min: 0_ |
| `games_purchase_max` | query | number | no | Maximum spend amount on all purchases.<br>_min: 0_ |
| `purchase_min` | query | number | no | Minimum spend amount on all purchases.<br>_min: 0_ |
| `purchase_max` | query | number | no | Maximum spend amount on all purchases.<br>_min: 0_ |
| `has_activated_keys` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Has activated keys. |
| `elo_min` | query | integer | no | Minimum Premier ELO in CS2.<br>_min: 0; max: 50000_ |
| `elo_max` | query | integer | no | Maximum Premier ELO in CS2.<br>_min: 0; max: 50000_ |
| `cs2_map_rank` | query | integer | no | Map for rank in CS2.<br>_one of: `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12`, `13`_ |
| `cs2_map_rmin` | query | integer | no | Minimum rank in CS2 on a certain map.<br>_min: 1; max: 18_ |
| `cs2_map_rmax` | query | integer | no | Maximum rank in CS2 on a certain map.<br>_min: 1; max: 18_ |
| `has_faceit` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Has FACEIT account. |
| `faceit_csgo_lvl_min` | query | integer | no | Minimum FACEIT level. |
| `faceit_csgo_lvl_max` | query | integer | no | Maximum FACEIT level. |
| `rust_deaths_min` | query | integer | no | Minimum number of Rust deaths |
| `rust_deaths_max` | query | integer | no | Maximum number of Rust deaths |
| `rust_kills_min` | query | integer | no | Minimum number of Rust kills |
| `rust_kills_max` | query | integer | no | Maximum number of Rust kills |
| `d2_last_match_date` | query | integer | no | How old is last match of Dota 2. |
| `d2_last_match_date_period` | query | string | no | In what notation is time measured.<br>_one of: `day`, `month`, `year`_ |
| `cards_min` | query | integer | no | Minimum number of available to collect trading cards. |
| `cards_max` | query | integer | no | Maximum number of available to collect trading cards. |
| `cards_games_min` | query | integer | no | Minimum number of available games with available to collect trading cards. |
| `cards_games_max` | query | integer | no | Maximum number of available games with available to collect trading cards. |
| `skip_vac_inv` | query | boolean | no | Ignore inventory value if game has VAC ban. |
| `market` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Has market available. |
| `reg_after` | query | integer | no | How young is the account. |
| `reg_after_period` | query | string | no | In what notation is time measured.<br>_one of: `day`, `month`, `year`_ |
| `pending_balance_min` | query | integer | no | Minimum pending balance. |
| `pending_balance_max` | query | integer | no | Maximum pending balance. |
| `d2_last_match_date_later` | query | integer | no | Last match of Dota 2 is later than. |
| `d2_last_match_date_later_period` | query | string | no | In what notation is time measured.<br>_one of: `day`, `month`, `year`_ |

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

### GET `/fortnite`

**Fortnite**

Operation ID: `Category.Fortnite`

Displays a list of accounts in a specific category according to your parameters.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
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
| `email_type[]` | query | array<string> | no | Email type.<br>_unique items; items one of: `market`, `autoreg`, `native`, `no`_ |
| `not_email_provider[]` | query | string | no | Email provider.<br>_one of: `other`, `rambler`, `outlook`, `firstmail`, `notletters`, `mail_ru`; unique items_ |
| `parse_same_item_ids` | query | boolean | no | Parse same item ids. |
| `temp_email` | query | string | no | Access to market temp mail.<br>_one of: `yes`, `no`, `nomatter`_ |
| `item_domain` | query | string | no | Domain of native/autoreg email. |
| `eg` | query | integer | no | Guarantee type.<br>_one of: `-1`, `0`, `1`, `2`_ |
| `smin` | query | integer | no | Minimum number of skins.<br>_min: 0_ |
| `smax` | query | integer | no | Maximum number of skins.<br>_min: 0_ |
| `vbmin` | query | integer | no | Minimum number of V-Bucks.<br>_min: 0_ |
| `vbmax` | query | integer | no | Maximum number of V-Bucks.<br>_min: 0_ |
| `skin[]` | query | array<string> | no | Skins.<br>_items one of: `001_athena_commando_f_default`, `001_mole_m_defaulta`, `002_athena_commando_f_default`, `003_athena_commando_f_default`, `004_athena_commando_f_default`, `005_athena_commando_m_default`, `006_athena_commando_m_default`, `007_athena_commando_m_default`, `008_athena_commando_m_default`, `009_athena_commando_m`, `010_athena_commando_m`, `011_athena_commando_m`, `012_athena_commando_m`, `013_athena_commando_f`, `014_athena_commando_f`, `015_athena_commando_f`, `016_athena_commando_f`, `017_athena_commando_m`, `017_athena_commando_m_og`, `018_athena_commando_m`, `019_athena_commando_m`, `020_athena_commando_m`, `021_athena_commando_f`, `022_athena_commando_f`, `023_athena_commando_f`, `024_athena_commando_f`, `025_athena_commando_m`, `026_athena_commando_m`, `027_athena_commando_f`, `028_athena_commando_f`, `028_athena_commando_f_og`, `029_athena_commando_f_halloween`, `029_athena_commando_f_halloween_og`, `030_athena_commando_m_halloween`, `030_athena_commando_m_halloween_og`, `031_athena_commando_m_retro`, `032_athena_commando_m_medieval`, `033_athena_commando_f_medieval`, `034_athena_commando_f_medieval`, `035_athena_commando_m_medieval`, `036_athena_commando_m_wintercamo`, `037_athena_commando_f_wintercamo`, `038_athena_commando_m_disco`, `039_athena_commando_f_disco`, `040_athena_commando_m_district`, `041_athena_commando_f_district`, `042_athena_commando_m_cyberpunk`, `043_athena_commando_f_stealth`, `044_athena_commando_f_scipop`, `045_athena_commando_m_holidaysweater`, `046_athena_commando_f_holidaysweater`, `047_athena_commando_f_holidayreindeer`, `048_athena_commando_f_holidaygingerbread`, `049_athena_commando_m_holidaygingerbread`, `050_athena_commando_m_holidaynutcracker`, `051_athena_commando_m_holidayelf`, `052_athena_commando_f_psblue`, `053_athena_commando_m_skidude`, `054_athena_commando_m_skidude_usa`, `055_athena_commando_m_skidude_can`, … and 2956 more_ |
| `pickaxe[]` | query | array<string> | no | Pickaxes.<br>_items one of: `boltonpickaxe`, `defaultpickaxe`, `dev_test_pickaxe`, `halloweenscythe`, `happypickaxe`, `pickaxe_abstractmirror`, `pickaxe_accentwall`, `pickaxe_accumulateretro`, `pickaxe_agedchasm`, `pickaxe_agentroguepoison`, `pickaxe_agentsherbert`, `pickaxe_agentxkoi`, `pickaxe_agilerug`, `pickaxe_airkringle`, `pickaxe_akimboenvoy`, `pickaxe_alchemy_bass`, `pickaxe_alchemy_drum`, `pickaxe_alchemy_guitar`, `pickaxe_alchemy_keytar`, `pickaxe_alchemy_mic`, `pickaxe_alderoptic`, `pickaxe_allknowing`, `pickaxe_almondsplash`, `pickaxe_almondsplash_bass`, `pickaxe_alpacalean_bass`, `pickaxe_alpacalean_gel`, `pickaxe_amour`, `pickaxe_ampleseller`, `pickaxe_ancientleer`, `pickaxe_ancientleer_mic`, `pickaxe_angel_fncs`, `pickaxe_anglepatch`, `pickaxe_anodizedmetal`, `pickaxe_antipesto`, `pickaxe_antizappo`, `pickaxe_applepound`, `pickaxe_apprentice`, `pickaxe_aquapeony`, `pickaxe_arcanaagate`, `pickaxe_arcticiceblue`, `pickaxe_arcticicetalus`, `pickaxe_armyflour`, `pickaxe_ashenmagnus`, `pickaxe_asterorder`, `pickaxe_asterorder_guitar`, `pickaxe_asterorder_mic`, `pickaxe_astrallilac`, `pickaxe_auracop`, `pickaxe_auroraowl`, `pickaxe_autumndelivery`, `pickaxe_autumnfern`, `pickaxe_avocadoseal`, `pickaxe_axeofunreal_41`, `pickaxe_axlfacet`, `pickaxe_azureblade`, `pickaxe_backabsorb`, `pickaxe_badbear`, `pickaxe_badcat`, `pickaxe_bakerstep`, `pickaxe_bakerstep_drum`, … and 2126 more_ |
| `glider[]` | query | array<string> | no | Gliders.<br>_items one of: `defaultglider`, `defaultgliderdownloading`, `dev_testasset`, `duo_umbrella`, `dynamicstestglider`, `founderglider`, `founderumbrella`, `glider_354_binaryfemale`, `glider_abstractmirror`, `glider_agentsherbert`, `glider_alpacalean_gel`, `glider_anglepatch`, `glider_apprentice`, `glider_aquapeony`, `glider_arcticiceblue`, `glider_arcticicetalus`, `glider_auracop`, `glider_badbear`, `glider_bariumreboot32`, `glider_bengalbasher`, `glider_bentbaton`, `glider_birdnest`, `glider_bites`, `glider_blondejaw`, `glider_blowwire`, `glider_bold`, `glider_bonemarrow`, `glider_boomshot`, `glider_bravebuild`, `glider_brawnybass`, `glider_briskreign_glacier`, `glider_broomstick`, `glider_buffcatcruise`, `glider_burntbagel`, `glider_candor`, `glider_carbideweld`, `glider_casinoreaper`, `glider_ceremonialguard`, `glider_chainmail`, `glider_chillcat`, `glider_cindermax`, `glider_cirrusvine`, `glider_citadel`, `glider_clawpadhost`, `glider_cleveredge`, `glider_clinchmetal`, `glider_clumsychew`, `glider_coatcheck`, `glider_coconutshell`, `glider_coolslice_golf`, `glider_coppermoggy_prime`, `glider_corestreet`, `glider_coyotetrail`, `glider_cozymechanic`, `glider_crisprover`, `glider_cubicvice`, `glider_cyberfuglitch`, `glider_darkstance`, `glider_dazzle`, `glider_default_jolly`, … and 675 more_ |
| `dance[]` | query | array<string> | no | Dances.<br>_items one of: `abstractmirror`, `accentwall`, `accolades`, `acrobaticsuperhero`, `adapter`, `adoration`, `aerobics`, `affection`, `affluent`, `afrohouse`, `afterhours`, `afterparty`, `afterparty_sync`, `afterparty_sync_follower`, `agentsherbert`, `airguitar`, `airhorn`, `airhornraisin`, `alchemy_bzws8`, `alderoptic`, `alderoptic_joiner1`, `alderoptic_joiner2`, `alderoptic_joiner3`, `alderoptic_old`, `alfredo`, `alien`, `aliennation`, `aliensupport`, `alliteration`, `almondsplash`, `aloha_c82xx`, `alpacalean`, `alpacalean_intro`, `amazingforever_q68w0`, `ancientgladiator`, `anglepatch`, `annoyingpen`, `annual`, `antivisitorprotest`, `anxiety`, `apexwild`, `apollo`, `apollo_follower`, `apollo_sync`, `applause`, `apprentice`, `apprentice_follower_sync`, `apprentice_sync`, `apprenticeswirl`, `aprilbevie`, `aprilbevie_sync`, `aprilbevie_sync_follower`, `aquapeony`, `arcanaagate`, `arcticiceblue`, `arcticicetalus`, `armadillo`, `armadillorobot`, `armupdance`, `armwave`, … and 2051 more_ |
| `change_email` | query | string | no | Can change email.<br>_one of: `yes`, `no`, `nomatter`_ |
| `platform[]` | query | array<string> | no | Platform.<br>_items one of: `Epic`, `EpicAndroid`, `EpicIOS`, `EpicPC`, `EpicPCKorea`, `GooglePlay`, `IOSAppStore`, `Live`, `Nintendo`, `OneStoreKorea`, `PSN`, `Samsung`_ |
| `skins_shop_min` | query | integer | no | Minimum number of shop skins. |
| `skins_shop_max` | query | integer | no | Maximum number of shop skins. |
| `pickaxes_shop_min` | query | integer | no | Minimum number of shop pickaxes. |
| `pickaxes_shop_max` | query | integer | no | Maximum number of shop pickaxes. |
| `dances_shop_min` | query | integer | no | Minimum number of shop dances. |
| `dances_shop_max` | query | integer | no | Maximum number of shop dances. |
| `gliders_shop_min` | query | integer | no | Minimum number of shop gliders. |
| `gliders_shop_max` | query | integer | no | Maximum number of shop gliders. |
| `skins_shop_vbmin` | query | integer | no | Minimum total cost of all skins in the shop in V-Bucks. |
| `skins_shop_vbmax` | query | integer | no | Maximum total cost of all skins in the shop in V-Bucks. |
| `pickaxes_shop_vbmin` | query | integer | no | Minimum total cost of all pickaxes in the shop in V-Bucks. |
| `pickaxes_shop_vbmax` | query | integer | no | Maximum total cost of all pickaxes in the shop in V-Bucks. |
| `dances_shop_vbmin` | query | integer | no | Minimum total cost of all dances in the shop in V-Bucks. |
| `dances_shop_vbmax` | query | integer | no | Maximum total cost of all dances in the shop in V-Bucks. |
| `gliders_shop_vbmin` | query | integer | no | Minimum total cost of all gliders in the shop in V-Bucks. |
| `gliders_shop_vbmax` | query | integer | no | Maximum total cost of all gliders in the shop in V-Bucks. |
| `bp` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Has Battle Pass. |
| `lmin` | query | integer | no | Minimum level.<br>_min: 0_ |
| `lmax` | query | integer | no | Maximum level.<br>_min: 0_ |
| `bp_lmin` | query | integer | no | Minimum level of Battle Pass.<br>_min: 1_ |
| `bp_lmax` | query | integer | no | Maximum level of Battle Pass.<br>_min: 1_ |
| `last_trans_date` | query | integer | no | How old is last transaction.<br>_min: 0_ |
| `last_trans_date_period` | query | string | no | In what notation is time measured.<br>_one of: `day`, `month`, `year`_ |
| `no_trans` | query | boolean | no | Has no transactions. |
| `xbox_linkable` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Can be linked to Xbox. |
| `psn_linkable` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Can be linked to PSN. |
| `daybreak` | query | integer | no | Number of days the account has been offline.<br>_min: 0_ |
| `rl_purchases` | query | boolean | no | Has Rocket League purchases. |
| `reg` | query | integer | no | How old is the account.<br>_min: 0_ |
| `reg_period` | query | string | no | In what notation is time measured.<br>_one of: `day`, `month`, `year`_ |
| `refund_credits_min` | query | integer | no | Minimum number of available refund credits. |
| `refund_credits_max` | query | integer | no | Maximum number of available refund credits. |
| `pickaxe_min` | query | integer | no | Minimum number of pickaxes. |
| `pickaxe_max` | query | integer | no | Maximum number of pickaxes. |
| `dmin` | query | integer | no | Minimum number of dances. |
| `dmax` | query | integer | no | Maximum number of dances. |
| `gmin` | query | integer | no | Minimum number of gliders. |
| `gmax` | query | integer | no | Maximum number of gliders. |
| `country[]` | query | array<string> | no | List of allowed countries. |
| `not_country[]` | query | array<string> | no | List of disallowed countries. |
| `stw[]` | query | array<string> | no | STW edition.<br>_items one of: `Deluxe`, `Limited`, `Pre-Order`, `Standard`, `Super Deluxe`, `Ultimate`_ |
| `not_stw[]` | query | array<string> | no | Excluded STW editions.<br>_items one of: `Deluxe`, `Limited`, `Pre-Order`, `Standard`, `Super Deluxe`, `Ultimate`_ |
| `friends_min` | query | integer | no | Minimum number of friends. |
| `friends_max` | query | integer | no | Maximum number of friends. |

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

### GET `/mihoyo`

**miHoYo**

Operation ID: `Category.Mihoyo`

Displays a list of accounts in a specific category according to your parameters.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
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
| `email_type[]` | query | array<string> | no | Email type.<br>_unique items; items one of: `autoreg`, `native`, `no`_ |
| `parse_same_item_ids` | query | boolean | no | Parse same item ids. |
| `item_domain` | query | string | no | Domain of native/autoreg email. |
| `email` | query | string | no | Has linked email.<br>_one of: `yes`, `no`, `nomatter`_ |
| `ea` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Has linked external accounts. |
| `region` | query | array<string> | no | Region.<br>_items one of: `asia`, `cht`, `eu`, `usa`_ |
| `not_region` | query | array<string> | no | List of disallowed regions.<br>_items one of: `asia`, `cht`, `eu`, `usa`_ |
| `genshin_character[]` | query | array<integer> | no | List of characters.<br>_items one of: `10000002`, `10000003`, `10000005`, `10000006`, `10000007`, `10000014`, `10000015`, `10000016`, `10000020`, `10000021`, `10000022`, `10000023`, `10000024`, `10000025`, `10000026`, `10000027`, `10000029`, `10000030`, `10000031`, `10000032`, `10000033`, `10000034`, `10000035`, `10000036`, `10000037`, `10000038`, `10000039`, `10000041`, `10000042`, `10000043`, `10000044`, `10000045`, `10000046`, `10000047`, `10000048`, `10000049`, `10000050`, `10000051`, `10000052`, `10000053`, `10000054`, `10000055`, `10000056`, `10000057`, `10000058`, `10000059`, `10000060`, `10000061`, `10000062`, `10000063`, `10000064`, `10000065`, `10000066`, `10000067`, `10000068`, `10000069`, `10000070`, `10000071`, `10000072`, `10000073`, … and 59 more_ |
| `genshin_character_constellations` | query | object | no | List of minimum constellations on characters. |
| `genshin_character_constellations_max` | query | object | no | List of maximum constellations on characters. |
| `genshin_weapon[]` | query | array<integer> | no | List of weapons.<br>_items one of: `11101`, `11201`, `11301`, `11302`, `11303`, `11304`, `11305`, `11306`, `11401`, `11402`, `11403`, `11404`, `11405`, `11406`, `11407`, `11408`, `11409`, `11410`, `11412`, `11413`, `11414`, `11415`, `11416`, `11417`, `11418`, `11422`, `11424`, `11425`, `11426`, `11427`, `11428`, `11430`, `11431`, `11432`, `11433`, `11434`, `11501`, `11502`, `11503`, `11504`, `11505`, `11509`, `11510`, `11511`, `11512`, `11513`, `11514`, `11515`, `11516`, `11517`, `11518`, `11519`, `12101`, `12201`, `12301`, `12302`, `12303`, `12305`, `12306`, `12401`, … and 172 more_ |
| `genshin_char_min` | query | integer | no | Minimum number of characters.<br>_min: 1_ |
| `genshin_char_max` | query | integer | no | Maximum number of characters.<br>_min: 1_ |
| `genshin_legendary_min` | query | integer | no | Minimum number of legendary characters.<br>_min: 0_ |
| `genshin_legendary_max` | query | integer | no | Maximum number of legendary characters.<br>_min: 0_ |
| `genshin_level_min` | query | integer | no | Minimum level.<br>_min: 1_ |
| `genshin_level_max` | query | integer | no | Maximum level.<br>_min: 1_ |
| `genshin_legendary_weapon_min` | query | integer | no | Minimum number of legendary weapon characters.<br>_min: 0_ |
| `genshin_legendary_weapon_max` | query | integer | no | Maximum number of legendary weapon characters.<br>_min: 0_ |
| `constellations_min` | query | integer | no | Minimum number of constellations on legendary characters.<br>_min: 0_ |
| `constellations_max` | query | integer | no | Maximum number of constellations on legendary characters.<br>_min: 0_ |
| `genshin_achievement_min` | query | integer | no | Minimum number of achievements.<br>_min: 0_ |
| `genshin_achievement_max` | query | integer | no | Maximum number of achievements.<br>_min: 0_ |
| `genshin_currency_min` | query | integer | no | Minimum number of primogems.<br>_min: 0_ |
| `genshin_currency_max` | query | integer | no | Maximum number of primogems.<br>_min: 0_ |
| `honkai_character[]` | query | array<integer> | no | List of characters.<br>_items one of: `1001`, `1002`, `1003`, `1004`, `1005`, `1006`, `1008`, `1009`, `1013`, `1014`, `1015`, `1101`, `1102`, `1103`, `1104`, `1105`, `1106`, `1107`, `1108`, `1109`, `1110`, `1111`, `1112`, `1201`, `1202`, `1203`, `1204`, `1205`, `1206`, `1207`, `1208`, `1209`, `1210`, `1211`, `1212`, `1213`, `1214`, `1215`, `1217`, `1218`, `1220`, `1221`, `1222`, `1223`, `1224`, `1225`, `1301`, `1302`, `1303`, `1304`, `1305`, `1306`, `1307`, `1308`, `1309`, `1310`, `1312`, `1313`, `1314`, `1315`, … and 32 more_ |
| `honkai_character_eidolons` | query | object | no | List of minimum eidolons on characters. |
| `honkai_character_eidolons_max` | query | object | no | List of maximum eidolons on characters. |
| `honkai_weapon[]` | query | array<integer> | no | List of weapons.<br>_items one of: `20000`, `20001`, `20002`, `20003`, `20004`, `20005`, `20006`, `20007`, `20008`, `20009`, `20010`, `20011`, `20012`, `20013`, `20014`, `20015`, `20016`, `20017`, `20018`, `20019`, `20020`, `20021`, `20022`, `20023`, `20024`, `21000`, `21001`, `21002`, `21003`, `21004`, `21005`, `21006`, `21007`, `21008`, `21009`, `21010`, `21011`, `21012`, `21013`, `21014`, `21015`, `21016`, `21017`, `21018`, `21019`, `21020`, `21021`, `21022`, `21023`, `21024`, `21025`, `21026`, `21027`, `21028`, `21029`, `21030`, `21031`, `21032`, `21033`, `21034`, … and 102 more_ |
| `honkai_char_min` | query | integer | no | Minimum number of characters.<br>_min: 1_ |
| `honkai_char_max` | query | integer | no | Maximum number of characters.<br>_min: 1_ |
| `honkai_legendary_min` | query | integer | no | Minimum number of legendary characters.<br>_min: 0_ |
| `honkai_legendary_max` | query | integer | no | Maximum number of legendary characters.<br>_min: 0_ |
| `honkai_level_min` | query | integer | no | Minimum level.<br>_min: 1_ |
| `honkai_level_max` | query | integer | no | Maximum level.<br>_min: 1_ |
| `honkai_legendary_weapon_min` | query | integer | no | Minimum number of legendary weapon characters.<br>_min: 0_ |
| `honkai_legendary_weapon_max` | query | integer | no | Maximum number of legendary weapon characters.<br>_min: 0_ |
| `eidolons_min` | query | integer | no | Minimum number of constellations on Honkai: Star Rail legendary characters.<br>_min: 0_ |
| `eidolons_max` | query | integer | no | Maximum number of legendary Honkai: Star Rail weapon characters.<br>_min: 0_ |
| `honkai_achievement_min` | query | integer | no | Minimum number of achievements.<br>_min: 0_ |
| `honkai_achievement_max` | query | integer | no | Maximum number of achievements.<br>_min: 0_ |
| `honkai_currency_min` | query | integer | no | Minimum number of Stellar Jade.<br>_min: 0_ |
| `honkai_currency_max` | query | integer | no | Maximum number of Stellar Jade.<br>_min: 0_ |
| `zenless_character[]` | query | array<integer> | no | List of Zenless Zone Zero characters.<br>_items one of: `1011`, `1021`, `1031`, `1041`, `1051`, `1061`, `1071`, `1081`, `1091`, `1101`, `1111`, `1121`, `1131`, `1141`, `1151`, `1161`, `1171`, `1181`, `1191`, `1201`, `1211`, `1221`, `1241`, `1251`, `1261`, `1271`, `1281`, `1291`, `1301`, `1311`, `1321`, `1331`, `1341`, `1351`, `1361`, `1371`, `1381`, `1391`, `1401`, `1411`, `1421`, `1431`, `1441`, `1451`, `1461`, `1471`, `1481`, `1491`, `1501`, `1511`, `1521`, `1531`, `1541`_ |
| `zenless_character_cinemas` | query | object | no | List of minimum cinemas on characters. |
| `zenless_character_cinemas_max` | query | object | no | List of maximum cinemas on characters. |
| `zenless_weapon[]` | query | array<integer> | no | List of Zenless Zone Zero weapons.<br>_items one of: `12001`, `12002`, `12003`, `12004`, `12005`, `12006`, `12007`, `12008`, `12009`, `12010`, `12011`, `12012`, `12013`, `12014`, `12015`, `13001`, `13002`, `13003`, `13004`, `13005`, `13006`, `13007`, `13008`, `13009`, `13010`, `13011`, `13012`, `13013`, `13014`, `13015`, `13016`, `13019`, `13020`, `13101`, `13103`, `13106`, `13108`, `13111`, `13112`, `13113`, `13115`, `13127`, `13128`, `13135`, `13142`, `13144`, `14001`, `14002`, `14003`, `14102`, `14104`, `14105`, `14107`, `14109`, `14110`, `14114`, `14116`, `14117`, `14118`, `14119`, … and 29 more_ |
| `zenless_legendary_min` | query | integer | no | Minimum number of Zenless Zone Zero legendary characters. |
| `zenless_legendary_max` | query | integer | no | Maximum number of Zenless Zone Zero legendary characters. |
| `cinemas_min` | query | integer | no | Minimum number of cinemas on Zenless Zone Zero characters. |
| `cinemas_max` | query | integer | no | Maximum number of cinemas on Zenless Zone Zero characters. |
| `zenless_legendary_weapon_min` | query | integer | no | Minimum number of legendary Zenless Zone Zero weapon characters. |
| `zenless_legendary_weapon_max` | query | integer | no | Maximum number of legendary Zenless Zone Zero weapon characters. |
| `zenless_char_min` | query | integer | no | Minimum number of Zenless Zone Zero characters. |
| `zenless_char_max` | query | integer | no | Maximum number of Zenless Zone Zero characters. |
| `zenless_level_min` | query | integer | no | Minimum Zenless Zone Zero level. |
| `zenless_level_max` | query | integer | no | Maximum Zenless Zone Zero level. |
| `zenless_achievement_min` | query | integer | no | Minimum count of Zenless Zone Zero achievements. |
| `zenless_achievement_max` | query | integer | no | Maximum count of Zenless Zone Zero achievements. |
| `zenless_currency_min` | query | integer | no | Minimum count of Zenless Zone Zero polychrome. |
| `zenless_currency_max` | query | integer | no | Maximum count of Zenless Zone Zero polychrome. |
| `daybreak` | query | integer | no | Number of days the account has been offline. |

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

### GET `/riot`

**Riot**

Operation ID: `Category.Riot`

Displays a list of accounts in a specific category according to your parameters.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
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
| `email_type[]` | query | array<string> | no | Email type.<br>_unique items; items one of: `autoreg`, `native`, `no`_ |
| `item_domain` | query | string | no | Domain of native/autoreg email. |
| `rmin` | query | integer | no | Minimum valorant rank.<br>_min: 3; max: 27_ |
| `rmax` | query | integer | no | Maximum valorant rank.<br>_min: 3; max: 27_ |
| `last_rmin` | query | integer | no | Last minimum valorant rank.<br>_min: 3; max: 27_ |
| `last_rmax` | query | integer | no | Last maximum valorant rank.<br>_min: 3; max: 27_ |
| `previous_rmin` | query | integer | no | Previous minimum rank. |
| `previous_rmax` | query | integer | no | Previous maximum rank. |
| `weaponSkin[]` | query | array<string> | no | List of weapon skins. |
| `buddy[]` | query | array<string> | no | List of buddies. |
| `agent[]` | query | array<string> | no | List of agents. |
| `champion[]` | query | array<string> | no | List of champions. |
| `skin[]` | query | array<string> | no | List of LoL skins. |
| `country[]` | query | array<string> | no | List of allowed countries. |
| `not_country[]` | query | array<string> | no | List of disallowed countries. |
| `daybreak` | query | integer | no | Number of days the account has been offline.<br>_min: 0_ |
| `valorant_level_min` | query | integer | no | Minimum level in Valorant. |
| `valorant_level_max` | query | integer | no | Maximum level in Valorant. |
| `lol_level_min` | query | integer | no | Minimum level in LoL. |
| `lol_level_max` | query | integer | no | Maximum level in LoL. |
| `inv_min` | query | integer | no | Minimum inventory value. |
| `inv_max` | query | integer | no | Maximum inventory value. |
| `vp_min` | query | integer | no | Minimum number of Valorant points. |
| `vp_max` | query | integer | no | Maximum number of Valorant points. |
| `valorant_smin` | query | integer | no | Minimum number of skins. |
| `valorant_smax` | query | integer | no | Maximum number of skins. |
| `valorant_rank_type[]` | query | array<string> | no | List of allowed rank types.<br>_items one of: `ranked`, `ranked_ready`, `unrated`_ |
| `amin` | query | integer | no | Minimum amount of agents. |
| `amax` | query | integer | no | Maximum amount of agents. |
| `valorant_region[]` | query | array<string> | no | List of allowed regions in Valorant. |
| `valorant_not_region[]` | query | array<string> | no | List of disallowed regions in Valorant. |
| `lol_region[]` | query | array<string> | no | List of allowed regions in LoL. |
| `lol_not_region[]` | query | array<string> | no | List of disallowed regions in LoL. |
| `knife` | query | boolean | no | Has any knife. |
| `lol_smin` | query | integer | no | Minimum number of skins in LoL. |
| `lol_smax` | query | integer | no | Maximum number of skins in LoL. |
| `champion_min` | query | integer | no | Minimum number of champions. |
| `champion_max` | query | integer | no | Maximum number of champions. |
| `win_rate_min` | query | integer | no | Minimum win-rate. |
| `win_rate_max` | query | integer | no | Maximum win-rate. |
| `blue_min` | query | integer | no | Minimum wallet blue balance. |
| `blue_max` | query | integer | no | Maximum wallet blue balance. |
| `orange_min` | query | integer | no | Minimum wallet orange balance. |
| `orange_max` | query | integer | no | Maximum wallet orange balance. |
| `mythic_min` | query | integer | no | Minimum wallet mythic balance. |
| `mythic_max` | query | integer | no | Maximum wallet mythic balance. |
| `riot_min` | query | integer | no | Minimum wallet riot balance. |
| `riot_max` | query | integer | no | Maximum wallet riot balance. |
| `email` | query | string | no | Has linked email.<br>_one of: `yes`, `no`, `nomatter`_ |
| `tel` | query | string | no | Has linked mobile.<br>_one of: `yes`, `no`, `nomatter`_ |
| `valorant_knife_min` | query | integer | no | Minimum knifes in Valorant. |
| `valorant_knife_max` | query | integer | no | Maximum knifes in Valorant. |
| `rp_min` | query | integer | no | Minimum number of Valorant Radiant Points. |
| `rp_max` | query | integer | no | Maximum number of Valorant Radiant Points. |
| `fa_min` | query | integer | no | Minimum number of Valorant free agents. |
| `fa_max` | query | integer | no | Maximum number of Valorant free agents. |
| `lol_rank[]` | query | array<string> | no | List of allowed ranks in LoL.<br>_items one of: `Unranked`, `IRON IV`, `IRON III`, `IRON II`, `IRON I`, `BRONZE IV`, `BRONZE III`, `BRONZE II`, `BRONZE I`, `SILVER IV`, `SILVER III`, `SILVER II`, `SILVER I`, `GOLD IV`, `GOLD III`, `GOLD II`, `GOLD I`, `PLATINUM IV`, `PLATINUM III`, `PLATINUM II`, `PLATINUM I`, `EMERALD IV`, `EMERALD III`, `EMERALD II`, `EMERALD I`, `DIAMOND IV`, `DIAMOND III`, `DIAMOND II`, `DIAMOND I`, `MASTER I`, `GRANDMASTER I`, `CHALLENGER I`_ |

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

### GET `/telegram`

**Telegram**

Operation ID: `Category.Telegram`

Displays a list of accounts in a specific category according to your parameters.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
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
| `spam` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Has a spam ban. |
| `password` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Has a cloud password. |
| `premium` | query | string | no | Has a premium subscription.<br>_one of: `yes`, `no`, `nomatter`_ |
| `premium_expiration` | query | integer | no | When premium subscription will be active |
| `premium_expiration_period` | query | string | no | In what notation is time measured<br>_one of: `day`, `month`, `year`_ |
| `country[]` | query | array<string> | no | List of allowed countries. |
| `not_country[]` | query | array<string> | no | List of disallowed countries. |
| `daybreak` | query | integer | no | Number of days the account has been offline.<br>_min: 0_ |
| `min_channels` | query | integer | no | Minimum number of channels.<br>_min: 0_ |
| `max_channels` | query | integer | no | Maximum number of channels.<br>_min: 0_ |
| `min_chats` | query | integer | no | Minimum number of chats.<br>_min: 0_ |
| `max_chats` | query | integer | no | Maximum number of chats.<br>_min: 0_ |
| `min_conversations` | query | integer | no | Minimum number of conversations.<br>_min: 0_ |
| `max_conversations` | query | integer | no | Maximum number of conversations.<br>_min: 0_ |
| `min_admin` | query | integer | no | Minimum number of channels, where account is administrator/owner.<br>_min: 0_ |
| `max_admin` | query | integer | no | Maximum number of channels, where account is administrator/owner.<br>_min: 0_ |
| `min_admin_sub` | query | integer | no | Minimum number of subscribers in channel, where account is administrator/owner.<br>_min: 1_ |
| `max_admin_sub` | query | integer | no | Maximum number of subscribers in channel, where account is administrator/owner.<br>_min: 1_ |
| `dig_min` | query | integer | no | Minimum number of digits in ID.<br>_min: 1_ |
| `dig_max` | query | integer | no | Maximum number of digits in ID.<br>_min: 1_ |
| `min_contacts` | query | integer | no | Minimum number of contacts.<br>_min: 0_ |
| `max_contacts` | query | integer | no | Maximum number of contacts.<br>_min: 0_ |
| `min_stars` | query | integer | no | Minimum number of Telegram Stars.<br>_min: 0_ |
| `max_stars` | query | integer | no | Maximum number of Telegram Stars.<br>_min: 0_ |
| `birthday` | query | integer | no | Birthday was X time before. |
| `birthday_period` | query | string | no | In what notation is time measured.<br>_one of: `day`, `month`, `year`_ |
| `birthday_after` | query | integer | no | Birthday was X time after. |
| `birthday_after_period` | query | string | no | In what notation is time measured.<br>_one of: `day`, `month`, `year`_ |
| `min_id` | query | integer | no | Minimum ID of account, will be rounded down till nearest 10k. Available if your balance is higher than 100000 RUB. |
| `max_id` | query | integer | no | Maximum ID of account, will be rounded down till nearest 10k. Available if your balance is higher than 100000 RUB. |
| `allow_geo_spamblock` | query | boolean | no | Allow geo spam block in search with spam=no. |
| `min_gifts` | query | integer | no | Minimum number of Telegram gifts on account. |
| `max_gifts` | query | integer | no | Maximum number of Telegram gifts on account. |
| `min_nft_gifts` | query | integer | no | Minimum number of Telegram NFT gifts on account. |
| `max_nft_gifts` | query | integer | no | Maximum number of Telegram NFT gifts on account. |
| `min_gifts_stars` | query | integer | no | Minimum value of all Stars gifts. |
| `max_gifts_stars` | query | integer | no | Maximum value of all Stars gifts. |
| `min_gifts_convert_stars` | query | integer | no | Minimum value of all Stars gifts after convert. |
| `max_gifts_convert_stars` | query | integer | no | Maximum value of all Stars gifts after convert. |
| `dc_id[]` | query | array<integer> | no | List of allowed DC ID. |
| `not_dc_id[]` | query | array<integer> | no | List of disallowed DC ID. |
| `email` | query | string | no | Has linked email.<br>_one of: `yes`, `no`, `nomatter`_ |
| `min_bots` | query | integer | no | Minimum number of bots. |
| `max_bots` | query | integer | no | Maximum number of bots. |
| `min_bot_active_users` | query | integer | no | Minimum active users in bot. |
| `max_bot_active_users` | query | integer | no | Maximum active users in bot. |
| `min_stars_rating_level` | query | integer | no | Minimum Telegram Stars rating level. |
| `max_stars_rating_level` | query | integer | no | Maximum Telegram Stars rating level. |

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

### GET `/supercell`

**Supercell**

Operation ID: `Category.Supercell`

Displays a list of accounts in a specific category according to your parameters.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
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
| `daybreak` | query | integer | no | Number of days the account has been offline.<br>_min: 0_ |
| `email_type[]` | query | array<string> | no | Email type.<br>_unique items; items one of: `autoreg`, `native`, `no`_ |
| `item_domain` | query | string | no | Domain of native/autoreg email. |
| `eg` | query | integer | no | Guarantee type.<br>_one of: `-1`, `0`, `1`, `2`_ |
| `tel` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Has linked mobile. |
| `brawl_level_min` | query | integer | no | Minimum Brawl Stars level. |
| `brawl_level_max` | query | integer | no | Maximum Brawl Stars level. |
| `brawl_cup_min` | query | integer | no | Minimum number of Brawl Stars trophies. |
| `brawl_cup_max` | query | integer | no | Maximum number of Brawl Stars trophies. |
| `brawl_wins_min` | query | integer | no | Minimum number of Brawl Stars wins. |
| `brawl_wins_max` | query | integer | no | Maximum number of Brawl Stars wins. |
| `brawl_pass` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Has Brawl Pass. |
| `brawler[]` | query | array<string> | no | List of brawlers.<br>_unique items; items one of: `8-BIT`, `ALLI`, `AMBER`, `ANGELO`, `ASH`, `BARLEY`, `BEA`, `BELLE`, `BERRY`, `BIBI`, `BO`, `BOLT`, `BONNIE`, `BROCK`, `BULL`, `BUSTER`, `BUZZ`, `BUZZ LIGHTYEAR`, `BYRON`, `CARL`, `CHARLIE`, `CHESTER`, `CHUCK`, `CLANCY`, `COLETTE`, `COLT`, `CORDELIUS`, `CROW`, `DAMIAN`, `DARRYL`, `DOUG`, `DRACO`, `DYNAMIKE`, `EDGAR`, `EL PRIMO`, `EMZ`, `EVE`, `FANG`, `FINX`, `FRANK`, `GALE`, `GENE`, `GIGI`, `GLOWY`, `GRAY`, `GRIFF`, `GROM`, `GUS`, `HANK`, `JACKY`, `JAE-YONG`, `JANET`, `JESSIE`, `JUJU`, `KAZE`, `KENJI`, `KIT`, `LARRY & LAWRIE`, `LEON`, `LILY`, … and 45 more_ |
| `brawlers_min` | query | integer | no | Minimum number of brawlers.<br>_min: 1_ |
| `brawlers_max` | query | integer | no | Maximum number of brawlers.<br>_min: 1_ |
| `legendary_brawlers_min` | query | integer | no | Minimum number of legendary brawlers.<br>_min: 0_ |
| `legendary_brawlers_max` | query | integer | no | Maximum number of legendary brawlers.<br>_min: 0_ |
| `royale_level_min` | query | integer | no | Minimum Clash Royale level. |
| `royale_level_max` | query | integer | no | Maximum Clash Royale level. |
| `royale_cup_min` | query | integer | no | Minimum number of Clash Royale trophies. |
| `royale_cup_max` | query | integer | no | Maximum number of Clash Royale trophies. |
| `royale_wins_min` | query | integer | no | Minimum number of Clash Royale wins. |
| `royale_wins_max` | query | integer | no | Maximum number of Clash Royale wins. |
| `king_level_min` | query | integer | no | Minimum King level in Clash Royale. |
| `king_level_max` | query | integer | no | Maximum King level in Clash Royale. |
| `royale_pass` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Has Royale Pass. |
| `clash_level_min` | query | integer | no | Minimum Clash of Clans level. |
| `clash_level_max` | query | integer | no | Maximum Clash of Clans level. |
| `clash_cup_min` | query | integer | no | Minimum number of Clash of Clans trophies. |
| `clash_cup_max` | query | integer | no | Maximum number of Clash of Clans trophies. |
| `clash_wins_min` | query | integer | no | Minimum number of Clash of Clans wins. |
| `clash_wins_max` | query | integer | no | Maximum number of Clash of Clans wins. |
| `clash_pass` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Has Battle Pass. |
| `total_heroes_level_min` | query | integer | no | Minimum total heroes level count in Clash of Clans. |
| `total_heroes_level_max` | query | integer | no | Maximum total heroes level count in Clash of Clans. |
| `total_troops_level_min` | query | integer | no | Minimum total troops level count in Clash of Clans. |
| `total_troops_level_max` | query | integer | no | Maximum total troops level count in Clash of Clans. |
| `total_spells_level_min` | query | integer | no | Minimum total spells level count in Clash of Clans. |
| `total_spells_level_max` | query | integer | no | Maximum total spells level count in Clash of Clans. |
| `total_builder_heroes_level_min` | query | integer | no | Minimum total builder village heroes level count in Clash of Clans. |
| `total_builder_heroes_level_max` | query | integer | no | Maximum total builder village heroes level count in Clash of Clans. |
| `total_builder_troops_level_min` | query | integer | no | Minimum total builder village troops level count in Clash of Clans. |
| `total_builder_troops_level_max` | query | integer | no | Maximum total builder village troops level count in Clash of Clans. |
| `town_hall_level_min` | query | integer | no | Minimum level of town hall. |
| `town_hall_level_max` | query | integer | no | Maximum level of town hall. |
| `builder_hall_level_min` | query | integer | no | Minimum level of builder hall. |
| `builder_hall_level_max` | query | integer | no | Maximum level of builder hall. |
| `builder_hall_cup_min` | query | integer | no | Minimum number of builder hall cups. |
| `builder_hall_cup_max` | query | integer | no | Maximum number of builder hall cups. |
| `creation_year_min` | query | integer | no | Minimum account creation year (e.g. 2023). |
| `creation_year_max` | query | integer | no | Maximum account creation year (e.g. 2024). |
| `skin[]` | query | array<string> | no | List of Brawl Stars skins. |
| `brawler_rank` | query | object | no | Minimum rank per brawler. |
| `brawler_rank_max` | query | object | no | Maximum rank per brawler. |
| `brawler_power` | query | object | no | Minimum power per brawler. |
| `brawler_power_max` | query | object | no | Maximum power per brawler. |
| `brawler_trophies` | query | object | no | Minimum trophies per brawler. |
| `brawler_trophies_max` | query | object | no | Maximum trophies per brawler. |
| `hypercharges_min` | query | integer | no | Minimum number of hypercharges. |
| `hypercharges_max` | query | integer | no | Maximum number of hypercharges. |
| `brawl_highest_trophies_min` | query | integer | no | Minimum highest trophies in Brawl Stars. |
| `brawl_highest_trophies_max` | query | integer | no | Maximum highest trophies in Brawl Stars. |
| `royale_evolved_min` | query | integer | no | Minimum number of evolved cards in Clash Royale. |
| `royale_evolved_max` | query | integer | no | Maximum number of evolved cards in Clash Royale. |
| `royale_champions_min` | query | integer | no | Minimum number of champion cards in Clash Royale. |
| `royale_champions_max` | query | integer | no | Maximum number of champion cards in Clash Royale. |
| `royale_league_trophies_min` | query | integer | no | Minimum league trophies in Clash Royale. |
| `royale_league_trophies_max` | query | integer | no | Maximum league trophies in Clash Royale. |
| `royale_league_number_min` | query | integer | no | Minimum league number in Clash Royale. |
| `royale_league_number_max` | query | integer | no | Maximum league number in Clash Royale. |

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

### GET `/ea`

**EA (Origin)**

Operation ID: `Category.EA`

Displays a list of accounts in a specific category according to your parameters.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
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
| `email_type[]` | query | array<string> | no | Email type.<br>_unique items; items one of: `autoreg`, `native`, `no`_ |
| `item_domain` | query | string | no | Domain of native/autoreg email. |
| `game[]` | query | array<string> | no | List of games. |
| `country[]` | query | array<string> | no | List of allowed countries. |
| `not_country[]` | query | array<string> | no | List of disallowed countries. |
| `gmin` | query | integer | no | Minimum count of games. |
| `gmax` | query | integer | no | Maximum count of games. |
| `al_rank_min` | query | integer | no | Minimum rank points in Apex Legends. |
| `al_rank_max` | query | integer | no | Maximum rank points in Apex Legends. |
| `al_level_min` | query | integer | no | Minimum level in Apex Legends.<br>_min: 1_ |
| `al_level_max` | query | integer | no | Maximum level in Apex Legends.<br>_min: 1_ |
| `has_ban` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Has a ban in any game. |
| `xbox_connected` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Xbox connected to account. |
| `steam_connected` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Steam connected to account. |
| `psn_connected` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | PSN connected to account. |
| `subscription` | query | string | no | Name of subscription.<br>_one of: `EA Play`, `EA Play Pro`_ |
| `subscription_length` | query | integer | no | Length of subscription.<br>_min: 0_ |
| `subscription_period` | query | string | no | In what notation is time measured.<br>_one of: `day`, `month`, `year`_ |
| `hours_played` | query | object | no | List of minimum hours played by game. |
| `hours_played_max` | query | object | no | List of maximum hours played by game. |
| `transactions` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Has transactions. |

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

### GET `/world-of-tanks`

**World of Tanks**

Operation ID: `Category.Wot`

Displays a list of accounts in a specific category according to your parameters.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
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
| `email_type[]` | query | array<string> | no | Email type.<br>_unique items; items one of: `autoreg`, `native`, `no`_ |
| `item_domain` | query | string | no | Domain of native/autoreg email. |
| `tel` | query | string | no | Has linked mobile.<br>_one of: `yes`, `no`, `nomatter`_ |
| `daybreak` | query | integer | no | Number of days the account has been offline.<br>_min: 0_ |
| `battles_min` | query | integer | no | Minimum number of battles.<br>_min: 0_ |
| `battles_max` | query | integer | no | Maximum number of battles.<br>_min: 0_ |
| `gold_min` | query | integer | no | Minimum number of gold.<br>_min: 0_ |
| `gold_max` | query | integer | no | Maximum number of gold.<br>_min: 0_ |
| `silver_min` | query | integer | no | Minimum number of silver.<br>_min: 0_ |
| `silver_max` | query | integer | no | Maximum number of silver.<br>_min: 0_ |
| `top_min` | query | integer | no | Minimum number of top tanks.<br>_min: 0_ |
| `top_max` | query | integer | no | Maximum number of top tanks.<br>_min: 0_ |
| `prem_min` | query | integer | no | Minimum number of premium tanks.<br>_min: 0_ |
| `prem_max` | query | integer | no | Maximum number of premium tanks.<br>_min: 0_ |
| `top_prem_min` | query | integer | no | Minimum number of top premium tanks.<br>_min: 0_ |
| `top_prem_max` | query | integer | no | Maximum number of top premium tanks.<br>_min: 0_ |
| `win_pmin` | query | integer | no | Minimum number of wins.<br>_min: 0_ |
| `win_pmax` | query | integer | no | Maximum number of wins.<br>_min: 0_ |
| `tank[]` | query | array<integer> | no | List of tanks. |
| `region[]` | query | array<string> | no | Region.<br>_unique items; items one of: `asia`, `eu`, `na`, `ru`_ |
| `not_region[]` | query | array<string> | no | Exclude region.<br>_unique items; items one of: `asia`, `eu`, `na`, `ru`_ |
| `premium` | query | string | no | Has a premium subscription.<br>_one of: `yes`, `no`, `nomatter`_ |
| `premium_expiration` | query | integer | no | When premium subscription will be active |
| `premium_expiration_period` | query | string | no | In what notation is time measured<br>_one of: `day`, `month`, `year`_ |
| `clan` | query | string | no | Has clan.<br>_one of: `yes`, `no`, `nomatter`_ |
| `clan_role[]` | query | array<string> | no | List of allowed clan role.<br>_items one of: `commander`, `executive_officer`, `personnel_officer`, `combat_officer`, `intelligence_officer`, `quartermaster`, `recruitment_officer`, `junior_officer`, `private`, `recruit`, `reservist`_ |
| `not_clan_role[]` | query | array<string> | no | List of disallowed clan role.<br>_items one of: `commander`, `executive_officer`, `personnel_officer`, `combat_officer`, `intelligence_officer`, `quartermaster`, `recruitment_officer`, `junior_officer`, `private`, `recruit`, `reservist`_ |
| `clan_gold_min` | query | integer | no | Minimum number of gold in clan treasure. |
| `clan_gold_max` | query | integer | no | Maximum number of gold in clan treasure. |
| `clan_crystal_min` | query | integer | no | Minimum number of crystal in clan treasure. |
| `clan_crystal_max` | query | integer | no | Maximum number of crystal in clan treasure. |
| `country[]` | query | array<string> | no | List of allowed countries. |
| `not_country[]` | query | array<string> | no | List of disallowed countries. |
| `clan_members_min` | query | integer | no | Minimum number of members in clan. |
| `clan_members_max` | query | integer | no | Maximum number of members in clan. |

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

### GET `/wot-blitz`

**WoT Blitz**

Operation ID: `Category.WotBlitz`

Displays a list of accounts in a specific category according to your parameters.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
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
| `email_type[]` | query | array<string> | no | Email type.<br>_unique items; items one of: `autoreg`, `native`, `no`_ |
| `item_domain` | query | string | no | Domain of native/autoreg email. |
| `tel` | query | string | no | Has linked mobile.<br>_one of: `yes`, `no`, `nomatter`_ |
| `daybreak` | query | integer | no | Number of days the account has been offline.<br>_min: 0_ |
| `battles_min` | query | integer | no | Minimum number of battles.<br>_min: 0_ |
| `battles_max` | query | integer | no | Maximum number of battles.<br>_min: 0_ |
| `gold_min` | query | integer | no | Minimum number of gold.<br>_min: 0_ |
| `gold_max` | query | integer | no | Maximum number of gold.<br>_min: 0_ |
| `silver_min` | query | integer | no | Minimum number of silver.<br>_min: 0_ |
| `silver_max` | query | integer | no | Maximum number of silver.<br>_min: 0_ |
| `top_min` | query | integer | no | Minimum number of top tanks.<br>_min: 0_ |
| `top_max` | query | integer | no | Maximum number of top tanks.<br>_min: 0_ |
| `prem_min` | query | integer | no | Minimum number of premium tanks.<br>_min: 0_ |
| `prem_max` | query | integer | no | Maximum number of premium tanks.<br>_min: 0_ |
| `top_prem_min` | query | integer | no | Minimum number of top premium tanks.<br>_min: 0_ |
| `top_prem_max` | query | integer | no | Maximum number of top premium tanks.<br>_min: 0_ |
| `win_pmin` | query | integer | no | Minimum number of wins.<br>_min: 0_ |
| `win_pmax` | query | integer | no | Maximum number of wins.<br>_min: 0_ |
| `tank[]` | query | array<integer> | no | List of tanks. |
| `region[]` | query | array<string> | no | Region.<br>_unique items; items one of: `asia`, `eu`, `na`, `ru`_ |
| `not_region[]` | query | array<string> | no | Exclude region.<br>_unique items; items one of: `asia`, `eu`, `na`, `ru`_ |
| `premium` | query | string | no | Has a premium subscription.<br>_one of: `yes`, `no`, `nomatter`_ |
| `premium_expiration` | query | integer | no | When premium subscription will be active |
| `premium_expiration_period` | query | string | no | In what notation is time measured<br>_one of: `day`, `month`, `year`_ |
| `clan` | query | string | no | Has clan.<br>_one of: `yes`, `no`, `nomatter`_ |
| `clan_role[]` | query | array<string> | no | List of allowed clan role.<br>_items one of: `commander`, `executive_officer`, `personnel_officer`, `combat_officer`, `intelligence_officer`, `quartermaster`, `recruitment_officer`, `junior_officer`, `private`, `recruit`, `reservist`_ |
| `not_clan_role[]` | query | array<string> | no | List of disallowed clan role.<br>_items one of: `commander`, `executive_officer`, `personnel_officer`, `combat_officer`, `intelligence_officer`, `quartermaster`, `recruitment_officer`, `junior_officer`, `private`, `recruit`, `reservist`_ |
| `clan_gold_min` | query | integer | no | Minimum number of gold in clan treasure. |
| `clan_gold_max` | query | integer | no | Maximum number of gold in clan treasure. |
| `clan_crystal_min` | query | integer | no | Minimum number of crystal in clan treasure. |
| `clan_crystal_max` | query | integer | no | Maximum number of crystal in clan treasure. |
| `country[]` | query | array<string> | no | List of allowed countries. |
| `not_country[]` | query | array<string> | no | List of disallowed countries. |
| `clan_members_min` | query | integer | no | Minimum number of members in clan. |
| `clan_members_max` | query | integer | no | Maximum number of members in clan. |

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

### GET `/gifts`

**Gifts**

Operation ID: `Category.Gifts`

Displays a list of accounts in a specific category according to your parameters.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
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
| `subscription` | query | string | no | Name of subscription.<br>_one of: `claude_max_20x`, `claude_max_5x`, `claude_pro`, `discord_nitro`, `discord_nitro_basic`, `discord_nitro_trial`, `telegram_premium`_ |
| `subscription_length` | query | integer | no | Length of subscription.<br>_min: 0_ |
| `subscription_period` | query | string | no | In what notation is time measured.<br>_one of: `day`, `month`, `year`_ |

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

### GET `/epicgames`

**Epic Games**

Operation ID: `Category.EpicGames`

Displays a list of accounts in a specific category according to your parameters.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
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
| `email_type[]` | query | array<string> | no | Email type.<br>_unique items; items one of: `market`, `autoreg`, `native`, `no`_ |
| `item_domain` | query | string | no | Domain of native/autoreg email. |
| `eg` | query | integer | no | Guarantee type.<br>_one of: `-1`, `0`, `1`, `2`_ |
| `game[]` | query | array<string> | no | List of games. |
| `change_email` | query | string | no | Can change email.<br>_one of: `yes`, `no`, `nomatter`_ |
| `rl_purchases` | query | boolean | no | Has Rocket League purchases. |
| `balance_min` | query | number | no | Minimum epic wallet balance. |
| `balance_max` | query | number | no | Maximum epic wallet balance. |
| `rewards_balance_min` | query | number | no | Minimum rewards balance.<br>_min: 0_ |
| `rewards_balance_max` | query | number | no | Maximum rewards balance.<br>_min: 0_ |
| `gmin` | query | integer | no | Minimum number of games. |
| `gmax` | query | integer | no | Maximum number of games. |
| `country[]` | query | array<string> | no | List of allowed countries. |
| `not_country[]` | query | array<string> | no | List of disallowed countries. |
| `daybreak` | query | integer | no | Number of days the account has been offline.<br>_min: 0_ |
| `hours_played` | query | object | no | List of minimum hours played by game. |
| `hours_played_max` | query | object | no | List of maximum hours played by game. |
| `no_trans` | query | boolean | no | No transactions on account. |
| `last_trans_date` | query | integer | no | How old is last transaction. |
| `last_trans_date_period` | query | string | no | In what notation is time measured. |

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

### GET `/escape-from-tarkov`

**Escape from Tarkov**

Operation ID: `Category.EscapeFromTarkov`

Displays a list of accounts in a specific category according to your parameters.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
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
| `email_type[]` | query | array<string> | no | Email type.<br>_unique items; items one of: `autoreg`, `native`, `no`_ |
| `item_domain` | query | string | no | Domain of native/autoreg email. |
| `region` | query | string | no | Region.<br>_one of: `af`, `as`, `cis`, `eu`, `me`, `oc`, `us`_ |
| `version[]` | query | array<string> | no | List of versions.<br>_unique items; items one of: `edge_of_darkness`, `left_behind`, `prepare_for_escape`, `standard`, `unheard_edition`_ |
| `reg` | query | integer | no | How old is the account.<br>_min: 0_ |
| `reg_period` | query | string | no | In what notation is time measured.<br>_one of: `day`, `month`, `year`_ |
| `level_min` | query | integer | no | Minimum level.<br>_min: 0_ |
| `level_max` | query | integer | no | Maximum level.<br>_min: 0_ |
| `pve` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Access to pve. |
| `side` | query | string | no | Side in current wipe.<br>_one of: `Bear`, `Savage`_ |
| `sc[]` | query | array<string> | no | Secured container.<br>_items one of: `544a11ac4bdc2d470e8b456a`, `5857a8b324597729ab0a0e7d`, `5857a8bc2459772bad15db29`, `59db794186f77448bc595262`, `5c093ca986f7740a1867ab12`, `665ee77ccf2d642e98220bca`, `676008db84e242067d0dc4c9`_ |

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

### GET `/socialclub`

**Social Club**

Operation ID: `Category.SocialClub`

Displays a list of accounts in a specific category according to your parameters.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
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
| `daybreak` | query | integer | no | Number of days the account has been offline.<br>_min: 0_ |
| `level_min` | query | integer | no | Minimum number of Social Club level. |
| `level_max` | query | integer | no | Maximum number of Social Club level. |
| `cash_min` | query | integer | no | Minimum number of GTA V cash |
| `cash_max` | query | integer | no | Maximum number of GTA V cash |
| `bank_cash_min` | query | integer | no | Minimum number of GTA V bank cash |
| `bank_cash_max` | query | integer | no | Maximum number of GTA V bank cash |
| `game[]` | query | array<string> | no | List of games. |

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

### GET `/uplay`

**Uplay**

Operation ID: `Category.Uplay`

Displays a list of accounts in a specific category according to your parameters.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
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
| `email_type[]` | query | array<string> | no | Email type.<br>_unique items; items one of: `autoreg`, `native`, `no`_ |
| `item_domain` | query | string | no | Domain of native/autoreg email. |
| `game[]` | query | array<string> | no | List of games. |
| `country[]` | query | array<string> | no | List of allowed countries. |
| `not_country[]` | query | array<string> | no | List of disallowed countries. |
| `daybreak` | query | integer | no | Number of days the account has been offline.<br>_min: 0_ |
| `gmin` | query | integer | no | Minimum count of games. |
| `gmax` | query | integer | no | Maximum count of games. |
| `subscription` | query | string | no | Name of subscription.<br>_one of: `basic`, `premium`, `premiumAnywhere`_ |
| `subscription_length` | query | integer | no | Length of subscription.<br>_min: 0_ |
| `subscription_period` | query | string | no | In what notation is time measured.<br>_one of: `day`, `month`, `year`_ |
| `r6_level_min` | query | integer | no | Minimum level in Tom Clancy's Rainbow Six Siege.<br>_min: 0_ |
| `r6_level_max` | query | integer | no | Maximum level in Tom Clancy's Rainbow Six Siege.<br>_min: 0_ |
| `r6_rank_min` | query | integer | no | Minimum rank points in Tom Clancy's Rainbow Six Siege. |
| `r6_rank_max` | query | integer | no | Maximum rank points in Tom Clancy's Rainbow Six Siege. |
| `r6_operators_min` | query | integer | no | Minimum count of operators in Tom Clancy's Rainbow Six Siege. |
| `r6_operators_max` | query | integer | no | Maximum count of operators in Tom Clancy's Rainbow Six Siege. |
| `r6_ban` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Is account banned in Tom Clancy's Rainbow Six Siege |
| `r6_smin` | query | integer | no | Minimum number of skins in Tom Clancy's Rainbow Six Siege. |
| `r6_smax` | query | integer | no | Maximum number of skins in Tom Clancy's Rainbow Six Siege. |
| `r6_skin[]` | query | array<string> | no | List of weapon skins in Tom Clancy's Rainbow Six Siege. |
| `r6_operator[]` | query | array<string> | no | List of operators in Tom Clancy's Rainbow Six Siege. |
| `xbox_connected` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Xbox connected to account. |
| `psn_connected` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | PSN connected to account. |
| `steam_connected` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Steam connected to account. |
| `balance_min` | query | number | no | Minimum balance. |
| `balance_max` | query | number | no | Maximum balance. |
| `transactions` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Has transactions. |
| `reg` | query | integer | no | How old is the account.<br>_min: 0_ |
| `reg_period` | query | string | no | In what notation is time measured.<br>_one of: `day`, `month`, `year`_ |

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

### GET `/discord`

**Discord**

Operation ID: `Category.Discord`

Displays a list of accounts in a specific category according to your parameters.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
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
| `email_type[]` | query | array<string> | no | Email type.<br>_unique items; items one of: `autoreg`, `native`, `no`_ |
| `item_domain` | query | string | no | Domain of native/autoreg email. |
| `tel` | query | string | no | Has linked mobile.<br>_one of: `yes`, `no`, `nomatter`_ |
| `nitro` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Has nitro. |
| `nitro_type[]` | query | array<string> | no | Nitro type.<br>_items one of: `basic`, `classic`, `full`, `none`, `trial`_ |
| `nitro_length` | query | integer | no | Length of nitro. |
| `nitro_period` | query | string | no | In what notation is time measured.<br>_one of: `day`, `month`, `year`_ |
| `boosts_min` | query | integer | no | Minimum number of boosts.<br>_min: 1_ |
| `boosts_max` | query | integer | no | Maximum number of boosts.<br>_min: 1_ |
| `billing` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Has billing. |
| `gifts` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Has gifts. |
| `transactions` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Has transactions. |
| `badge[]` | query | array<string> | no | List of badges.<br>_unique items; items one of: `bug_hunter`, `bug_hunter_level_2`, `certificated_moderator`, `early_supporter`, `hypesquad`, `partner`, `staff`, `verified_developer`_ |
| `condition[]` | query | array<string> | no | List of account conditions.<br>_unique items; items one of: `cleaned`, `empty`, `nospam`, `spam`_ |
| `chat_min` | query | integer | no | Minimum number of chats.<br>_min: 0_ |
| `chat_max` | query | integer | no | Maximum number of chats.<br>_min: 0_ |
| `min_admin_members` | query | integer | no | Minimum number of subscribers in server, where account is administrator/owner. |
| `max_admin_members` | query | integer | no | Maximum number of subscribers in server, where account is administrator/owner. |
| `min_admin` | query | integer | no | Minimum number of servers, where account is administrator/owner. |
| `max_admin` | query | integer | no | Maximum number of servers, where account is administrator/owner. |
| `reg` | query | integer | no | How old is the account.<br>_min: 0_ |
| `reg_period` | query | string | no | In what notation is time measured.<br>_one of: `day`, `month`, `year`_ |
| `language[]` | query | array<string> | no | List of languages. |
| `not_language[]` | query | array<string> | no | List of languages that won't be included. |
| `clans` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Has clans. |
| `min_admin_clans` | query | integer | no | Minimum number of clans, where account is administrator. |
| `max_admin_clans` | query | integer | no | Maximum number of clans, where account is administrator. |
| `min_owner_clans` | query | integer | no | Minimum number of clans, where account is owner. |
| `max_owner_clans` | query | integer | no | Maximum number of clans, where account is owner. |
| `country[]` | query | array<string> | no | List of allowed countries. |
| `not_country[]` | query | array<string> | no | List of disallowed countries. |
| `min_servers` | query | integer | no | Minimum count of servers. |
| `max_servers` | query | integer | no | Maximum count of servers. |
| `2fa` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Has two-factor authentication. |
| `min_full_credits` | query | integer | no | Minimum number of Nitro full credits. |
| `max_full_credits` | query | integer | no | Maximum number of Nitro full credits. |
| `min_basic_credits` | query | integer | no | Minimum number of Nitro basic credits. |
| `max_basic_credits` | query | integer | no | Maximum number of Nitro basic credits. |
| `min_orbs` | query | integer | no | Minimum number of Discord Orbs. |
| `max_orbs` | query | integer | no | Maximum number of Discord Orbs. |
| `has_badge` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Has badges. |
| `min_owner_members` | query | integer | no | Minimum number of subscribers in server, where account is owner. |
| `max_owner_members` | query | integer | no | Maximum number of subscribers in server, where account is owner. |
| `min_owner` | query | integer | no | Minimum number of servers, where account is owner. |
| `max_owner` | query | integer | no | Maximum number of servers, where account is owner. |
| `username_min` | query | integer | no | Minimum username length. |
| `username_max` | query | integer | no | Maximum username length. |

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

### GET `/tiktok`

**TikTok**

Operation ID: `Category.TikTok`

Displays a list of accounts in a specific category according to your parameters.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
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
| `email_type[]` | query | array<string> | no | Email type.<br>_unique items; items one of: `autoreg`, `native`, `no`_ |
| `item_domain` | query | string | no | Domain of native/autoreg email. |
| `tel` | query | string | no | Has linked mobile.<br>_one of: `yes`, `no`, `nomatter`_ |
| `reg` | query | integer | no | How old is the account.<br>_min: 0_ |
| `reg_period` | query | string | no | In what notation is time measured.<br>_one of: `day`, `month`, `year`_ |
| `followers_min` | query | integer | no | Minimum number of followers.<br>_min: 0_ |
| `followers_max` | query | integer | no | Maximum number of followers.<br>_min: 0_ |
| `post_min` | query | integer | no | Minimum number of posts.<br>_min: 0_ |
| `post_max` | query | integer | no | Maximum number of posts.<br>_min: 0_ |
| `like_min` | query | integer | no | Minimum number of likes.<br>_min: 0_ |
| `like_max` | query | integer | no | Maximum number of likes.<br>_min: 0_ |
| `coins_min` | query | integer | no | Minimum number of coins.<br>_min: 0_ |
| `coins_max` | query | integer | no | Maximum number of coins.<br>_min: 0_ |
| `cookie_login` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Login by cookies. |
| `verified` | query | string | no | Has verified.<br>_one of: `yes`, `no`, `nomatter`_ |
| `email` | query | string | no | Has linked email.<br>_one of: `yes`, `no`, `nomatter`_ |
| `can_stream` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Can stream. |
| `can_stream_studio` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Can stream via Live Studio. |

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

### GET `/instagram`

**Instagram**

Operation ID: `Category.Instagram`

Displays a list of accounts in a specific category according to your parameters.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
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
| `email_type[]` | query | array<string> | no | Email type.<br>_unique items; items one of: `autoreg`, `native`, `no`_ |
| `item_domain` | query | string | no | Domain of native/autoreg email. |
| `tel` | query | string | no | Has linked mobile.<br>_one of: `yes`, `no`, `nomatter`_ |
| `country[]` | query | array<string> | no | List of allowed countries. |
| `not_country[]` | query | array<string> | no | List of disallowed countries. |
| `cookies` | query | string | no | Login by cookies.<br>_one of: `yes`, `no`, `nomatter`_ |
| `login_without_cookies` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Login without cookies. |
| `followers_min` | query | integer | no | Minimum number of followers.<br>_min: 0_ |
| `followers_max` | query | integer | no | Maximum number of followers.<br>_min: 0_ |
| `post_min` | query | integer | no | Minimum number of posts.<br>_min: 0_ |
| `post_max` | query | integer | no | Maximum number of posts.<br>_min: 0_ |
| `reg` | query | integer | no | How old is the account.<br>_min: 0_ |
| `reg_period` | query | string | no | In what notation is time measured.<br>_one of: `day`, `month`, `year`_ |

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

### GET `/battlenet`

**BattleNet**

Operation ID: `Category.BattleNet`

Displays a list of accounts in a specific category according to your parameters.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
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
| `email_type[]` | query | array<string> | no | Email type.<br>_unique items; items one of: `native`, `no`_ |
| `item_domain` | query | string | no | Domain of native/autoreg email. |
| `eg` | query | integer | no | Guarantee type.<br>_one of: `0`, `1`_ |
| `game[]` | query | array<integer> | no | List of games. |
| `daybreak` | query | integer | no | Number of days the account has been offline.<br>_min: 0_ |
| `country[]` | query | array<string> | no | List of allowed countries. |
| `not_country[]` | query | array<string> | no | List of disallowed countries. |
| `tel` | query | string | no | Has linked mobile.<br>_one of: `yes`, `no`, `nomatter`_ |
| `edit_btag` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Can edit BattleTag. |
| `changeable_fn` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Can edit full name. |
| `real_id` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Real id. |
| `parent_control` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Has disabled parent control. |
| `no_bans` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Has no bans. |
| `balance_min` | query | integer | no | Minimum balance.<br>_min: 0_ |
| `balance_max` | query | integer | no | Maximum balance.<br>_min: 0_ |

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

### GET `/llm`

**LLM**

Operation ID: `Category.LLM`

Displays a list of accounts in a specific category according to your parameters.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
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
| `email_type[]` | query | array<string> | no | Email type.<br>_unique items; items one of: `native`, `no`_ |
| `item_domain` | query | string | no | Domain of native/autoreg email. |
| `subscription[]` | query | array<string> | no | List of allowed subscriptions.<br>_items one of: `chatgpteduplan`, `chatgptenterpriseplan`, `chatgptgoplan`, `chatgptplusplan`, `chatgptpro`, `chatgptprolite`, `chatgptquorumplan`, `claude_max_20x`, `claude_max_5x`, `claude_pro`, `claude_raven`, `cursor_enterprise`, `cursor_pro`, `cursor_pro_plus`, `cursor_ultra`, `grok_enterprise`, `grok_pro`, `grok_super_lite`, `grok_super_pro`_ |
| `subscription_length` | query | integer | no | Length of subscription.<br>_min: 0_ |
| `subscription_period` | query | string | no | In what notation is time measured.<br>_one of: `day`, `month`, `year`_ |
| `autorenewal` | query | string | no | Is auto renewal enabled.<br>_one of: `yes`, `no`, `nomatter`_ |
| `transactions` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Has transactions. |
| `reg` | query | integer | no | How old is the account.<br>_min: 0_ |
| `reg_period` | query | string | no | In what notation is time measured.<br>_one of: `day`, `month`, `year`_ |
| `service[]` | query | array<string> | no | List of allowed LLM services.<br>_items one of: `chatgpt`, `claude`, `cursor`, `grok`_ |
| `not_service[]` | query | array<string> | no | List of excluded LLM services.<br>_items one of: `chatgpt`, `claude`, `cursor`, `grok`_ |
| `kyc_verified` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | KYC verified. |
| `tel` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Has phone number. |
| `cookies` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Login by cookies. |
| `usage_percent_min` | query | integer | no | Min API usage percent. |
| `usage_percent_max` | query | integer | no | Max API usage percent. |
| `balance_min` | query | integer | no | Minimum prepaid balance. |
| `balance_max` | query | integer | no | Maximum prepaid balance. |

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

### GET `/vpn`

**VPN**

Operation ID: `Category.Vpn`

Displays a list of accounts in a specific category according to your parameters.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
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
| `service[]` | query | array<string> | no | List of allowed VPN services.<br>_unique items; items one of: `AdguardVPN`, `PIAVPN`, `cyberghostVPN`, `hotspotShieldVPN`, `mullvadVPN`, `planetVPN`, `pureVPN`, `tunnelbearVPN`, `ultraVPN`, `vanishVPN`, `vyprVPN`, `windscribeVPN`_ |
| `subscription_length` | query | integer | no | Length of subscription.<br>_min: 0_ |
| `subscription_period` | query | string | no | In what notation is time measured.<br>_one of: `day`, `month`, `year`_ |
| `autorenewal` | query | string | no | Is auto renewal enabled.<br>_one of: `yes`, `no`, `nomatter`_ |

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

### GET `/roblox`

**Roblox**

Operation ID: `Category.Roblox`

Displays a list of accounts in a specific category according to your parameters.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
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
| `email` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Has verified email. |
| `robux_min` | query | integer | no | Minimum robux. |
| `robux_max` | query | integer | no | Maximum robux. |
| `friends_min` | query | integer | no | Minimum friends. |
| `friends_max` | query | integer | no | Maximum friends. |
| `followers_min` | query | integer | no | Minimum number of followers.<br>_min: 0_ |
| `followers_max` | query | integer | no | Maximum number of followers.<br>_min: 0_ |
| `country` | query | array<string> | no | List of allowed countries. |
| `not_country` | query | array<string> | no | List of disallowed countries. |
| `reg` | query | integer | no | How old is the account.<br>_min: 0_ |
| `reg_period` | query | string | no | In what notation is time measured.<br>_one of: `day`, `month`, `year`_ |
| `subscription` | query | string | no | Name of subscription.<br>_one of: `Blackbird`, `RobloxPremium1000`, `RobloxPremium100012Months`, `RobloxPremium1000OneMonth`, `RobloxPremium2200`, `RobloxPremium2200OneMonth`, `RobloxPremium450`, `RobloxPremium450OneMonth`_ |
| `subscription_length` | query | integer | no | Length of subscription.<br>_min: 0_ |
| `subscription_period` | query | string | no | In what notation is time measured.<br>_one of: `day`, `month`, `year`_ |
| `autorenewal` | query | string | no | Is auto renewal enabled.<br>_one of: `yes`, `no`, `nomatter`_ |
| `xbox_connected` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Xbox connected to account. |
| `psn_connected` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | PSN connected to account. |
| `verified` | query | string | no | Has verified.<br>_one of: `yes`, `no`, `nomatter`_ |
| `age_verified` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Account is age verified via documents. |
| `incoming_robux_total_min` | query | integer | no | Minimum amount of incoming robux. |
| `incoming_robux_total_max` | query | integer | no | Maximum amount of incoming robux. |
| `limited_price_min` | query | integer | no | Minimum limited items value. |
| `limited_price_max` | query | integer | no | Maximum limited items value. |
| `gamepass_min` | query | integer | no | Minimum total Robux cost of all game passes in popular Roblox games.. |
| `gamepass_max` | query | integer | no | Maximum total Robux cost of all game passes in popular Roblox games.. |
| `game_donations` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Has game donations. |
| `inv_min` | query | integer | no | Minimum inventory value. |
| `inv_max` | query | integer | no | Maximum inventory value. |
| `ugc_limited_price_min` | query | integer | no | Minimum UGC limited items value. |
| `ugc_limited_price_max` | query | integer | no | Maximum UGC limited items value. |
| `credit_balance_min` | query | integer | no | Minimum credit balance. |
| `credit_balance_max` | query | integer | no | Maximum credit balance. |
| `offsale_min` | query | integer | no | Minimum offsale items count. |
| `offsale_max` | query | integer | no | Maximum offsale items count. |
| `voice` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Voice chat is available. |
| `age_group[]` | query | array<string> | no | List of allowed age groups. |
| `not_age_group[]` | query | array<string> | no | List of disallowed age groups. |
| `game_donation[]` | query | array<string> | no | Has donations in specific game(s) by place_id. |
| `donation_total` | query | object | no | Minimum R$ donated per game (keyed by place_id). |
| `donation_total_max` | query | object | no | Maximum R$ donated per game (keyed by place_id). |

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

### GET `/warface`

**Warface**

Operation ID: `Category.Warface`

Displays a list of accounts in a specific category according to your parameters.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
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
| `rank_min` | query | integer | no | Minimum rank.<br>_min: 0_ |
| `rank_max` | query | integer | no | Maximum rank.<br>_min: 0_ |
| `bonus_rank_min` | query | integer | no | Minimum bonus rank.<br>_min: 0_ |
| `bonus_rank_max` | query | integer | no | Maximum bonus rank.<br>_min: 0_ |
| `tel` | query | string | no | Has linked mobile.<br>_one of: `yes`, `no`, `nomatter`_ |
| `daybreak` | query | integer | no | Number of days the account has been offline.<br>_min: 0_ |
| `kredits_min` | query | integer | no | Minimum amount of Kredits. |
| `kredits_max` | query | integer | no | Maximum amount of Kredits. |
| `total_kredits_min` | query | integer | no | Minimum total donated Kredits. |
| `total_kredits_max` | query | integer | no | Maximum total donated Kredits. |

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

### GET `/minecraft`

**Minecraft**

Operation ID: `Category.Minecraft`

Displays a list of accounts in a specific category according to your parameters.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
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
| `subscription` | query | string | no | Name of subscription.<br>_one of: `PC Game Pass`, `Xbox Game Pass Ultimate`_ |
| `subscription_length` | query | integer | no | Length of subscription.<br>_min: 0_ |
| `subscription_period` | query | string | no | In what notation is time measured.<br>_one of: `day`, `month`, `year`_ |
| `autorenewal` | query | string | no | Is auto renewal enabled.<br>_one of: `yes`, `no`, `nomatter`_ |
| `java` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Has java edition. |
| `bedrock` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Has bedrock edition. |
| `dungeons` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Has Minecraft Dungeons. |
| `legends` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Has Minecraft Legends. |
| `change_nickname` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Can change nickname. |
| `capes[]` | query | array<string> | no | List of capes. |
| `capes_min` | query | integer | no | Minimum number of capes. |
| `capes_max` | query | integer | no | Maximum number of capes. |
| `country[]` | query | array<string> | no | List of allowed countries. |
| `not_country[]` | query | array<string> | no | List of disallowed countries. |
| `hypixel_ban` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Has active Hypixel ban. |
| `hypixel_skyblock_api_enabled` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Is API enabled in Hypixel Skyblock. |
| `rank_hypixel[]` | query | array<string> | no | Rank on hypixel.<br>_items one of: `MVP`, `MVP+`, `MVP++`, `VIP`, `VIP+`, `YOUTUBE`_ |
| `level_hypixel_min` | query | integer | no | Minimum number of level hypixel. |
| `level_hypixel_max` | query | integer | no | Maximum number of level hypixel. |
| `achievement_hypixel_min` | query | integer | no | Minimum number of achievement hypixel. |
| `achievement_hypixel_max` | query | integer | no | Maximum number of achievement hypixel. |
| `level_hypixel_skyblock_min` | query | integer | no | Minimum level on Hypixel SkyBlock. |
| `level_hypixel_skyblock_max` | query | integer | no | Maximum level on Hypixel SkyBlock. |
| `net_worth_hypixel_skyblock_min` | query | integer | no | Minimum net worth on Hypixel SkyBlock. |
| `net_worth_hypixel_skyblock_max` | query | integer | no | Maximum net worth on Hypixel SkyBlock. |
| `reg` | query | integer | no | How old is the account.<br>_min: 0_ |
| `reg_period` | query | string | no | In what notation is time measured.<br>_one of: `day`, `month`, `year`_ |
| `last_login_hypixel` | query | integer | no | How old is the last login account. |
| `last_login_hypixel_period` | query | string | no | In what notation is time measured.<br>_one of: `day`, `month`, `year`_ |
| `can_change_details` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Can change details. |
| `nickname_length_min` | query | integer | no | Minimum number of characters in nickname. |
| `nickname_length_max` | query | integer | no | Maximum number of characters in nickname. |
| `hypixel_ban_parsed` | query | [YesNoNoMatterScheme](models.md#yesnonomatterscheme) | no | Was Hypixel ban parsed by Market. |
| `minecoins_min` | query | integer | no | Minimum number of Minecoins. |
| `minecoins_max` | query | integer | no | Maximum number of Minecoins. |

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

### GET `/hytale`

**Hytale**

Operation ID: `Category.Hytale`

Displays a list of accounts in a specific category according to your parameters.

Requires authentication. Scope: `market`

**Parameters**

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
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
| `edition[]` | query | array<string> | no | List of allowed editions.<br>_items one of: `base`, `deluxe`, `founder`_ |
| `profiles_min` | query | integer | no | Minimum number of profiles with game. |
| `profiles_max` | query | integer | no | Maximum number of profiles with game. |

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
