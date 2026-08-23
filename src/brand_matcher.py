import os
import glob
import pandas as pd
from rapidfuzz import process, fuzz

INVALID_PLACEHOLDERS = {
    "-- unbranded --", "-- no unilog brand --", 
    "-- no dib brand --", "unbranded", "none", "nan", "", "-- unbranded--"
}

class BrandMatcher:
    def __init__(self, brand_file_path: str = None):
        """Loads canonical brands and manufacturer names with legal symbols."""
        self.canonical_brands = []
        self.brand_mapping = {}
        
        # 1. Look for reference files if no explicit path is given
        if brand_file_path is None:
            matches = glob.glob("data/reference/*Brand*.xlsx") + glob.glob("data/reference/*brand*.xlsx")
            if matches:
                brand_file_path = matches[0]

        if brand_file_path and os.path.exists(brand_file_path):
            try:
                df = pd.read_excel(brand_file_path)
                
                # Check for standard brand column headers
                target_col = None
                for col in ["BRAND_NAME", "BRAND NAME", "Brand Name", "MANUFACTURER_NAME", "Manufacturer Name"]:
                    if col in df.columns:
                        target_col = col
                        break
                
                if target_col is None and not df.empty:
                    target_col = df.columns[0]
                
                if target_col:
                    raw_list = df[target_col].dropna().astype(str).unique().tolist()
                    self.canonical_brands = [b.strip() for b in raw_list if b.strip().lower() not in INVALID_PLACEHOLDERS]
            except Exception as e:
                print(f"Warning: Could not read brand file: {e}")

    def match_brand(self, raw_input: str, threshold: float = 70.0) -> str:
        """Matches messy raw input strings to the exact canonical brand name."""
        if not raw_input or not isinstance(raw_input, str):
            return ""
        
        cleaned = raw_input.strip()
        if cleaned.lower() in INVALID_PLACEHOLDERS:
            return ""
        
        if not self.canonical_brands:
            return cleaned
        
        # Fuzzy match against the canonical list
        match = process.extractOne(
            cleaned, 
            self.canonical_brands, 
            scorer=fuzz.token_sort_ratio
        )
        
        if match and match[1] >= threshold:
            return match[0]
        
        return cleaned