# Culture Atlas

Culture Atlas collects public records on 2,091 museums and cultural spaces in 156 countries, each linked to its source. Journalists, researchers and visitors can use it to see who funds a space and check the evidence themselves.

Through Undocumented History, anyone can add a space missing from the map or information about one already listed, such as who funded it, who ran it or what happened there. Contributions can be typed or spoken, and each is reviewed by a person before it is published.

**Live:** https://vasspolina.github.io/Culture-Atlas/

## Run locally

No build step or dependencies. From the repository root:

```bash
python3 -m http.server 8080
```

Then open http://localhost:8080.

To test the Share information form against a local backend, run the report API ([docs/api.md](docs/api.md)), set `window.ATLAS_REPORT_API_URL` in `assets/config.js` to its address, and add the page's local origin to `ALLOWED_ORIGINS`.

## Project structure

```
index.html         The atlas app
reports-admin.html Moderation page for whistleblower reviews
assets/, fonts/    Styles, scripts, images, typefaces, and the money-map data
institutions.json  The dataset
server/            Express API for whistleblower reviews
prisma/            Prisma schema (the SQLite database file is not committed)
worker/            Chat proxy (Cloudflare Worker) and its tests
editor/            Local editor for institutions.json (run tools/editor.py; not deployed)
tools/             Data pipeline: cleaning, grading, embedding, money maps, importers, claim checks
data/              Research sources and inputs behind the dataset (see data/README.md)
docs/              Feature, design, API, data and deployment documentation
sw.js              Service worker (network-first, same-origin cache)
.github/workflows/ Tests, and deployment to GitHub Pages on push to main
```

## Documentation

| Doc | Covers |
|---|---|
| [docs/features.md](docs/features.md) | Chat, globe and map, money maps, studies, influence and gossip modes |
| [docs/design.md](docs/design.md) | Layout rules and how to edit the page |
| [docs/api.md](docs/api.md) | Whistleblower reviews, the report API, the chat proxy |
| [docs/data.md](docs/data.md) | Dataset schema, display rules, ratings, verification, the data editor |
| [docs/deploying.md](docs/deploying.md) | Deploying to GitHub Pages |
| [data/README.md](data/README.md) | The research files behind the dataset |
| [tools/README.md](tools/README.md) | The data pipeline scripts |
