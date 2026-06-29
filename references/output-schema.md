# Output Schema

Use this shape for a single property lookup.

```json
{
  "requested_address": "520 Aberdeen Ave",
  "matched_address": "",
  "match_status": "matched | ambiguous | not_found | blocked",
  "confidence": "high | medium | low",
  "source": "GeoWarehouse via TorontoMLS/MLS Tools",
  "source_timestamp": "",
  "property": {
    "pin": "",
    "arn_or_roll": "",
    "legal_description": "",
    "easement_triage": {
      "status": "likely | not_visible | unknown",
      "matched_terms": [],
      "reason": "",
      "title_search_recommended": false
    },
    "property_type": "",
    "municipality": "",
    "lro": "",
    "lot_area": "",
    "frontage": "",
    "depth": "",
    "zoning": "",
    "assessment": ""
  },
  "ownership": {
    "registered_owner": "",
    "owner_mailing_address": ""
  },
  "sales": {
    "last_sale_date": "",
    "last_sale_price": "",
    "previous_sales": []
  },
  "notes": [],
  "blocked_reason": ""
}
```
