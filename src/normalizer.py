import re
import math
from fractions import Fraction

# Approved industrial UOM mappings & strict casing rules
UOM_LOOKUP = {
    "inches": "in", "inch": "in", "in.": "in", "in": "in", "IN": "in", "IN.": "in", "\"": "in",
    "feet": "ft", "foot": "ft", "ft.": "ft", "ft": "ft", "FT": "ft", "'": "ft",
    "pounds": "lb", "pound": "lb", "lbs": "lb", "lbs.": "lb", "lb": "lb", "LB": "lb",
    "psi": "psi", "PSI": "psi", "Psi": "psi",
    "volts": "V", "volt": "V", "v": "V", "V": "V", "VOLTS": "V",
    "amps": "A", "amp": "A", "ampere": "A", "a": "A", "A": "A", "AMPS": "A",
    "dba": "dBA", "DBA": "dBA", "db": "dBA", "dBA": "dBA",
    "gpm": "gpm", "GPM": "gpm", "hz": "Hz", "HZ": "Hz", "Hz": "Hz",
}

def decimal_to_fraction(val: float, max_denominator: int = 64) -> str:
    """Converts decimal numbers into trade fraction notation (e.g. 50.25 -> 50-1/4)."""
    if val is None or (isinstance(val, float) and math.isnan(val)):
        return ""
    
    try:
        val = float(val)
    except (ValueError, TypeError):
        return str(val)
    
    whole = math.floor(val)
    frac = val - whole
    
    if math.isclose(frac, 0.0, abs_tol=1e-5):
        return str(whole)
    
    f = Fraction(frac).limit_denominator(max_denominator)
    
    if whole > 0:
        return f"{whole}-{f.numerator}/{f.denominator}"
    return f"{f.numerator}/{f.denominator}"

def normalize_uom(text: str) -> str:
    """Fixes unit spacing (24in -> 24 in), casing (150PSI -> 150 psi), and cross dimensions."""
    if not text or not isinstance(text, str):
        return ""
    
    # 1. Convert decimals embedded in dimension strings (e.g. 50.25 in -> 50-1/4 in)
    def frac_replacer(match):
        dec_num = float(match.group(1))
        unit = match.group(2) if match.group(2) else ""
        converted = decimal_to_fraction(dec_num)
        return f"{converted} {unit}".strip()
    
    cleaned = re.sub(r'(\d+\.\d+)\s*([a-zA-Z"\'#]*)', frac_replacer, text.strip())

    # 2. Enforce single space before unit and correct unit casing
    pattern = r'(\d+(?:-\d+/\d+|\.\d+|/\d+)?)\s*([a-zA-Z"\'#]+)'
    
    def uom_replacer(match):
        val, unit = match.group(1), match.group(2)
        norm_unit = UOM_LOOKUP.get(unit.strip(), unit.strip())
        return f"{val} {norm_unit}"
    
    cleaned = re.sub(pattern, uom_replacer, cleaned)
    
    # 3. Standardize dimension cross spacing ('24 in x 24-1/4 in')
    cleaned = re.sub(r'\s*([xX×])\s*', r' x ', cleaned)
    
    return cleaned.strip()