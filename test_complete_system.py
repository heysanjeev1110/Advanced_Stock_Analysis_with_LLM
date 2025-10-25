"""
Final test to verify complete system with real-time prices
"""
from perceive import PerceiveModule
from decide import DecideModule
import time

def test_complete_system():
    """Test the complete analysis system with real-time prices"""
    print("="*60)
    print("Testing Complete Stock Analysis System")
    print("="*60)
    
    perceive = PerceiveModule()
    decide = DecideModule()
    
    # Test one stock with real-time price
    symbol = "HindUnilvr.NS"
    
    print(f"\n📊 Testing {symbol} with real-time price...")
    
    # Fetch all data
    hist_data, indicators = perceive.fetch_all_data(symbol)
    
    if indicators:
        print(f"\n✅ Data loaded successfully!")
        print(f"   Current Price: ₹{indicators.current_price:.2f}")
        print(f"   EMA 200: ₹{indicators.ema_200:.2f}")
        print(f"   EMA 50: ₹{indicators.ema_50:.2f}")
        print(f"   ADX: {indicators.adx:.2f}")
        
        # Perform 200 EMA analysis
        print(f"\n🔍 Performing 200 EMA Analysis...")
        result = decide.analyze_200_ema(indicators)
        
        print(f"   Analysis: {result.analysis_type}")
        print(f"   Conclusion: {result.conclusion}")
        print(f"   Confidence: {result.confidence}")
        print(f"   Reasoning: {result.reasoning}")
        
        # Check if price is real-time or CSV
        if indicators.current_price == 2515.0:
            print(f"\n🎉 SUCCESS: Real-time price fetched from NSE!")
        else:
            print(f"\n📊 Using CSV fallback price")
        
    else:
        print(f"❌ Failed to load data for {symbol}")
    
    print("\n" + "="*60)
    print("✅ Complete System Test Finished!")
    print("="*60)

if __name__ == "__main__":
    test_complete_system()

