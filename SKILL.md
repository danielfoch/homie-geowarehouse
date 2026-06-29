---
name: homie-geowarehouse
description: Use TorontoMLS/MLS Tools to access GeoWarehouse, search Ontario properties, and extract owner, sale, PIN, legal, lot, and site details with 2FA guardrails.
---

# Homie GeoWarehouse

Use this skill when Dan asks Homie/Clyde to pull property information from GeoWarehouse through TorontoMLS, MLS Tools, TRREB/PropTx, or OntarioMLP.

## Hard Rules

- Do not store MLS, GeoWarehouse, TRREB, PropTx, PIN, password, OTP, 2FA code, cookie, session token, screenshot, or portal export in this repo.
- Do not bypass 2FA, CAPTCHA, rate limits, role checks, paid reports, or access controls.
- Stop and ask Dan for the fresh 2FA code only after the login form accepts the user ID/PIN and the OTP field is visible.
- If the user ID/PIN is rejected, stop. Do not retry more than once unless Dan confirms the corrected credential.
- Treat GeoWarehouse as the source of truth, but verify the selected result address/PIN before extracting details.
- Do not guess ownership. Distinguish registered owner, mailing address, occupant/operator, and listing contact.

## Done

A single-property lookup is done when you have:

- Verified the GeoWarehouse result matches the requested property.
- Extracted visible property facts into the output schema in `references/output-schema.md`.
- Checked the legal description for easement/right-of-way signals, especially `S/T` / `SUBJECT TO`.
- Captured source timestamp, confidence, and any ambiguity.
- Reported any inaccessible fields clearly.

## Browser Route

Use the OpenClaw managed browser with the user's authenticated session where possible.

Primary route:

1. Open `https://torontomls.net`.
2. Enter Dan-provided user ID/PIN at runtime.
3. If rejected, stop and ask for corrected login.
4. If OTP appears, ask Dan for the current 2FA code and enter it immediately.
5. Open `MLS Tools`.
6. Click `GeoWarehouse`.
7. Search the full property address.

Alternate route:

1. Open `https://ontariomlp.ca/real-estate-tools/mls-tools/`.
2. Complete the same login/2FA flow if prompted.
3. Click `GeoWarehouse`.

Detailed click-path notes live in `references/geowarehouse-access-sop.md`.

## Property Search

For `520 Aberdeen Ave` or similar:

1. Search the full civic address first.
2. Select the correct municipality/LRO region if GeoWarehouse asks.
3. Compare returned address, map pin, postal code, PIN, and legal description.
4. If multiple results appear, mark the lookup ambiguous until the correct parcel is clear.
5. Open the property report or visible detail panel.

## Extract

Capture visible fields only:

- GeoWarehouse address
- PIN / ARN / roll number where visible
- registered owner name
- owner mailing address if visible and permitted
- legal description
- property type
- last sale date
- last sale price
- lot area
- frontage/depth only when explicitly shown
- year built, units, zoning, assessment, or site details when visible
- report timestamp
- confidence and notes

Use `scripts/extract-report-text.py` only on locally saved plain-text report exports. Never feed it credentials, OTPs, cookies, or screenshots.

## Easement / Right-of-Way Triage

Before recommending a paid title search, inspect the legal description.

Decision rule:

- If the legal description contains `S/T`, `SUBJECT TO`, `SUBJ TO`, `SUBJECT TO EASEMENT`, `RIGHT OF WAY`, `R.O.W.`, or similar language, flag likely registered title qualifications and recommend pulling full title before giving the client a firm answer.
- If the legal description does not contain those signals, say no easement/right-of-way signal is visible from the legal description, but do not represent it as a full title opinion.
- If the legal description is missing, truncated, image-only, or ambiguous, mark easement status as `unknown` and recommend either getting the full legal description or pulling title.

Client-facing language:

> I can usually do a quick first pass from the legal description. If it says `S/T`, that means "subject to", which often points to an easement, right-of-way, or similar registered interest. If that shows up, the next step is a proper title pull.

## Report Back

Keep the user-facing summary short:

- Property match status
- Owner / sale / lot headline
- Legal-description easement triage: `likely`, `not visible`, or `unknown`
- Any material investor notes
- Missing or ambiguous fields
- Source timestamp
