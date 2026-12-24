import json
from pathlib import Path
from typing import Any

DATA_DIR = Path(__file__).resolve().parent / "data"


def load_json_list(filename: str) -> list[dict[str, Any]]:
    path = DATA_DIR / filename
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8") as f:
        data = json.load(f)
    return data if isinstance(data, list) else []


def load_pk_catalog() -> list[dict[str, Any]]:
    rows = load_json_list("pk_catalog.json")
    cleaned: list[dict[str, Any]] = []
    for row in rows:
        try:
            price = int(row.get("price_pkr", 0))
        except (TypeError, ValueError):
            price = 0
        cleaned.append(
            {
                "id": str(row.get("id", "")),
                "brand": str(row.get("brand", "Unknown")),
                "title": str(row.get("title", "Untitled Item")),
                "gender": str(row.get("gender", "Unisex")),
                "tradition": str(row.get("tradition", "Western")),
                "category": str(row.get("category", "Apparel")),
                "color": str(row.get("color", "Neutral")),
                "pattern": str(row.get("pattern", "Plain")),
                "occasion": list(row.get("occasion", [])),
                "season": list(row.get("season", [])),
                "price_pkr": price,
                "currency": str(row.get("currency", "PKR")),
                "product_url": str(row.get("product_url", "")),
                "last_updated": str(row.get("last_updated", "")),
                "is_placeholder_price": bool(row.get("is_placeholder_price", True)),
            }
        )
    return cleaned


def load_aesthetics() -> list[dict[str, Any]]:
    return load_json_list("aesthetics.json")
