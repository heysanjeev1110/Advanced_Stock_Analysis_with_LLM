"""
Main Module: Streamlit application for Stock Technical Analysis
Routes user interactions to appropriate modules
"""
import streamlit as st
import yaml
from datetime import datetime
from typing import List, Dict
import logging
import os

from models import AnalysisRequest, AnalysisType, FinalSummary
from perceive import PerceiveModule
from memory import MemoryModule
from decide import DecideModule
from act import ActModule
from trace_logger import get_trace_logger, trace_function

# Page configuration
st.set_page_config(
    page_title="Stock Technical Analysis Assistant",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for beautiful natural scenery background
st.markdown("""
<style>
    /* Main background with enhanced natural scenery */
    .main .block-container {
        background: linear-gradient(135deg, 
            #e8f5e8 0%, 
            #f0f8f0 15%, 
            #e6f3ff 30%, 
            #f0f8f0 45%, 
            #e8f5e8 60%, 
            #f0f8f0 75%, 
            #e6f3ff 90%, 
            #e8f5e8 100%);
        background-size: 600% 600%;
        animation: gradientShift 20s ease infinite;
        padding-top: 2rem;
        padding-bottom: 2rem;
        position: relative;
    }
    
    /* Add subtle natural patterns */
    .main .block-container::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background-image: 
            radial-gradient(circle at 20% 80%, rgba(120, 200, 120, 0.1) 0%, transparent 50%),
            radial-gradient(circle at 80% 20%, rgba(100, 150, 200, 0.1) 0%, transparent 50%),
            radial-gradient(circle at 40% 40%, rgba(150, 200, 150, 0.05) 0%, transparent 50%);
        pointer-events: none;
    }
    
    @keyframes gradientShift {
        0% { background-position: 0% 50%; }
        25% { background-position: 100% 50%; }
        50% { background-position: 100% 100%; }
        75% { background-position: 0% 100%; }
        100% { background-position: 0% 50%; }
    }
    
    /* Header styling */
    .main-header {
        background: linear-gradient(90deg, #2e7d32, #4caf50, #66bb6a);
        color: white;
        padding: 2rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        box-shadow: 0 8px 32px rgba(46, 125, 50, 0.3);
        text-align: center;
    }
    
    .main-header h1 {
        color: white;
        font-size: 2.5rem;
        margin-bottom: 0.5rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    
    .main-header p {
        color: #e8f5e8;
        font-size: 1.2rem;
        margin: 0;
    }
    
    /* Sidebar styling with natural theme */
    .css-1d391kg {
        background: linear-gradient(180deg, #f8f9fa, #e9ecef, #f0f8f0);
        border-radius: 0 15px 15px 0;
        box-shadow: 2px 0 10px rgba(0, 0, 0, 0.1);
    }
    
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #f8f9fa, #e9ecef, #f0f8f0);
        position: relative;
    }
    
    /* Add subtle natural pattern to sidebar */
    .sidebar .sidebar-content::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background-image: 
            radial-gradient(circle at 10% 20%, rgba(76, 175, 80, 0.05) 0%, transparent 30%),
            radial-gradient(circle at 90% 80%, rgba(100, 150, 200, 0.05) 0%, transparent 30%);
        pointer-events: none;
    }
    
    /* Card styling for analysis results with natural theme */
    .analysis-card {
        background: rgba(255, 255, 255, 0.85);
        border-radius: 15px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
        border: 1px solid rgba(76, 175, 80, 0.15);
        backdrop-filter: blur(15px);
        position: relative;
    }
    
    /* Add subtle natural pattern to cards */
    .analysis-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background-image: 
            radial-gradient(circle at 5% 5%, rgba(76, 175, 80, 0.03) 0%, transparent 20%),
            radial-gradient(circle at 95% 95%, rgba(100, 150, 200, 0.03) 0%, transparent 20%);
        border-radius: 15px;
        pointer-events: none;
    }
    
    /* Metric cards with natural theme */
    .metric-card {
        background: linear-gradient(135deg, rgba(255, 255, 255, 0.9), rgba(248, 249, 250, 0.8));
        border-radius: 12px;
        padding: 1rem;
        margin: 0.5rem;
        box-shadow: 0 2px 10px rgba(0, 0, 0, 0.06);
        border-left: 4px solid #4caf50;
        transition: transform 0.2s ease;
        backdrop-filter: blur(10px);
    }
    
    .metric-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.15);
    }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(90deg, #4caf50, #66bb6a);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 0.75rem 2rem;
        font-size: 1.1rem;
        font-weight: 600;
        box-shadow: 0 4px 15px rgba(76, 175, 80, 0.3);
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        background: linear-gradient(90deg, #45a049, #5cb85c);
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(76, 175, 80, 0.4);
    }
    
    /* Progress bar styling */
    .stProgress > div > div > div > div {
        background: linear-gradient(90deg, #4caf50, #66bb6a, #81c784);
        border-radius: 10px;
    }
    
    /* Expander styling */
    .streamlit-expanderHeader {
        background: linear-gradient(90deg, #f8f9fa, #e9ecef);
        border-radius: 8px;
        border: 1px solid #dee2e6;
    }
    
    /* Success/Error/Warning message styling */
    .stSuccess {
        background: linear-gradient(90deg, #d4edda, #c3e6cb);
        border: 1px solid #c3e6cb;
        border-radius: 8px;
    }
    
    .stError {
        background: linear-gradient(90deg, #f8d7da, #f5c6cb);
        border: 1px solid #f5c6cb;
        border-radius: 8px;
    }
    
    .stWarning {
        background: linear-gradient(90deg, #fff3cd, #ffeaa7);
        border: 1px solid #ffeaa7;
        border-radius: 8px;
    }
    
    .stInfo {
        background: linear-gradient(90deg, #d1ecf1, #bee5eb);
        border: 1px solid #bee5eb;
        border-radius: 8px;
    }
    
    /* Custom scrollbar */
    ::-webkit-scrollbar {
        width: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: #f1f1f1;
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(180deg, #4caf50, #66bb6a);
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: linear-gradient(180deg, #45a049, #5cb85c);
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Custom divider */
    .custom-divider {
        height: 2px;
        background: linear-gradient(90deg, transparent, #4caf50, transparent);
        margin: 2rem 0;
        border-radius: 1px;
    }
</style>
""", unsafe_allow_html=True)

# Load configuration
with open('config.yaml', 'r') as f:
    config = yaml.safe_load(f)

# Setup enhanced trace logging
if not os.path.exists('logs'):
    os.makedirs('logs')

# Initialize trace logger
trace_logger = get_trace_logger('main', config['logging'])
trace_logger.trace_action("Main application starting", 
                         config_file="config.yaml",
                         logging_level=config['logging']['level'])


class StockAnalysisApp:
    """Main application class"""
    
    def __init__(self):
        trace_logger.trace_action("Initializing StockAnalysisApp")
        
        try:
            trace_logger.trace_step("Creating PerceiveModule")
            self.perceive = PerceiveModule()
            
            trace_logger.trace_step("Creating MemoryModule")
            self.memory = MemoryModule()
            
            trace_logger.trace_step("Creating DecideModule")
            self.decide = DecideModule()
            
            trace_logger.trace_step("Creating ActModule")
            self.act = ActModule()
            
            trace_logger.trace_success("StockAnalysisApp initialized", 
                                     modules=["perceive", "memory", "decide", "act"])
            
        except Exception as e:
            trace_logger.trace_error(e, "Failed to initialize StockAnalysisApp")
            raise
    
    def run(self):
        """Run the Streamlit application"""
        # Beautiful header with natural theme
        st.markdown("""
        <div class="main-header">
            <h1>📈 Stock Technical Analysis Assistant</h1>
            <p>NSE Stock Analysis with Comprehensive Technical Indicators</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Sidebar for input with enhanced styling
        st.sidebar.markdown("""
        <div style="background: linear-gradient(90deg, #4caf50, #66bb6a); color: white; padding: 1rem; border-radius: 10px; margin-bottom: 1rem;">
            <h2 style="color: white; margin: 0;">⚙️ Configuration</h2>
        </div>
        """, unsafe_allow_html=True)
        
        # Stock selection
        default_stocks = [s['symbol'] for s in config['default_stocks']]
        selected_stocks = st.sidebar.multiselect(
            "Select Stocks",
            options=default_stocks,
            default=default_stocks
        )
        
        # Analysis type selection
        analysis_types = [at.value for at in AnalysisType]
        selected_analyses = st.sidebar.multiselect(
            "Select Analysis Types",
            options=analysis_types,
            default=analysis_types
        )
        
        # Analysis mode
        mode = st.sidebar.radio(
            "Analysis Mode",
            ["Comprehensive Analysis", "Quick Scan", "Custom Selection"]
        )
        
        # Create analysis request
        analysis_request = self._create_analysis_request(
            selected_stocks, selected_analyses, mode
        )
        
        # Display plan with enhanced styling
        st.markdown("""
        <div class="analysis-card">
            <h2 style="color: #2e7d32; margin-bottom: 1rem;">📋 Analysis Plan</h2>
        """, unsafe_allow_html=True)
        self._display_plan(analysis_request)
        st.markdown("</div>", unsafe_allow_html=True)
        
        # Run analysis button with enhanced styling
        st.markdown("<br>", unsafe_allow_html=True)
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            if st.button("🚀 Run Analysis", type="primary", use_container_width=True):
                self._run_analysis(analysis_request)
    
    def _create_analysis_request(self, stocks: List[str], analyses: List[str], mode: str) -> AnalysisRequest:
        """Create analysis request based on user input"""
        
        if mode == "Quick Scan":
            # Quick scan: 200 EMA, ADX, Sentiment
            analyses = [
                AnalysisType.EMA_200.value,
                AnalysisType.TREND_ADX.value,
                AnalysisType.SENTIMENT.value
            ]
        
        # Convert string analysis types to AnalysisType enum
        analysis_type_enums = []
        for analysis_str in analyses:
            for at in AnalysisType:
                if at.value == analysis_str:
                    analysis_type_enums.append(at)
                    break
        
        return AnalysisRequest(
            stocks=stocks,
            analysis_types=analysis_type_enums
        )
    
    def _display_plan(self, request: AnalysisRequest):
        """Display analysis plan"""
        st.subheader("Configuration")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**Stocks to Analyze:**")
            for stock in request.stocks:
                st.write(f"- {stock}")
        
        with col2:
            st.write("**Analysis Types:**")
            for i, analysis in enumerate(request.analysis_types, 1):
                st.write(f"{i}. {analysis.value}")
    
    def _run_analysis(self, request: AnalysisRequest):
        """Run the complete analysis pipeline"""
        
        trace_logger.trace_action("Starting analysis pipeline", 
                                stocks_count=len(request.stocks),
                                analysis_types_count=len(request.analysis_types))
        
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        summaries = []
        
        # Calculate total steps more accurately
        total_steps = 0
        for stock in request.stocks:
            total_steps += 1  # Data fetching step
            total_steps += len(request.analysis_types)  # Analysis steps
            total_steps += 1  # Summary creation step
        total_steps += 1  # Email sending step
        
        trace_logger.trace_step("Calculated total steps", total_steps=total_steps)
        current_step = 0
        
        try:
            for stock in request.stocks:
                trace_logger.trace_action("Starting analysis for stock", stock=stock)
                
                # Fetch data
                current_step += 1
                progress = min(current_step / total_steps, 1.0)
                progress_bar.progress(progress)
                status_text.text(f"📊 Fetching data for {stock}...")
                
                try:
                    trace_logger.trace_step("Fetching stock data", stock=stock)
                    hist_data, indicators = self.perceive.fetch_all_data(stock)
                    
                    if indicators is None:
                        trace_logger.trace_warning("No indicators returned", stock=stock)
                        st.error(f"⚠️ Unable to fetch data for {stock}. Skipping.")
                        continue
                    
                    trace_logger.trace_success("Data fetched successfully", 
                                            stock=stock,
                                            data_points=len(hist_data) if hist_data is not None else 0)
                    
                except Exception as e:
                    trace_logger.trace_error(e, f"Failed to fetch data for {stock}")
                    st.error(f"⚠️ Error fetching data for {stock}: {str(e)}")
                    continue
                
                # Store indicators
                try:
                    trace_logger.trace_step("Storing indicators", stock=stock)
                    self.memory.store_indicators(stock, indicators)
                    trace_logger.trace_success("Indicators stored", stock=stock)
                except Exception as e:
                    trace_logger.trace_error(e, f"Failed to store indicators for {stock}")
                
                # Perform analyses
                results = []
                
                for analysis_type in request.analysis_types:
                    current_step += 1
                    progress = min(current_step / total_steps, 1.0)  # Ensure progress never exceeds 1.0
                    progress_bar.progress(progress)
                    
                    status_text.text(f"🔍 Analyzing {stock}: {analysis_type.value}...")
                    
                    try:
                        trace_logger.trace_action("Performing analysis", 
                                                stock=stock, 
                                                analysis_type=analysis_type.value)
                        
                        # Perform specific analysis
                        result = self._perform_analysis(stock, analysis_type, indicators)
                        
                        if result:
                            trace_logger.trace_success("Analysis completed", 
                                                    stock=stock,
                                                    analysis_type=analysis_type.value,
                                                    conclusion=result.conclusion)
                            results.append(result)
                            self.memory.store_analysis_result(result)
                        else:
                            trace_logger.trace_warning("Analysis returned no result", 
                                                    stock=stock,
                                                    analysis_type=analysis_type.value)
                            
                    except Exception as e:
                        trace_logger.trace_error(e, f"Analysis failed for {stock} - {analysis_type.value}")
                
                # Create final summary
                current_step += 1
                progress = min(current_step / total_steps, 1.0)
                progress_bar.progress(progress)
                status_text.text(f"📝 Creating summary for {stock}...")
                summary = self.decide.create_final_summary(stock, results)
                summaries.append(summary)
                
                # Store summary
                self.memory.store_final_summary(stock, summary)
                
                # Display summary
                self.act.display_summary(summary)
                
                # Show in Streamlit
                self._display_summary_streamlit(summary)
            
            # Send email
            current_step += 1
            progress = min(current_step / total_steps, 1.0)
            progress_bar.progress(progress)
            status_text.text("📧 Sending analysis email...")
            email_sent = self.act.send_analysis_email(summaries)
            
            if email_sent:
                st.success("✅ Analysis complete! Email sent successfully.")
            else:
                st.warning("⚠️ Analysis complete but email failed to send.")
            
            # Save to file
            self.act.save_summary_to_file(summaries)
            
            # Final progress
            progress_bar.progress(1.0)
            status_text.text("✅ All analyses complete!")
            
        except Exception as e:
            logger.error(f"Error in analysis pipeline: {str(e)}")
            st.error(f"❌ Error: {str(e)}")
        
        finally:
            # Clean up progress indicators
            import time
            time.sleep(2)
            progress_bar.empty()
            status_text.empty()
    
    def _perform_analysis(self, stock: str, analysis_type: AnalysisType, indicators: any) -> any:
        """Perform specific analysis type"""
        
        try:
            if analysis_type == AnalysisType.EMA_200:
                return self.decide.analyze_200_ema(indicators)
            
            elif analysis_type == AnalysisType.EMA_50:
                return self.decide.analyze_50_ema(indicators)
            
            elif analysis_type == AnalysisType.COMPARE_DMA:
                return self.decide.analyze_compare_dma(indicators)
            
            elif analysis_type == AnalysisType.VOLUME_INCREASE:
                return self.decide.analyze_volume_increase(indicators)
            
            elif analysis_type == AnalysisType.OPTION_CHAIN:
                option_data = self.perceive.fetch_option_chain(stock)
                return self.decide.analyze_option_chain(stock, option_data)
            
            elif analysis_type == AnalysisType.TREND_ADX:
                return self.decide.analyze_trend_adx(indicators)
            
            elif analysis_type == AnalysisType.SENTIMENT:
                return self.decide.analyze_sentiment(stock)
            
            else:
                logger.warning(f"Unknown analysis type: {analysis_type}")
                return None
                
        except Exception as e:
            logger.error(f"Error performing {analysis_type.value} for {stock}: {str(e)}")
            return None
    
    def _display_summary_streamlit(self, summary: FinalSummary):
        """Display summary in Streamlit with enhanced styling"""
        
        # Custom divider
        st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)
        
        # Summary card with enhanced styling
        st.markdown(f"""
        <div class="analysis-card">
            <h2 style="color: #2e7d32; margin-bottom: 1rem;">📊 {summary.stock}</h2>
        """, unsafe_allow_html=True)
        
        # Overall signal with enhanced styling
        signal_colors = {
            "BULLISH": "🟢",
            "BEARISH": "🔴", 
            "NEUTRAL": "🟡"
        }
        
        signal_bg_colors = {
            "BULLISH": "linear-gradient(90deg, #d4edda, #c3e6cb)",
            "BEARISH": "linear-gradient(90deg, #f8d7da, #f5c6cb)",
            "NEUTRAL": "linear-gradient(90deg, #fff3cd, #ffeaa7)"
        }
        
        st.markdown(f"""
        <div style="background: {signal_bg_colors.get(summary.overall_signal, 'linear-gradient(90deg, #f8f9fa, #e9ecef)')}; 
                    padding: 1rem; border-radius: 10px; margin: 1rem 0; text-align: center;">
            <h3 style="margin: 0; color: #2e7d32;">
                Overall Signal: {signal_colors.get(summary.overall_signal, '⚪')} {summary.overall_signal}
            </h3>
        </div>
        """, unsafe_allow_html=True)
        
        # Results summary with metric cards
        st.markdown("<h4 style='color: #2e7d32; margin-top: 1.5rem;'>📈 Analysis Summary</h4>", unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown(f"""
            <div class="metric-card">
                <h4 style="color: #4caf50; margin: 0;">Bullish Signals</h4>
                <h2 style="color: #2e7d32; margin: 0.5rem 0;">{summary.bullish_count}</h2>
            </div>
            """, unsafe_allow_html=True)
        with col2:
            st.markdown(f"""
            <div class="metric-card">
                <h4 style="color: #f44336; margin: 0;">Bearish Signals</h4>
                <h2 style="color: #d32f2f; margin: 0.5rem 0;">{summary.bearish_count}</h2>
            </div>
            """, unsafe_allow_html=True)
        with col3:
            st.markdown(f"""
            <div class="metric-card">
                <h4 style="color: #ff9800; margin: 0;">Neutral Signals</h4>
                <h2 style="color: #f57c00; margin: 0.5rem 0;">{summary.neutral_count}</h2>
            </div>
            """, unsafe_allow_html=True)
        
        # Detailed results with enhanced styling
        st.markdown("<h4 style='color: #2e7d32; margin-top: 2rem;'>🔍 Detailed Results</h4>", unsafe_allow_html=True)
        
        for result in summary.results:
            # Determine result styling based on conclusion
            if "BULLISH" in result.conclusion:
                result_bg = "linear-gradient(90deg, #d4edda, #c3e6cb)"
                result_color = "#155724"
            elif "BEARISH" in result.conclusion:
                result_bg = "linear-gradient(90deg, #f8d7da, #f5c6cb)"
                result_color = "#721c24"
            else:
                result_bg = "linear-gradient(90deg, #fff3cd, #ffeaa7)"
                result_color = "#856404"
            
            with st.expander(f"📊 {result.analysis_type}", expanded=False):
                st.markdown(f"""
                <div style="background: {result_bg}; padding: 1rem; border-radius: 8px; margin: 0.5rem 0;">
                    <h4 style="color: {result_color}; margin: 0 0 0.5rem 0;">Conclusion: {result.conclusion}</h4>
                    <p style="color: {result_color}; margin: 0 0 0.5rem 0;"><strong>Confidence:</strong> {result.confidence}</p>
                    <p style="color: {result_color}; margin: 0;"><strong>Reasoning:</strong> {result.reasoning}</p>
                </div>
                """, unsafe_allow_html=True)
                
                if result.data_points:
                    # Special handling for Option Chain Analysis
                    if result.analysis_type == "Option Chain Analysis" and 'calls_analysis' in result.data_points:
                        st.markdown("<h5 style='color: #2e7d32;'>📊 Detailed Option Chain Analysis</h5>", unsafe_allow_html=True)
                        
                        # Current price
                        current_price = result.data_points.get('current_price', 0)
                        st.markdown(f"<p><strong>Current Market Price:</strong> ₹{current_price}</p>", unsafe_allow_html=True)
                        
                        # Calls and Puts analysis
                        calls_analysis = result.data_points.get('calls_analysis', {})
                        puts_analysis = result.data_points.get('puts_analysis', {})
                        signals = result.data_points.get('signals', {})
                        
                        # Create columns for calls and puts
                        col1, col2 = st.columns(2)
                        
                        with col1:
                            st.markdown(f"""
                            <div style="background: linear-gradient(135deg, #e3f2fd, #bbdefb); padding: 1rem; border-radius: 8px; margin: 0.5rem 0;">
                                <h5 style="color: #1976d2; margin: 0 0 1rem 0;">📈 CALLS Analysis</h5>
                                <p style="margin: 0.25rem 0;"><strong>Open Interest Sum:</strong> {calls_analysis.get('oi_sum', 0):,.0f}</p>
                                <p style="margin: 0.25rem 0;"><strong>LTP Sum:</strong> ₹{calls_analysis.get('ltp_sum', 0):.2f}</p>
                                <p style="margin: 0.25rem 0;"><strong>Volume Sum:</strong> {calls_analysis.get('volume_sum', 0):,.0f}</p>
                                <p style="margin: 0.25rem 0;"><strong>ASK Sum:</strong> ₹{calls_analysis.get('ask_sum', 0):.2f}</p>
                            </div>
                            """, unsafe_allow_html=True)
                            
                            # Show strikes used
                            calls_strikes = result.data_points.get('calls_strikes', [])
                            if calls_strikes:
                                st.markdown(f"<p><strong>Strikes Analyzed:</strong> {', '.join([f'₹{s}' for s in calls_strikes])}</p>", unsafe_allow_html=True)
                        
                        with col2:
                            st.markdown(f"""
                            <div style="background: linear-gradient(135deg, #fce4ec, #f8bbd9); padding: 1rem; border-radius: 8px; margin: 0.5rem 0;">
                                <h5 style="color: #c2185b; margin: 0 0 1rem 0;">📉 PUTS Analysis</h5>
                                <p style="margin: 0.25rem 0;"><strong>Open Interest Sum:</strong> {puts_analysis.get('oi_sum', 0):,.0f}</p>
                                <p style="margin: 0.25rem 0;"><strong>LTP Sum:</strong> ₹{puts_analysis.get('ltp_sum', 0):.2f}</p>
                                <p style="margin: 0.25rem 0;"><strong>Volume Sum:</strong> {puts_analysis.get('volume_sum', 0):,.0f}</p>
                                <p style="margin: 0.25rem 0;"><strong>ASK Sum:</strong> ₹{puts_analysis.get('ask_sum', 0):.2f}</p>
                            </div>
                            """, unsafe_allow_html=True)
                            
                            # Show strikes used
                            puts_strikes = result.data_points.get('puts_strikes', [])
                            if puts_strikes:
                                st.markdown(f"<p><strong>Strikes Analyzed:</strong> {', '.join([f'₹{s}' for s in puts_strikes])}</p>", unsafe_allow_html=True)
                        
                        # Signal analysis
                        st.markdown("<h5 style='color: #2e7d32; margin-top: 1rem;'>🎯 Signal Analysis</h5>", unsafe_allow_html=True)
                        signal_cols = st.columns(4)
                        
                        signal_data = [
                            ("OI Signal", signals.get('oi', 'NEUTRAL'), "Open Interest"),
                            ("LTP Signal", signals.get('ltp', 'NEUTRAL'), "Last Traded Price"),
                            ("Volume Signal", signals.get('volume', 'NEUTRAL'), "Trading Volume"),
                            ("ASK Signal", signals.get('ask', 'NEUTRAL'), "Ask Price")
                        ]
                        
                        for i, (signal_name, signal_value, description) in enumerate(signal_data):
                            with signal_cols[i]:
                                if signal_value == 'BULLISH':
                                    st.markdown(f"""
                                    <div style="background: linear-gradient(135deg, #d4edda, #c3e6cb); padding: 0.75rem; border-radius: 8px; text-align: center;">
                                        <h6 style="color: #155724; margin: 0;">{signal_name}</h6>
                                        <p style="color: #155724; margin: 0.25rem 0; font-weight: bold;">{signal_value} ✅</p>
                                        <p style="color: #155724; margin: 0; font-size: 0.8rem;">{description}</p>
                                    </div>
                                    """, unsafe_allow_html=True)
                                elif signal_value == 'BEARISH':
                                    st.markdown(f"""
                                    <div style="background: linear-gradient(135deg, #f8d7da, #f5c6cb); padding: 0.75rem; border-radius: 8px; text-align: center;">
                                        <h6 style="color: #721c24; margin: 0;">{signal_name}</h6>
                                        <p style="color: #721c24; margin: 0.25rem 0; font-weight: bold;">{signal_value} ❌</p>
                                        <p style="color: #721c24; margin: 0; font-size: 0.8rem;">{description}</p>
                                    </div>
                                    """, unsafe_allow_html=True)
                                else:
                                    st.markdown(f"""
                                    <div style="background: linear-gradient(135deg, #fff3cd, #ffeaa7); padding: 0.75rem; border-radius: 8px; text-align: center;">
                                        <h6 style="color: #856404; margin: 0;">{signal_name}</h6>
                                        <p style="color: #856404; margin: 0.25rem 0; font-weight: bold;">{signal_value} ⚠️</p>
                                        <p style="color: #856404; margin: 0; font-size: 0.8rem;">{description}</p>
                                    </div>
                                    """, unsafe_allow_html=True)
                        else:
                            st.json(result.data_points)
                    
                    # Special handling for Sentiment Analysis to show sources
                    if result.analysis_type == "Sentiment Analysis" and 'sources' in result.data_points:
                        st.markdown("<h5 style='color: #2e7d32;'>📰 Sentiment Sources</h5>", unsafe_allow_html=True)
                        
                        sources = result.data_points.get('sources', [])
                        if sources:
                            for i, source in enumerate(sources, 1):
                                st.markdown(f"""
                                <div style="background: linear-gradient(135deg, #e3f2fd, #bbdefb); padding: 1rem; border-radius: 8px; margin: 0.5rem 0;">
                                    <h6 style="color: #1976d2; margin: 0 0 0.5rem 0;">{i}. {source.get('source_name', 'Unknown Source')}</h6>
                                    <p style="margin: 0.25rem 0;"><strong>URL:</strong> <a href="{source.get('url', '#')}" target="_blank">{source.get('url', 'N/A')}</a></p>
                                    <p style="margin: 0.25rem 0;"><strong>Sentiment:</strong> {source.get('sentiment', 'N/A')} (Score: {source.get('sentiment_score', 0):.3f})</p>
                                    <p style="margin: 0.25rem 0;"><strong>Confidence:</strong> {source.get('confidence', 'N/A')}</p>
                                    <p style="margin: 0.25rem 0;"><strong>Method:</strong> {source.get('method', 'N/A')}</p>
                                    {f'<p style="margin: 0.25rem 0;"><strong>Note:</strong> {source.get("note", "")}</p>' if source.get('note') else ''}
                                </div>
                                """, unsafe_allow_html=True)
                        else:
                            st.markdown("<p style='color: #666;'>No sources available</p>", unsafe_allow_html=True)
                    
                    # Display detailed data for other analysis types
                    elif result.data_points and result.analysis_type not in ["Option Chain Analysis", "Sentiment Analysis"]:
                        st.markdown("<h5 style='color: #2e7d32;'>📊 Detailed Analysis Data</h5>", unsafe_allow_html=True)
                        
                        # Display data points in a structured way
                        for key, value in result.data_points.items():
                            if isinstance(value, (int, float)):
                                if 'price' in key.lower() or 'ema' in key.lower() or 'dma' in key.lower() or 'adx' in key.lower():
                                    st.markdown(f"<p><strong>{key.replace('_', ' ').title()}:</strong> ₹{value:.2f}</p>", unsafe_allow_html=True)
                                elif 'volume' in key.lower():
                                    st.markdown(f"<p><strong>{key.replace('_', ' ').title()}:</strong> {value:,.0f}</p>", unsafe_allow_html=True)
                                else:
                                    st.markdown(f"<p><strong>{key.replace('_', ' ').title()}:</strong> {value}</p>", unsafe_allow_html=True)
                            elif isinstance(value, dict):
                                st.markdown(f"<p><strong>{key.replace('_', ' ').title()}:</strong></p>", unsafe_allow_html=True)
                                for sub_key, sub_value in value.items():
                                    if isinstance(sub_value, (int, float)):
                                        if 'price' in sub_key.lower() or 'ema' in sub_key.lower() or 'dma' in sub_key.lower():
                                            st.markdown(f"<p style='margin-left: 1rem;'><strong>{sub_key.replace('_', ' ').title()}:</strong> ₹{sub_value:.2f}</p>", unsafe_allow_html=True)
                                        else:
                                            st.markdown(f"<p style='margin-left: 1rem;'><strong>{sub_key.replace('_', ' ').title()}:</strong> {sub_value}</p>", unsafe_allow_html=True)
                                    else:
                                        st.markdown(f"<p style='margin-left: 1rem;'><strong>{sub_key.replace('_', ' ').title()}:</strong> {sub_value}</p>", unsafe_allow_html=True)
                            elif isinstance(value, list):
                                st.markdown(f"<p><strong>{key.replace('_', ' ').title()}:</strong> {', '.join(map(str, value))}</p>", unsafe_allow_html=True)
                            else:
                                st.markdown(f"<p><strong>{key.replace('_', ' ').title()}:</strong> {value}</p>", unsafe_allow_html=True)
        
        # Recommendation and risk factors with enhanced styling
        st.markdown(f"""
        <div style="background: linear-gradient(90deg, #d1ecf1, #bee5eb); padding: 1rem; border-radius: 8px; margin: 1rem 0;">
            <h4 style="color: #0c5460; margin: 0 0 0.5rem 0;">💡 Recommendation</h4>
            <p style="color: #0c5460; margin: 0;">{summary.recommendation}</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown(f"""
        <div style="background: linear-gradient(90deg, #fff3cd, #ffeaa7); padding: 1rem; border-radius: 8px; margin: 1rem 0;">
            <h4 style="color: #856404; margin: 0 0 0.5rem 0;">⚠️ Risk Factors</h4>
            <p style="color: #856404; margin: 0;">{summary.risk_factors}</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("</div>", unsafe_allow_html=True)


def main():
    """Main entry point"""
    app = StockAnalysisApp()
    app.run()


if __name__ == "__main__":
    main()

