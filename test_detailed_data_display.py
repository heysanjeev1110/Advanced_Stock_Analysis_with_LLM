#!/usr/bin/env python3
"""
Test script to verify detailed data display in UI
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from decide import DecideModule
from perceive import PerceiveModule
from models import TechnicalIndicators
from trace_logger import get_trace_logger
import yaml

def test_detailed_data_display():
    """Test that detailed data is properly displayed"""
    
    # Load configuration
    with open('config.yaml', 'r') as f:
        config = yaml.safe_load(f)
    
    # Initialize trace logger
    trace_logger = get_trace_logger('test_detailed_data', config['logging'])
    
    print("🧪 Testing Detailed Data Display")
    print("=" * 50)
    
    # Initialize modules
    perceive = PerceiveModule()
    decide = DecideModule()
    
    # Test stock
    test_stock = 'Reliance.NS'
    
    print(f"\n📊 Testing detailed data for {test_stock}")
    print("-" * 40)
    
    try:
        # Fetch data
        print("1. Fetching stock data...")
        hist_data, indicators = perceive.fetch_all_data(test_stock)
        
        if indicators is None:
            print("❌ No indicators returned")
            return
        
        print(f"✅ Data fetched successfully")
        print(f"   Data points: {len(hist_data) if hist_data is not None else 0}")
        
        # Test 200 EMA analysis
        print("\n2. Testing 200 EMA Analysis...")
        ema_200_result = decide.analyze_200_ema(indicators)
        
        if ema_200_result:
            print(f"✅ 200 EMA Analysis Complete")
            print(f"   Conclusion: {ema_200_result.conclusion}")
            print(f"   Confidence: {ema_200_result.confidence}")
            print(f"   Data Points: {len(ema_200_result.data_points) if ema_200_result.data_points else 0}")
            
            if ema_200_result.data_points:
                print("   Detailed Data:")
                for key, value in ema_200_result.data_points.items():
                    if isinstance(value, (int, float)):
                        if 'price' in key.lower() or 'ema' in key.lower():
                            print(f"     {key}: ₹{value:.2f}")
                        else:
                            print(f"     {key}: {value}")
                    else:
                        print(f"     {key}: {value}")
        else:
            print("❌ 200 EMA Analysis failed")
        
        # Test 50 EMA analysis
        print("\n3. Testing 50 EMA Analysis...")
        ema_50_result = decide.analyze_50_ema(indicators)
        
        if ema_50_result:
            print(f"✅ 50 EMA Analysis Complete")
            print(f"   Conclusion: {ema_50_result.conclusion}")
            print(f"   Data Points: {len(ema_50_result.data_points) if ema_50_result.data_points else 0}")
            
            if ema_50_result.data_points:
                print("   Detailed Data:")
                for key, value in ema_50_result.data_points.items():
                    if isinstance(value, (int, float)):
                        if 'price' in key.lower() or 'ema' in key.lower():
                            print(f"     {key}: ₹{value:.2f}")
                        else:
                            print(f"     {key}: {value}")
                    else:
                        print(f"     {key}: {value}")
        else:
            print("❌ 50 EMA Analysis failed")
        
        # Test DMA analysis
        print("\n4. Testing DMA Analysis...")
        dma_result = decide.analyze_compare_dma(indicators)
        
        if dma_result:
            print(f"✅ DMA Analysis Complete")
            print(f"   Conclusion: {dma_result.conclusion}")
            print(f"   Data Points: {len(dma_result.data_points) if dma_result.data_points else 0}")
            
            if dma_result.data_points:
                print("   Detailed Data:")
                for key, value in dma_result.data_points.items():
                    if isinstance(value, (int, float)):
                        if 'price' in key.lower() or 'dma' in key.lower():
                            print(f"     {key}: ₹{value:.2f}")
                        else:
                            print(f"     {key}: {value}")
                    elif isinstance(value, dict):
                        print(f"     {key}:")
                        for sub_key, sub_value in value.items():
                            if isinstance(sub_value, (int, float)):
                                print(f"       {sub_key}: ₹{sub_value:.2f}")
                            else:
                                print(f"       {sub_key}: {sub_value}")
                    else:
                        print(f"     {key}: {value}")
        else:
            print("❌ DMA Analysis failed")
        
        # Test ADX analysis
        print("\n5. Testing ADX Analysis...")
        adx_result = decide.analyze_trend_adx(indicators)
        
        if adx_result:
            print(f"✅ ADX Analysis Complete")
            print(f"   Conclusion: {adx_result.conclusion}")
            print(f"   Data Points: {len(adx_result.data_points) if adx_result.data_points else 0}")
            
            if adx_result.data_points:
                print("   Detailed Data:")
                for key, value in adx_result.data_points.items():
                    if isinstance(value, (int, float)):
                        if 'price' in key.lower() or 'adx' in key.lower():
                            print(f"     {key}: ₹{value:.2f}")
                        else:
                            print(f"     {key}: {value}")
                    else:
                        print(f"     {key}: {value}")
        else:
            print("❌ ADX Analysis failed")
        
        print(f"\n🎯 Detailed Data Display Test Complete!")
        print("=" * 50)
        
    except Exception as e:
        print(f"❌ Error in test: {str(e)}")
        trace_logger.trace_error(e, "Error in detailed data display test")

if __name__ == "__main__":
    test_detailed_data_display()
