# Supplier Invoice IBAN, VIES VAT & OFAC Firewall

[![Try 3 Free Live Checks](https://img.shields.io/badge/Live_Demo-3_Free_Checks_(No_Login)-0ea5e9?style=for-the-badge)](https://skdatalabs.com/iban-firewall)
[![Whop](https://img.shields.io/badge/Whop-$29--$79%2Fmo-ff6243?style=for-the-badge)](https://skdatalabs.com/iban-firewall)
[![API.market](https://img.shields.io/badge/API.market-SKVerity_Firewall-2563eb?style=for-the-badge)](https://api.market/store/sk-data-labs/skverity-payment-firewall)

One compromised supplier PDF can cost **$25,000+** in an irreversible wire. Verify every invoice in **1 second** before your finance team hits Send.

> **Zero-login live test (3 free checks, no card):** [skdatalabs.com/iban-firewall](https://skdatalabs.com/iban-firewall)

## Every Check Outputs `PASS / HOLD / BLOCK`

- **IBAN ISO-13616 MOD-97 & Country Match:** catches fabricated IBANs and cross-border BEC account swaps.
- **Live Corporate Registries:** GLEIF LEI, EU VIES VAT, French INSEE, UK Companies House & US State SOS.
- **OFAC SDN & EU/UK Sanctions Screening:** checks 26,300+ sanctioned entities in real time.
- **Account Continuity Guard:** compares against a supplier's prior verified IBAN to flag sudden bank swaps.
- **1-Click Official Proof Links:** direct links to GLEIF Record, EU VIES & OFAC Search.

## Quick Start (Zero Dependencies — Python 3.9+)

```bash
git clone https://github.com/Stayfinmatch/supplier-iban-vies-ofac-firewall.git
cd supplier-iban-vies-ofac-firewall

# Free guest preview (no API key needed)
python3 verify_invoice.py --supplier "Siemens Aktiengesellschaft" --iban DE89370400440532013000 --country DE

# Paid mode (1,500-7,500 checks/mo via Whop key)
export SKDATALABS_API_KEY="YOUR_WHOP_KEY"
python3 verify_invoice.py --supplier "Siemens Aktiengesellschaft" --iban DE89370400440532013000 --country DE --vat DE129274202
```

## Pricing

- **Free Guest Preview:** 3 live checks / hr — [skdatalabs.com/iban-firewall](https://skdatalabs.com/iban-firewall)
- **Starter ($29/mo):** 1,500 live checks/mo + CSV/JSON receipts + REST/MCP API
- **Pro Finance Desk ($79/mo):** 7,500 live checks/mo + 250 watched supplier baselines
