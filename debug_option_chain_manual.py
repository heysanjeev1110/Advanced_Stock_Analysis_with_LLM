"""
Debug script to examine option chain CSV structure with manual parsing
"""
import pandas as pd
import csv

def debug_option_chain_manual():
    """Debug the option chain CSV structure with manual parsing"""
    print("="*60)
    print("Debugging Option Chain CSV Structure (Manual Parsing)")
    print("="*60)
    
    # Read the CSV file manually to understand structure
    with open('option-chain-RELIANCE.csv', 'r') as f:
        reader = csv.reader(f)
        rows = list(reader)
    
    print(f"Total rows: {len(rows)}")
    print(f"First 5 rows:")
    for i, row in enumerate(rows[:5]):
        print(f"Row {i}: {row}")
    
    # Try to parse as a proper CSV
    print("\nTrying to parse as proper CSV...")
    
    # Skip the first row (CALLS,,PUTS) and use second row as header
    df = pd.read_csv('option-chain-RELIANCE.csv', skiprows=1)
    
    print(f"Shape: {df.shape}")
    print(f"Columns: {list(df.columns)}")
    
    print("\nFirst few rows:")
    print(df.head())
    
    # Look for strike prices
    print("\nLooking for strike prices...")
    for col in df.columns:
        col_upper = col.upper().strip()
        if 'STRIKE' in col_upper:
            print(f"Found STRIKE column: '{col}'")
            print(f"Values: {df[col].dropna().head(10).tolist()}")
    
    # Check for numeric columns that could be strikes
    print("\nLooking for numeric columns that could be strikes...")
    for col in df.columns:
        try:
            sample_values = df[col].dropna().head(5)
            numeric_values = pd.to_numeric(sample_values, errors='coerce')
            if not numeric_values.isna().all() and numeric_values.min() > 100:
                print(f"Potential strike column: '{col}'")
                print(f"Values: {numeric_values.tolist()}")
        except:
            continue

if __name__ == "__main__":
    debug_option_chain_manual()

