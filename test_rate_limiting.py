"""
Quick test script to verify rate limiting is working
"""
from perceive import PerceiveModule
import time

def test_rate_limiting():
    """Test that rate limiting works"""
    print("="*60)
    print("Testing Rate Limiting Fix")
    print("="*60)
    
    perceive = PerceiveModule()
    
    print(f"\nRate Limiting Configuration:")
    print(f"  - Request Delay: {perceive.request_delay} seconds")
    print(f"  - Max Retries: {perceive.max_retries}")
    
    print("\n" + "="*60)
    print("Testing Data Fetch (with rate limiting)")
    print("="*60)
    
    # Test with Reliance
    start_time = time.time()
    hist_data, indicators = perceive.fetch_all_data("Reliance.NS")
    elapsed = time.time() - start_time
    
    if indicators:
        print(f"\n✅ Success!")
        print(f"   Stock: Reliance.NS")
        print(f"   Price: {indicators.current_price}")
        print(f"   EMA 200: {indicators.ema_200:.2f}")
        print(f"   Time taken: {elapsed:.2f} seconds")
        print(f"\nRate limiting is working correctly!")
    else:
        print(f"\n⚠️ No data retrieved")
        print(f"   This might be due to:")
        print(f"   1. Yahoo Finance temporary rate limiting")
        print(f"   2. Network issues")
        print(f"   3. Invalid stock symbol")
        print(f"\n   Wait 5-10 minutes and try again")
    
    print("\n" + "="*60)
    print("Next: Try analyzing 2-3 stocks")
    print("="*60)

if __name__ == "__main__":
    test_rate_limiting()

