#!/usr/bin/env python3
"""
Test script to reproduce and fix the progress bar issue
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_progress_calculation():
    """Test the progress bar calculation logic"""
    
    print("🧪 Testing Progress Bar Calculation")
    print("=" * 40)
    
    # Simulate the analysis request
    stocks = ['Reliance.NS', 'HDFCBANK.NS', 'Infy.NS']
    analysis_types = ['EMA_200', 'EMA_50', 'COMPARE_DMA', 'VOLUME_INCREASE', 'OPTION_CHAIN', 'TREND_ADX', 'SENTIMENT']
    
    print(f"📊 Test Configuration:")
    print(f"   Stocks: {stocks}")
    print(f"   Analysis Types: {analysis_types}")
    
    # Calculate total steps (same logic as main.py)
    total_steps = 0
    for stock in stocks:
        total_steps += 1  # Data fetching step
        total_steps += len(analysis_types)  # Analysis steps
        total_steps += 1  # Summary creation step
    total_steps += 1  # Email sending step
    
    print(f"\n📈 Progress Calculation:")
    print(f"   Total Steps: {total_steps}")
    
    # Simulate the progress
    current_step = 0
    
    for stock in stocks:
        print(f"\n📊 Processing {stock}:")
        
        # Fetch data
        current_step += 1
        progress = min(current_step / total_steps, 1.0)
        print(f"   Step {current_step}: Fetch data - Progress: {progress:.3f}")
        
        # Perform analyses
        for analysis_type in analysis_types:
            current_step += 1
            progress = min(current_step / total_steps, 1.0)
            print(f"   Step {current_step}: {analysis_type} - Progress: {progress:.3f}")
            
            # Check for overflow
            if progress > 1.0:
                print(f"   ⚠️ WARNING: Progress exceeded 1.0!")
        
        # Create summary
        current_step += 1
        progress = min(current_step / total_steps, 1.0)
        print(f"   Step {current_step}: Create summary - Progress: {progress:.3f}")
        
        if progress > 1.0:
            print(f"   ⚠️ WARNING: Progress exceeded 1.0!")
    
    # Send email
    current_step += 1
    progress = min(current_step / total_steps, 1.0)
    print(f"\n📧 Step {current_step}: Send email - Progress: {progress:.3f}")
    
    print(f"\n🎯 Final Results:")
    print(f"   Total Steps Calculated: {total_steps}")
    print(f"   Total Steps Executed: {current_step}")
    print(f"   Final Progress: {progress:.3f}")
    
    if current_step > total_steps:
        print(f"   ❌ ERROR: Executed more steps than calculated!")
        print(f"   Difference: {current_step - total_steps}")
    else:
        print(f"   ✅ Progress calculation is correct")

if __name__ == "__main__":
    test_progress_calculation()
