"""
Test script specifically for HDFCBANK Option Chain Analysis
"""
from perceive import PerceiveModule
from decide import DecideModule
import pandas as pd

def test_hdfcbank_option_chain():
    """Test HDFCBANK option chain analysis with proper column mapping"""
    print("="*60)
    print("Testing HDFCBANK Option Chain Analysis")
    print("="*60)
    
    perceive = PerceiveModule()
    decide = DecideModule()
    
    # Test with HDFCBANK
    symbol = "HDFCBANK.NS"
    print(f"\n📊 Testing Option Chain Analysis for {symbol}...")
    
    # Get current price
    current_price = perceive.fetch_current_price(symbol)
    print(f"💰 Current Market Price: ₹{current_price}")
    
    # Fetch option chain data
    print("\nFetching option chain data...")
    option_data = perceive.fetch_option_chain(symbol)
    
    if option_data:
        print("✅ Option chain data loaded successfully")
        print(f"   Raw data rows: {len(option_data.get('raw_data', []))}")
        print(f"   Columns: {option_data.get('columns', [])}")
        
        # Show first few rows of raw data
        raw_data = option_data.get('raw_data', [])
        if raw_data:
            print("\nFirst few rows of raw data:")
            for i, row in enumerate(raw_data[:3]):
                print(f"Row {i}: {row}")
    else:
        print("❌ No option chain data available")
        return
    
    # Perform analysis
    print("\n🔍 Performing detailed option chain analysis...")
    result = decide.analyze_option_chain(symbol, option_data)
    
    print(f"\n📈 Analysis Results:")
    print(f"   Conclusion: {result.conclusion}")
    print(f"   Confidence: {result.confidence}")
    
    if result.data_points:
        calls_analysis = result.data_points.get('calls_analysis', {})
        puts_analysis = result.data_points.get('puts_analysis', {})
        signals = result.data_points.get('signals', {})
        
        print(f"\n📈 CALLS Analysis (Columns B-K equivalent):")
        print(f"   Open Interest Sum: {calls_analysis.get('oi_sum', 0):,.0f}")
        print(f"   LTP Sum: ₹{calls_analysis.get('ltp_sum', 0):.2f}")
        print(f"   Volume Sum: {calls_analysis.get('volume_sum', 0):,.0f}")
        print(f"   ASK Sum: ₹{calls_analysis.get('ask_sum', 0):.2f}")
        
        print(f"\n📉 PUTS Analysis (Columns M-V equivalent):")
        print(f"   Open Interest Sum: {puts_analysis.get('oi_sum', 0):,.0f}")
        print(f"   LTP Sum: ₹{puts_analysis.get('ltp_sum', 0):.2f}")
        print(f"   Volume Sum: {puts_analysis.get('volume_sum', 0):,.0f}")
        print(f"   ASK Sum: ₹{puts_analysis.get('ask_sum', 0):.2f}")
        
        print(f"\n🎯 Signal Analysis:")
        print(f"   OI Signal: {signals.get('oi', 'NEUTRAL')} (Calls OI: {calls_analysis.get('oi_sum', 0):,.0f} vs Puts OI: {puts_analysis.get('oi_sum', 0):,.0f})")
        print(f"   LTP Signal: {signals.get('ltp', 'NEUTRAL')} (Calls LTP: ₹{calls_analysis.get('ltp_sum', 0):.2f} vs Puts LTP: ₹{puts_analysis.get('ltp_sum', 0):.2f})")
        print(f"   Volume Signal: {signals.get('volume', 'NEUTRAL')} (Calls Volume: {calls_analysis.get('volume_sum', 0):,.0f} vs Puts Volume: {puts_analysis.get('volume_sum', 0):,.0f})")
        print(f"   ASK Signal: {signals.get('ask', 'NEUTRAL')} (Calls ASK: ₹{calls_analysis.get('ask_sum', 0):.2f} vs Puts ASK: ₹{puts_analysis.get('ask_sum', 0):.2f})")
        
        # Show strikes used
        calls_strikes = result.data_points.get('calls_strikes', [])
        puts_strikes = result.data_points.get('puts_strikes', [])
        
        if calls_strikes:
            print(f"\n📈 CALLS Strikes Analyzed (3 closest at/above ₹{current_price}): {', '.join([f'₹{s}' for s in calls_strikes])}")
        if puts_strikes:
            print(f"📉 PUTS Strikes Analyzed (3 closest at/below ₹{current_price}): {', '.join([f'₹{s}' for s in puts_strikes])}")
    
    print(f"\n📝 Detailed Reasoning:")
    print(result.reasoning)
    
    print("\n" + "="*60)
    print("✅ HDFCBANK Option Chain Analysis Complete!")
    print("="*60)

if __name__ == "__main__":
    test_hdfcbank_option_chain()

