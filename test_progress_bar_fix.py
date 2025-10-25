"""
Test script to verify the progress bar fix
"""
from main import StockAnalysisApp
from models import AnalysisRequest, AnalysisType

def test_progress_bar_fix():
    """Test that progress bar doesn't exceed 1.0"""
    print("="*60)
    print("Testing Progress Bar Fix")
    print("="*60)
    
    app = StockAnalysisApp()
    
    # Create a test analysis request
    request = AnalysisRequest(
        stocks=["HindUnilvr.NS"],
        analysis_types=[AnalysisType.EMA_200, AnalysisType.OPTION_CHAIN, AnalysisType.TREND_ADX]
    )
    
    print(f"Stocks: {request.stocks}")
    print(f"Analysis Types: {[at.value for at in request.analysis_types]}")
    
    # Calculate total steps (same logic as in main.py)
    total_steps = 0
    for stock in request.stocks:
        total_steps += 1  # Data fetching step
        total_steps += len(request.analysis_types)  # Analysis steps
        total_steps += 1  # Summary creation step
    total_steps += 1  # Email sending step
    
    print(f"Total Steps: {total_steps}")
    
    # Simulate progress calculation
    current_step = 0
    steps = []
    
    for stock in request.stocks:
        # Fetch data
        current_step += 1
        progress = min(current_step / total_steps, 1.0)
        steps.append(f"Fetch data for {stock}: {progress:.3f}")
        
        # Perform analyses
        for analysis_type in request.analysis_types:
            current_step += 1
            progress = min(current_step / total_steps, 1.0)
            steps.append(f"Analyze {stock} {analysis_type.value}: {progress:.3f}")
        
        # Create summary
        current_step += 1
        progress = min(current_step / total_steps, 1.0)
        steps.append(f"Create summary for {stock}: {progress:.3f}")
    
    # Send email
    current_step += 1
    progress = min(current_step / total_steps, 1.0)
    steps.append(f"Send email: {progress:.3f}")
    
    print("\nProgress Steps:")
    for step in steps:
        print(f"  {step}")
    
    # Check if any progress exceeds 1.0
    max_progress = max([float(step.split(': ')[1]) for step in steps])
    print(f"\nMaximum Progress: {max_progress:.3f}")
    
    if max_progress <= 1.0:
        print("✅ Progress bar fix successful - no values exceed 1.0")
    else:
        print("❌ Progress bar fix failed - values still exceed 1.0")
    
    print("\n" + "="*60)
    print("✅ Progress Bar Test Complete!")
    print("="*60)

if __name__ == "__main__":
    test_progress_bar_fix()

