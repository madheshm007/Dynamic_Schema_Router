from src.brand_matcher import BrandMatcher
from src.normalizer import decimal_to_fraction, normalize_uom

print("=== Running Final Member 1 Integration Checks ===")

# Test 1: Decimal & Fraction rules
assert decimal_to_fraction(50.25) == "50-1/4"
assert decimal_to_fraction(24.25) == "24-1/4"
print("[PASS] Fractions: 50.25 -> 50-1/4, 24.25 -> 24-1/4")

# Test 2: UOM Spacing and Casing rules
assert normalize_uom("120v") == "120 V"
assert normalize_uom("15a") == "15 A"
assert normalize_uom("47 dba") == "47 dBA"
assert normalize_uom("24 in x 24.25 in") == "24 in x 24-1/4 in"
print("[PASS] UOM Standards: Casing, Spacing, and Cross Dimensions valid.")

# Test 3: Placeholder rejection
matcher = BrandMatcher()
assert matcher.match_brand("-- Unbranded --") == ""
assert matcher.match_brand("-- No Unilog Brand --") == ""
print("[PASS] Placeholders correctly stripped to empty string.")

print("\n🎉 ALL TESTS PASSED: Member 1 Code is complete and production-ready!")