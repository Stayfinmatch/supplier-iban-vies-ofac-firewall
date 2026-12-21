#!/usr/bin/env python3
"""Deterministic offline unit tests for ISO-13616 IBAN MOD-97 supplier invoice validation."""
import re
import unittest


def validate_iban_mod97(raw_iban: str) -> bool:
    clean = re.sub(r"\s+", "", str(raw_iban or "")).upper()
    if not re.match(r"^[A-Z]{2}[0-9]{2}[A-Z0-9]{11,30}$", clean):
        return False
    rearranged = clean[4:] + clean[:4]
    digits = "".join(str(ord(c) - 55) if "A" <= c <= "Z" else c for c in rearranged)
    return int(digits) % 97 == 1


class TestIso13616IbanFirewall(unittest.TestCase):
    def test_valid_european_ibans(self) -> None:
        self.assertTrue(validate_iban_mod97("DE89 3704 0044 0532 0130 00"))
        self.assertTrue(validate_iban_mod97("GB29 NWBK 6016 1331 9268 19"))
        self.assertTrue(validate_iban_mod97("NL91 ABNA 0417 1643 00"))

    def test_tampered_bec_iban_rejected(self) -> None:
        self.assertFalse(validate_iban_mod97("DE89 3704 0044 0532 0130 01"))
        self.assertFalse(validate_iban_mod97("INVALID_IBAN"))


if __name__ == "__main__":
    unittest.main()
