import pandas as pd
import os

# Ensure the destination folder exists
os.makedirs("data/reference", exist_ok=True)

# 1. Create sample Brand master file
brands_data = {
    "MANUFACTURER_NAME": ["Frigidaire", "General Electric", "Rheem Manufacturing", "Moen Incorporated", "Kohler Co."],
    "MANUFACTURER_CODE": ["FRIG", "GE", "RHEEM", "MOEN", "KOHL"],
    "BRAND_NAME": ["FRIGIDAIRE®", "GE®", "Rheem®", "Moen®", "KOHLER®"],
    "BRAND_CODE": ["FRIG_01", "GE_01", "RHEEM_01", "MOEN_01", "KOHL_01"]
}
pd.DataFrame(brands_data).to_excel("data/reference/UniCat_Manufacturer_and_Brand_List.xlsx", index=False)

# 2. Create sample Decimal to Fraction lookup file
fractions_data = {
    "Fraction": ["1/8", "1/4", "3/8", "1/2", "5/8", "3/4", "7/8"],
    "Decimal": [0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875]
}
pd.DataFrame(fractions_data).to_excel("data/reference/Decimal_Fraction.xlsx", index=False)

# 3. Create sample UOM Standards file
uom_data = {
    "Measurement Type": ["Length", "Length", "Pressure", "Voltage", "Current", "Sound"],
    "Raw Input": ["inches", "feet", "PSI", "volts", "amps", "dba"],
    "Approved_UOM": ["in", "ft", "psi", "V", "A", "dBA"]
}
pd.DataFrame(uom_data).to_excel("data/reference/UOM_Standards.xlsx", index=False)

print("Sample reference files created in data/reference/")