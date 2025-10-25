"""
Test script to verify stored current prices
"""
from perceive import PerceiveModule
from decide import DecideModule

def test_stored_prices():
    """Test that stored current prices are being used correctly"""
    print("="*60)
    print("Testing Stored Current Prices")
    print("="*60)
    
    perceive = PerceiveModule()
    decide = DecideModule()
    
    print(f"\n💰 Stored Current Prices:")
    for symbol, price in perceive.current_prices.items():
        print(f"  {symbol}: ₹{price}")
    
    print("\n" + "="*60)
    print("Testing Price Fetching")
    print("="*60)
    
    # Test each stock
    stocks = ['Reliance.NS', 'Infy.NS', 'HindUnilvr.NS', 'HDFCBANK.NS', 'BAJFINANCE.NS']
    
    for stock in stocks:
        print(f"\n📊 Testing {stock}...")
        
        # Test price fetching
        current_price = perceive.fetch_current_price(stock)
        
        if current_price:
            print(f"   ✅ Current Price: ₹{current_price}")
            
            # Verify it matches stored price
            stored_price = perceive.current_prices.get(stock)
            if current_price == stored_price:
                print(f"   ✅ Matches stored price: ₹{stored_price}")
            else:
                print(f"   ⚠️ Different from stored price: ₹{stored_price}")
        else:
            print(f"   ❌ No price available")
    
    print("\n" + "="*60)
    print("Testing Complete Analysis")
    print("="*60)
    
    # Test complete analysis with stored prices
    symbol = "Reliance.NS"
    print(f"\n🔍 Testing complete analysis for {symbol}...")
    
    hist_data, indicators = perceive.fetch_all_data(symbol)
    
    if indicators:
        print(f"   ✅ Data loaded successfully!")
        print(f"   Current Price: ₹{indicators.current_price}")
        print(f"   EMA 200: ₹{indicators.ema_200:.2f}")
        print(f"   EMA 50: ₹{indicators.ema_50:.2f}")
        
        # Perform analysis
        result = decide.analyze_200_ema(indicators)
        print(f"   Analysis: {result.conclusion}")
        print(f"   Confidence: {result.confidence}")
        
        # Verify price is from stored values
        expected_price = perceive.current_prices[symbol]
        if indicators.current_price == expected_price:
            print(f"   ✅ Using stored price: ₹{expected_price}")
        else:
            print(f"   ⚠️ Price mismatch: Expected ₹{expected_price}, Got ₹{indicators.current_price}")
    
    print("\n" + "="*60)
    print("✅ Stored Prices Test Complete!")
    print("="*60)

if __name__ == "__main__":
    test_stored_prices()

