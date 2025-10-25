"""
Test script to verify NSE price fetching
"""
from perceive import PerceiveModule
import time

def test_nse_price_fetching():
    """Test that NSE prices are being fetched correctly"""
    print("="*60)
    print("Testing NSE Price Fetching")
    print("="*60)
    
    perceive = PerceiveModule()
    
    print(f"\n📊 NSE Symbol Mappings:")
    for symbol, nse_symbol in perceive.nse_symbols.items():
        print(f"  {symbol} → {nse_symbol}")
    
    print("\n" + "="*60)
    print("Testing Real-time Price Fetching")
    print("="*60)
    
    # Test each stock
    stocks = ['Reliance.NS', 'Infy.NS', 'HindUnilvr.NS', 'HDFCBANK.NS', 'BAJFINANCE.NS']
    
    for stock in stocks:
        print(f"\n📈 Testing {stock}...")
        
        # Test NSE price fetching
        nse_price = perceive.fetch_current_price_nse(stock)
        
        if nse_price:
            print(f"   ✅ NSE Price: ₹{nse_price:.2f}")
        else:
            print(f"   ⚠️ NSE Price: Not available")
        
        # Test fallback to CSV
        csv_price = perceive.fetch_current_price(stock)
        
        if csv_price:
            print(f"   ✅ Current Price (NSE/CSV): ₹{csv_price:.2f}")
        else:
            print(f"   ❌ No price available")
        
        # Small delay between requests
        time.sleep(1)
    
    print("\n" + "="*60)
    print("✅ NSE Price Fetching Test Complete!")
    print("="*60)
    print("\nNote: If NSE prices fail, the system will use CSV data as fallback")

if __name__ == "__main__":
    test_nse_price_fetching()

