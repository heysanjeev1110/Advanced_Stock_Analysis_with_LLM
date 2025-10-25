"""
Test script to verify CSV file integration
"""
from perceive import PerceiveModule
import time

def test_csv_integration():
    """Test that CSV files are being read correctly"""
    print("="*60)
    print("Testing CSV File Integration")
    print("="*60)
    
    perceive = PerceiveModule()
    
    print(f"\n📁 Stock Files Mapped:")
    for symbol, file in perceive.stock_files.items():
        print(f"  {symbol} → {file}")
    
    print(f"\n📁 Option Chain Files Mapped:")
    for symbol, file in perceive.option_files.items():
        print(f"  {symbol} → {file}")
    
    print("\n" + "="*60)
    print("Testing Data Loading")
    print("="*60)
    
    # Test each stock
    stocks = ['Reliance.NS', 'Infy.NS', 'HindUnilvr.NS', 'HDFCBANK.NS', 'BAJFINANCE.NS']
    
    for stock in stocks:
        print(f"\n📊 Testing {stock}...")
        
        # Load data
        hist_data, indicators = perceive.fetch_all_data(stock)
        
        if indicators:
            print(f"   ✅ Success!")
            print(f"   Price: ₹{indicators.current_price:.2f}")
            print(f"   EMA 200: ₹{indicators.ema_200:.2f}")
            print(f"   EMA 50: ₹{indicators.ema_50:.2f}")
            print(f"   DMA 10: ₹{indicators.dma_10:.2f}")
            print(f"   DMA 20: ₹{indicators.dma_20:.2f}")
            print(f"   DMA 30: ₹{indicators.dma_30:.2f}")
            print(f"   ADX: {indicators.adx:.2f}")
            print(f"   OBV (last 5): {indicators.obv_last_5_days}")
        else:
            print(f"   ❌ Failed to load data")
    
    print("\n" + "="*60)
    print("✅ CSV Integration Test Complete!")
    print("="*60)

if __name__ == "__main__":
    test_csv_integration()

