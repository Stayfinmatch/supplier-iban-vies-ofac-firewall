#!/usr/bin/env python3
"""Zero-dependency CLI for Supplier Invoice IBAN, VIES VAT & OFAC verification."""
import argparse
import json
import os
import urllib.error
import urllib.request

DEFAULT_BASE = os.environ.get("SKDATALABS_API_BASE", "https://api.skdatalabs.com").rstrip("/")


def call_api(url: str, payload: dict, api_key: str = "") -> dict:
    headers = {"Content-Type": "application/json", "Accept": "application/json", "User-Agent": "SKDL-IBAN-CLI/1.0"}
    if api_key:
        headers["X-API-Key"] = api_key
    req = urllib.request.Request(url, data=json.dumps(payload).encode("utf-8"), headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8", errors="replace"))
    except urllib.error.HTTPError as e:
        raw = e.read().decode("utf-8", errors="replace")
        raise SystemExit(f"HTTP {e.code}: {raw[:400]}")


def main() -> None:
    ap = argparse.ArgumentParser(description="Verify supplier invoice IBAN, GLEIF LEI, EU VIES VAT & OFAC.")
    ap.add_argument("--supplier", required=True, help="Supplier legal name")
    ap.add_argument("--iban", required=True, help="Supplier invoice IBAN")
    ap.add_argument("--country", required=True, help="Expected ISO-2 country code (e.g. DE, FR, GB)")
    ap.add_argument("--vat", default="", help="Optional EU VAT / Tax ID")
    ap.add_argument("--baseline-iban", default="", help="Optional previously approved IBAN for BEC swap detection")
    ap.add_argument("--amount", type=float, default=25000, help="Invoice amount in USD")
    ap.add_argument("--api-key", default=os.environ.get("SKDATALABS_API_KEY", ""), help="Optional Whop API key")
    args = ap.parse_args()

    if args.api_key:
        url = f"{DEFAULT_BASE}/v1/kyb/invoice-risk"
        payload = {
            "supplier_name": args.supplier,
            "iban": args.iban,
            "expected_country": args.country,
            "vat_id": args.vat or None,
            "expected_baseline_iban": args.baseline_iban or None,
            "amount_usd": args.amount,
        }
    else:
        url = f"{DEFAULT_BASE}/v1/public/terminal-demo"
        payload = {
            "action": "iban_invoice_risk",
            "params": {
                "supplier_name": args.supplier,
                "iban": args.iban,
                "expected_country": args.country,
                "vat_id": args.vat,
                "expected_baseline_iban": args.baseline_iban,
                "amount_usd": args.amount,
            },
        }
    result = call_api(url, payload, api_key=args.api_key)
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
