# Lolzteam Market API — Documentation

Human-readable Markdown documentation for the **Lolzteam Public API: Market**,
generated directly from its OpenAPI 3.1 specification.

- **[Browse the documentation »](docs/README.md)**
- Source specification: [`market.json`](market.json)
  (OpenAPI 3.1.0, version 1.1.96)

The spec itself comes from the official
[LOLZTEAM](https://github.com/AS7RIDENIED/LOLZTEAM) repository. This repository
turns it into browsable Markdown so the endpoints, parameters, request bodies,
responses and data models can be read on GitHub without an OpenAPI viewer.

## What's here

| Path | Description |
| --- | --- |
| `market.json` | The OpenAPI 3.1 specification — the single source of truth. |
| `docs/` | Generated Markdown documentation (index, one page per category, and a data-model reference). |
| `scripts/generate_docs.py` | Regenerates everything under `docs/` from `market.json`. |

The documentation covers **124 endpoints** across **16 categories**, plus
**21 data models**.

## Documentation layout

- [`docs/README.md`](docs/README.md) — overview, servers, authentication, rate
  limits, and an index of every category.
- `docs/<category>.md` — every endpoint in a category, with its parameters,
  request body, and responses (including example payloads).
- [`docs/models.md`](docs/models.md) — the shared schemas referenced by request
  and response bodies.

## Regenerating the docs

The files under `docs/` are generated — do not edit them by hand. Update the
spec (or the generator) and re-run:

```bash
python3 scripts/generate_docs.py
```

Options:

```
--spec PATH   Path to the OpenAPI JSON (default: market.json)
--out  DIR    Output directory for the Markdown (default: docs)
```

The generator uses only the Python 3 standard library, so there is nothing to
install.

## Updating the specification

To refresh against the latest upstream spec:

```bash
curl -L -o market.json \
  "https://raw.githubusercontent.com/AS7RIDENIED/LOLZTEAM/main/Official%20Documentation/market.json"
python3 scripts/generate_docs.py
```

Then review the diff under `docs/` before committing.
