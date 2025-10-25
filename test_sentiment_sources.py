#!/usr/bin/env python3
"""
Test script for enhanced sentiment analysis with internet sources and URLs
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from decide import DecideModule
from trace_logger import get_trace_logger
import yaml

def test_sentiment_analysis():
    """Test the enhanced sentiment analysis with sources"""
    
    # Load configuration
    with open('config.yaml', 'r') as f:
        config = yaml.safe_load(f)
    
    # Initialize trace logger
    trace_logger = get_trace_logger('test_sentiment', config['logging'])
    
    print("🧪 Testing Enhanced Sentiment Analysis with Internet Sources")
    print("=" * 60)
    
    # Initialize DecideModule
    decide = DecideModule()
    
    # Test stocks
    test_stocks = ['Reliance.NS', 'HDFCBANK.NS', 'Infy.NS']
    
    for stock in test_stocks:
        print(f"\n📊 Testing Sentiment Analysis for {stock}")
        print("-" * 40)
        
        try:
            # Perform sentiment analysis
            result = decide.analyze_sentiment(stock)
            
            print(f"✅ Analysis Complete!")
            print(f"   Conclusion: {result.conclusion}")
            print(f"   Confidence: {result.confidence}")
            print(f"   Overall Sentiment Score: {result.data_points.get('average_sentiment', 'N/A')}")
            print(f"   Sources Count: {result.data_points.get('sources_count', 0)}")
            
            # Display sources
            sources = result.data_points.get('sources', [])
            if sources:
                print(f"\n📰 Sources and URLs:")
                for i, source in enumerate(sources, 1):
                    print(f"   {i}. {source.get('source_name', 'Unknown')}")
                    print(f"      URL: {source.get('url', 'N/A')}")
                    print(f"      Sentiment: {source.get('sentiment', 'N/A')} (Score: {source.get('sentiment_score', 0):.3f})")
                    print(f"      Confidence: {source.get('confidence', 'N/A')}")
                    print(f"      Method: {source.get('method', 'N/A')}")
                    if source.get('note'):
                        print(f"      Note: {source.get('note')}")
                    print()
            else:
                print("   No sources available")
            
            # Display reasoning
            print(f"📝 Reasoning:")
            print(f"   {result.reasoning}")
            
        except Exception as e:
            print(f"❌ Error analyzing {stock}: {str(e)}")
            trace_logger.trace_error(e, f"Error in sentiment analysis for {stock}")
    
    print(f"\n🎯 Sentiment Analysis Test Complete!")
    print("=" * 60)

if __name__ == "__main__":
    test_sentiment_analysis()
