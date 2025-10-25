"""
Test script to verify Option Chain Analysis implementation
"""
from perceive import PerceiveModule
from decide import DecideModule

def test_option_chain_analysis():
    """Test the detailed option chain analysis"""
    print("="*60)
    print("Testing Option Chain Analysis")
    print("="*60)
    
    perceive = PerceiveModule()
    decide = DecideModule()
    
    # Test with Reliance
    symbol = "Reliance.NS"
    print(f"\n📊 Testing Option Chain Analysis for {symbol}...")
    
    # Fetch option chain data
    print("Fetching option chain data...")
    option_data = perceive.fetch_option_chain(symbol)
    
    if option_data:
        print("✅ Option chain data loaded successfully")
        print(f"   Raw data rows: {len(option_data.get('raw_data', []))}")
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
        current_price = result.data_points.get('current_price', 0)
        print(f"   Current Price: ₹{current_price}")
        
        calls_analysis = result.data_points.get('calls_analysis', {})
        puts_analysis = result.data_points.get('puts_analysis', {})
        signals = result.data_points.get('signals', {})
        
        print(f"\n📈 CALLS Analysis:")
        print(f"   Open Interest Sum: {calls_analysis.get('oi_sum', 0):,.0f}")
        print(f"   LTP Sum: ₹{calls_analysis.get('ltp_sum', 0):.2f}")
        print(f"   Volume Sum: {calls_analysis.get('volume_sum', 0):,.0f}")
        print(f"   ASK Sum: ₹{calls_analysis.get('ask_sum', 0):.2f}")
        
        print(f"\n📉 PUTS Analysis:")
        print(f"   Open Interest Sum: {puts_analysis.get('oi_sum', 0):,.0f}")
        print(f"   LTP Sum: ₹{puts_analysis.get('ltp_sum', 0):.2f}")
        print(f"   Volume Sum: {puts_analysis.get('volume_sum', 0):,.0f}")
        print(f"   ASK Sum: ₹{puts_analysis.get('ask_sum', 0):.2f}")
        
        print(f"\n🎯 Signal Analysis:")
        for signal_name, signal_value in signals.items():
            print(f"   {signal_name}: {signal_value}")
        
        # Show strikes used
        calls_strikes = result.data_points.get('calls_strikes', [])
        puts_strikes = result.data_points.get('puts_strikes', [])
        
        if calls_strikes:
            print(f"\n📈 CALLS Strikes Analyzed: {', '.join([f'₹{s}' for s in calls_strikes])}")
        if puts_strikes:
            print(f"📉 PUTS Strikes Analyzed: {', '.join([f'₹{s}' for s in puts_strikes])}")
    
    print(f"\n📝 Reasoning:")
    print(result.reasoning)
    
    print("\n" + "="*60)
    print("✅ Option Chain Analysis Test Complete!")
    print("="*60)

if __name__ == "__main__":
    test_option_chain_analysis()

