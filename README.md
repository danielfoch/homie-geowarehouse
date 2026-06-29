# Homie GeoWarehouse

Public-safe Homie workflow for pulling Ontario property facts from GeoWarehouse through TorontoMLS/MLS Tools.

This repo intentionally contains no credentials, cookies, screenshots, or portal data. It is a reusable operating procedure plus a small helper for parsing authorized plain-text report exports.

Core workflow lives in `SKILL.md`.

Quick easement triage:

```bash
python3 scripts/triage-legal-description.py "LT 12 PL 1234; S/T ABC123"
```

If the legal description contains `S/T`, `SUBJECT TO`, `RIGHT OF WAY`, `R.O.W.`, or `EASEMENT`, treat it as a signal to pull full title before giving a firm answer.
