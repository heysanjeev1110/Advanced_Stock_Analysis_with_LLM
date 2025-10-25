#!/usr/bin/env python3
"""
Quick test to verify the main application works with detailed data display
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from main import StockAnalysisApp
from models import AnalysisRequest, AnalysisType

def test_main_app():
    """Test the main application with a single stock and analysis"""
    
    print("🧪 Testing Main Application with Detailed Data Display")
    print("=" * 60)
    
    # Create a simple analysis request
    request = AnalysisRequest(
        stocks=['Reliance.NS'],
        analysis_types=[AnalysisType.EMA_200, AnalysisType.EMA_50]
    )
    
    print(f"📊 Analysis Request:")
    print(f"   Stocks: {request.stocks}")
    print(f"   Analysis Types: {[at.value for at in request.analysis_types]}")
    
    # Initialize the app
    try:
        app = StockAnalysisApp()
        print("✅ StockAnalysisApp initialized successfully")
        
        # Test the analysis pipeline
        print("\n🔍 Running analysis pipeline...")
        
        # This would normally run the full analysis, but let's test individual components
        for stock in request.stocks:
            print(f"\n📈 Analyzing {stock}...")
            
            # Fetch data
            hist_data, indicators = app.perceive.fetch_all_data(stock)
            if indicators is None:
                print(f"❌ Failed to fetch data for {stock}")
                continue
            
            print(f"✅ Data fetched for {stock}")
            
            # Perform analyses
            results = []
            for analysis_type in request.analysis_types:
                print(f"   🔍 Running {analysis_type.value}...")
                
                result = app._perform_analysis(stock, analysis_type, indicators)
                if result:
                    print(f"   ✅ {analysis_type.value} completed")
                    print(f"      Conclusion: {result.conclusion}")
                    print(f"      Data Points: {len(result.data_points) if result.data_points else 0}")
                    
                    if result.data_points:
                        print(f"      Detailed Data:")
                        for key, value in result.data_points.items():
                            if isinstance(value, (int, float)):
                                if 'price' in key.lower() or 'ema' in key.lower():
                                    print(f"        {key}: ₹{value:.2f}")
                                else:
                                    print(f"        {key}: {value}")
                            else:
                                print(f"        {key}: {value}")
                    
                    results.append(result)
                else:
                    print(f"   ❌ {analysis_type.value} failed")
            
            # Create summary
            if results:
                summary = app.decide.create_final_summary(stock, results)
                print(f"\n📝 Summary created for {stock}")
                print(f"   Overall Signal: {summary.overall_signal}")
                print(f"   Results Count: {len(summary.results)}")
                
                # Test the display function
                print(f"\n🖥️ Testing UI display...")
                app._display_summary_streamlit(summary)
                print(f"✅ UI display completed")
        
        print(f"\n🎯 Main Application Test Complete!")
        print("=" * 60)
        
    except Exception as e:
        print(f"❌ Error in main app test: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_main_app()
