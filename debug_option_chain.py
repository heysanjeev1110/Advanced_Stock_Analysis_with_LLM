"""
Debug script to examine option chain CSV structure
"""
import pandas as pd

def debug_option_chain():
    """Debug the option chain CSV structure"""
    print("="*60)
    print("Debugging Option Chain CSV Structure")
    print("="*60)
    
    # Read the CSV file
    df = pd.read_csv('option-chain-RELIANCE.csv')
    
    print(f"Shape: {df.shape}")
    print(f"Columns: {list(df.columns)}")
    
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
    
    # Check middle column (common position for strikes)
    middle_idx = len(df.columns) // 2
    middle_col = df.columns[middle_idx]
    print(f"\nMiddle column ({middle_idx}): '{middle_col}'")
    print(f"Values: {df[middle_col].dropna().head(10).tolist()}")

if __name__ == "__main__":
    debug_option_chain()

