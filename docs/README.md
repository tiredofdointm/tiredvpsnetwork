# Lolzteam Public API: Market

**Version:** 1.1.96

## Servers

- `https://prod-api.lzt.market` — Production.
- `https://api.lzt.market` — Production Alternative.

## Overview

## [Forum API](https://lolzteam.readme.io/)

## [Telegram chat](https://t.me/lztmarket_api)

## Free API Client packages

* [Node.js](https://github.com/NztForum/node-lzt) - [Documentation](https://github.com/NztForum/node-lzt/blob/master/docs-ru.md)
* [Python](https://github.com/AS7RIDENIED/LOLZTEAM) - [Documentation](https://github.com/AS7RIDENIED/LOLZTEAM/blob/main/Documentation/Market.md)
* [C#](https://github.com/fanidamn/LolzMarketAPI) - [Documentation](https://github.com/fanidamn/LolzMarketAPI/blob/main/README.md)

## About Market API

Market API almost completely repeats WEB requests. Query parameters match. The only differences are the presence of PUT and DELETE methods.[https://lzt.market/113509951/tag/add?tag_id=10](https://lzt.market/113509951/tag/add?tag_id=10)
For example, a request to reserve an account on the WEB looks like this: `lzt.market/market/{item_id}/tag/add?tag_id={tag_id}`, and an API request looks like this: `api.lzt.market/{item_id}/tag/add?tag_id={tag_id}`.

## Rate limit

120 requests per minute (0.5 seconds delay between requests)
If you exceed the limit, you will receive an error message and response code 429.

## Search limit

20 requests per minute for only **Category Search** methods (3 seconds delay between per request).
If you exceed the limit, you will receive an error message and response code 429.

## Authorization & Token configuration

For using this API you need to create API Client and get Access Token with **market** scope.

You can pass the token as a query parameter or in the request headers

* Query parameter: **oauth_token=*token***
* Header: **Authorization**: "**Bearer *token***"

## Content-Type

API always returns the response as application/json (With few exceptions).
You should send requests to API with application/json or application/x-www-form-urlencoded content type.

## Is for free access?

To use the market api, you need to have 200 sympathies, or you can purchase monthly subscription [here](https://zelenka.guru/account/upgrades).

You can import the API into Postman using [this](https://raw.githubusercontent.com/AS7RIDENIED/LOLZTEAM/main/Official%20Documentation/market.json) file.

## Endpoints by category

124 endpoints across 16 categories.

| Category | Endpoints | Documentation |
| --- | --- | --- |
| Category Search | 25 | [category-search.md](category-search.md) |
| Categories | 3 | [categories.md](categories.md) |
| Accounts list | 6 | [accounts-list.md](accounts-list.md) |
| Tags | 5 | [tags.md](tags.md) |
| Accounts managing | 44 | [accounts-managing.md](accounts-managing.md) |
| Account managing | 1 | [account-managing.md](account-managing.md) |
| Cart | 3 | [cart.md](cart.md) |
| Account purchasing | 6 | [account-purchasing.md](account-purchasing.md) |
| Custom Discounts | 4 | [custom-discounts.md](custom-discounts.md) |
| Account publishing | 4 | [account-publishing.md](account-publishing.md) |
| Profile | 2 | [profile.md](profile.md) |
| Invoices | 3 | [invoices.md](invoices.md) |
| Payments | 12 | [payments.md](payments.md) |
| Proxy | 3 | [proxy.md](proxy.md) |
| IMAP | 2 | [imap.md](imap.md) |
| Batch requests | 1 | [batch-requests.md](batch-requests.md) |

## Reference

- [Data Models](models.md)

> Generated from `market.json` by `scripts/generate_docs.py`. Do not edit these files by hand — update the spec and regenerate.
