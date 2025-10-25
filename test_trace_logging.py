"""
Test script to demonstrate enhanced trace logging system
"""
from trace_logger import setup_logging, trace_function, get_trace_logger
import time
import random

def test_trace_logging():
    """Test the enhanced trace logging system"""
    print("="*60)
    print("Testing Enhanced Trace Logging System")
    print("="*60)
    
    # Setup logging
    logger = setup_logging()
    
    # Test basic logging functions
    logger.trace_action("Starting trace logging test")
    logger.trace_step("Step 1", "Initializing test data")
    logger.trace_data("CSV", "Loading stock data", rows=100, columns=5)
    logger.trace_decision("Analysis type", "Using EMA 200 analysis", confidence="High")
    
    # Test performance logging
    start_time = time.time()
    time.sleep(0.1)  # Simulate work
    duration = time.time() - start_time
    logger.trace_performance("Data processing", duration, records_processed=100)
    
    # Test success logging
    logger.trace_success("Test data loaded", records=100)
    
    # Test warning logging
    logger.trace_warning("Rate limit approaching", remaining_requests=5)
    
    # Test error logging
    try:
        raise ValueError("Test error for logging demonstration")
    except Exception as e:
        logger.trace_error(e, "Testing error logging")
    
    # Test function tracing decorator
    @trace_function(logger, "test_function")
    def test_function(data_size: int):
        """Test function with tracing"""
        logger.trace_step("Processing data", data_size=data_size)
        time.sleep(0.05)  # Simulate work
        if data_size > 50:
            raise ValueError("Data size too large")
        return f"Processed {data_size} records"
    
    # Test successful function call
    try:
        result = test_function(25)
        logger.trace_success("Function completed", result=result)
    except Exception as e:
        logger.trace_error(e, "Function failed")
    
    # Test failed function call
    try:
        result = test_function(75)
    except Exception as e:
        logger.trace_error(e, "Function failed as expected")
    
    # Test stock analysis simulation
    logger.trace_action("Simulating stock analysis", stock="RELIANCE.NS")
    
    stocks = ["RELIANCE.NS", "INFY.NS", "HDFCBANK.NS"]
    for stock in stocks:
        logger.trace_action("Analyzing stock", stock=stock)
        
        # Simulate data fetching
        logger.trace_step("Fetching historical data", stock=stock)
        time.sleep(0.02)
        logger.trace_success("Data fetched", stock=stock, records=200)
        
        # Simulate analysis
        analyses = ["EMA 200", "Option Chain", "Volume Analysis"]
        for analysis in analyses:
            logger.trace_action("Performing analysis", 
                              stock=stock, 
                              analysis_type=analysis)
            time.sleep(0.01)
            
            # Randomly succeed or fail
            if random.random() > 0.1:  # 90% success rate
                conclusion = random.choice(["BULLISH", "BEARISH", "NEUTRAL"])
                logger.trace_success("Analysis completed", 
                                  stock=stock,
                                  analysis_type=analysis,
                                  conclusion=conclusion)
            else:
                logger.trace_warning("Analysis returned no result", 
                                   stock=stock,
                                   analysis_type=analysis)
    
    logger.trace_success("Trace logging test completed", 
                       stocks_analyzed=len(stocks),
                       total_analyses=len(stocks) * len(analyses))
    
    print("\n" + "="*60)
    print("✅ Trace Logging Test Complete!")
    print("Check logs/stock_analysis.log for detailed trace information")
    print("="*60)

if __name__ == "__main__":
    test_trace_logging()

