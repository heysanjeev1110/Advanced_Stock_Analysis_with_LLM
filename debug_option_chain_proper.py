"""
Debug script to examine option chain CSV structure with proper header handling
"""
import pandas as pd

def debug_option_chain_proper():
    """Debug the option chain CSV structure with proper header handling"""
    print("="*60)
    print("Debugging Option Chain CSV Structure (Proper Headers)")
    print("="*60)
    
    # Read the CSV file with proper header handling
    df = pd.read_csv('option-chain-RELIANCE.csv', header=[0, 1])
    
    print(f"Shape: {df.shape}")
    print(f"Columns: {list(df.columns)}")
    
    # Flatten column names
    df.columns = ['_'.join(col).strip() for col in df.columns.values]
    print(f"Flattened columns: {list(df.columns)}")
    
    print("\nFirst few rows:")
    print(df.head())
    
    print("\nColumn details:")
    for i, col in enumerate(df.columns):
        print(f"{i}: '{col}' -> {df[col].dtype}")
        sample_values = df[col].dropna().head(3).tolist()
        print(f"   Sample values: {sample_values}")
    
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
    debug_option_chain_proper()

