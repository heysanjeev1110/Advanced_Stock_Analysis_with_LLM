"""
Test script for Stock Technical Analysis Assistant
Tests individual modules and overall functionality
"""
import sys
from datetime import datetime

def test_imports():
    """Test if all modules can be imported"""
    print("Testing imports...")
    try:
        from perceive import PerceiveModule
        from memory import MemoryModule
        from decide import DecideModule
        from act import ActModule
        from models import AnalysisRequest, AnalysisType
        print("✅ All imports successful")
        return True
    except Exception as e:
        print(f"❌ Import error: {e}")
        return False


def test_perceive_module():
    """Test Perceive module"""
    print("\nTesting Perceive Module...")
    try:
        from perceive import PerceiveModule
        
        perceive = PerceiveModule()
        
        # Test data fetching
        hist_data, indicators = perceive.fetch_all_data("Reliance.NS")
        
        if indicators:
            print(f"✅ Perceive module working")
            print(f"   Current Price: {indicators.current_price}")
            print(f"   EMA 200: {indicators.ema_200}")
            print(f"   ADX: {indicators.adx}")
            return True
        else:
            print("⚠️ No data retrieved")
            return False
            
    except Exception as e:
        print(f"❌ Perceive module error: {e}")
        return False


def test_memory_module():
    """Test Memory module"""
    print("\nTesting Memory Module...")
    try:
        from memory import MemoryModule
        
        memory = MemoryModule()
        
        # Test storage stats
        stats = memory.get_storage_stats()
        print(f"✅ Memory module working")
        print(f"   Storage files: {stats.get('total_files', 0)}")
        return True
        
    except Exception as e:
        print(f"❌ Memory module error: {e}")
        return False


def test_decide_module():
    """Test Decide module"""
    print("\nTesting Decide Module...")
    try:
        from decide import DecideModule
        from perceive import PerceiveModule
        
        decide = DecideModule()
        perceive = PerceiveModule()
        
        # Get indicators
        hist_data, indicators = perceive.fetch_all_data("Reliance.NS")
        
        if indicators:
            # Test 200 EMA analysis
            result = decide.analyze_200_ema(indicators)
            print(f"✅ Decide module working")
            print(f"   Analysis: {result.analysis_type}")
            print(f"   Conclusion: {result.conclusion}")
            return True
        else:
            print("⚠️ No indicators for testing")
            return False
            
    except Exception as e:
        print(f"❌ Decide module error: {e}")
        return False


def test_act_module():
    """Test Act module"""
    print("\nTesting Act Module...")
    try:
        from act import ActModule
        
        act = ActModule()
        print(f"✅ Act module initialized")
        print(f"   SMTP Server: {act.smtp_server}")
        print(f"   Recipient: {act.recipient}")
        return True
        
    except Exception as e:
        print(f"❌ Act module error: {e}")
        return False


def test_full_pipeline():
    """Test full analysis pipeline"""
    print("\nTesting Full Pipeline...")
    try:
        from perceive import PerceiveModule
        from memory import MemoryModule
        from decide import DecideModule
        from act import ActModule
        from models import AnalysisType
        
        # Initialize modules
        perceive = PerceiveModule()
        memory = MemoryModule()
        decide = DecideModule()
        act = ActModule()
        
        # Test stock
        symbol = "Reliance.NS"
        
        # Fetch data
        hist_data, indicators = perceive.fetch_all_data(symbol)
        
        if not indicators:
            print("⚠️ No data retrieved")
            return False
        
        # Store indicators
        memory.store_indicators(symbol, indicators)
        
        # Perform analysis
        result = decide.analyze_200_ema(indicators)
        
        # Store result
        memory.store_analysis_result(result)
        
        # Create summary
        summary = decide.create_final_summary(symbol, [result])
        
        # Store summary
        memory.store_final_summary(symbol, summary)
        
        print(f"✅ Full pipeline working")
        print(f"   Stock: {summary.stock}")
        print(f"   Overall Signal: {summary.overall_signal}")
        print(f"   Results: {len(summary.results)}")
        
        return True
        
    except Exception as e:
        print(f"❌ Pipeline error: {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    """Run all tests"""
    print("="*60)
    print("STOCK TECHNICAL ANALYSIS ASSISTANT - TEST SUITE")
    print("="*60)
    print(f"Test Date: {datetime.now()}")
    print("="*60)
    
    results = []
    
    # Run tests
    results.append(("Imports", test_imports()))
    results.append(("Perceive Module", test_perceive_module()))
    results.append(("Memory Module", test_memory_module()))
    results.append(("Decide Module", test_decide_module()))
    results.append(("Act Module", test_act_module()))
    results.append(("Full Pipeline", test_full_pipeline()))
    
    # Summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status}: {test_name}")
    
    print("="*60)
    print(f"Results: {passed}/{total} tests passed")
    print("="*60)
    
    return passed == total


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)

