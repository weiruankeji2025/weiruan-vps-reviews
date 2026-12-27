#!/usr/bin/env python3
"""Validate data/reviews.json and that index.html embeds the same data.
Stdlib only. Exit 1 on any error. No fabricated benchmarks allowed:
entries must declare unverified items and a verified_date + source.
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATEGORIES = {"vps", "home-broadband", "dedicated"}
STOCK = {"sold_out", "in_stock", "unknown", "owned"}
CURRENCIES = {"USD", "CNY"}
PERIODS = {"month", "year"}
REQUIRED = ["id","vendor","model","category","price_amount","price_currency",
            "price_period","price_note","region","line","specs","stock_status",
            "stock_note","verified_date","source_label","source_url",
            "unverified","risks"]
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
# Words that would imply a measured benchmark we do not have.
BANNED = ["跑分实测", "延迟实测为", "实测带宽为", "iperf 实测"]
# "实测延迟" is only banned when not negated as 未实测延迟 (honest disclosure).
BANNED_RE = re.compile(r"(?<!未)实测延迟")

def validate(data):
    errors = []
    if data.get("schema_version") != 1:
        errors.append("schema_version must be 1")
    if not DATE_RE.match(str(data.get("updated_at", ""))):
        errors.append("updated_at must be YYYY-MM-DD")
    entries = data.get("entries")
    if not isinstance(entries, list) or not entries:
        return errors + ["entries must be a non-empty list"]
    seen = set()
    for i, e in enumerate(entries):
        tag = e.get("id", f"#{i}")
        for f in REQUIRED:
            if f not in e:
                errors.append(f"{tag}: missing {f}")
        if e.get("id") in seen:
            errors.append(f"{tag}: duplicate id")
        seen.add(e.get("id"))
        if e.get("category") not in CATEGORIES:
            errors.append(f"{tag}: bad category {e.get('category')}")
        if e.get("stock_status") not in STOCK:
            errors.append(f"{tag}: bad stock_status {e.get('stock_status')}")
        if e.get("price_currency") not in CURRENCIES:
            errors.append(f"{tag}: bad currency")
        if e.get("price_period") not in PERIODS:
            errors.append(f"{tag}: bad period")
        if not isinstance(e.get("price_amount"), (int, float)) or e["price_amount"] <= 0:
            errors.append(f"{tag}: price_amount must be > 0")
        if not DATE_RE.match(str(e.get("verified_date", ""))):
            errors.append(f"{tag}: verified_date must be YYYY-MM-DD")
        if not e.get("source_label"):
            errors.append(f"{tag}: source_label required")
        url = e.get("source_url")
        if url is not None and not str(url).startswith("https://"):
            errors.append(f"{tag}: source_url must be https or null")
        if not isinstance(e.get("unverified"), list) or not e["unverified"]:
            errors.append(f"{tag}: unverified must be a non-empty list")
        if not isinstance(e.get("risks"), list):
            errors.append(f"{tag}: risks must be a list")
        blob = json.dumps(e, ensure_ascii=False)
        for w in BANNED:
            if w in blob:
                errors.append(f"{tag}: banned fabricated-benchmark wording: {w}")
        if BANNED_RE.search(blob):
            errors.append(f"{tag}: banned fabricated-benchmark wording: 实测延迟")
    return errors

def main():
    data = json.loads((ROOT / "data/reviews.json").read_text(encoding="utf-8"))
    errors = validate(data)
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    m = re.search(r'<script id="reviews-data" type="application/json">(.*?)</script>', html, re.S)
    if not m:
        errors.append("index.html: embedded reviews-data not found")
    else:
        try:
            embedded = json.loads(m.group(1))
            if embedded != data:
                errors.append("index.html embedded data != data/reviews.json (regenerate)")
        except json.JSONDecodeError as exc:
            errors.append(f"index.html embedded JSON invalid: {exc}")
    if errors:
        print("INVALID:"); [print(" -", e) for e in errors]; return 1
    print(f"OK: {len(data['entries'])} entries, updated {data['updated_at']}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
