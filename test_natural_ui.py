#!/usr/bin/env python3
"""
Test script to demonstrate the enhanced natural scenery UI background
"""

import streamlit as st
import time

# Page configuration
st.set_page_config(
    page_title="Natural Scenery UI Test",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Enhanced natural scenery CSS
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

def main():
    """Main function to demonstrate the natural scenery UI"""
    
    # Beautiful header with natural theme
    st.markdown("""
    <div class="main-header">
        <h1>🌿 Natural Scenery UI Demo</h1>
        <p>Enhanced Background with Light Natural Scenery</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar for configuration
    st.sidebar.markdown("""
    <div style="background: linear-gradient(90deg, #4caf50, #66bb6a); color: white; padding: 1rem; border-radius: 10px; margin-bottom: 1rem;">
        <h2 style="color: white; margin: 0;">⚙️ Configuration</h2>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar controls
    st.sidebar.selectbox("Select Theme", ["Natural Scenery", "Forest Theme", "Ocean Theme"])
    st.sidebar.slider("Animation Speed", 1, 10, 5)
    st.sidebar.checkbox("Enable Patterns", value=True)
    
    # Main content area
    st.markdown("""
    <div class="analysis-card">
        <h2 style="color: #2e7d32; margin-bottom: 1rem;">🌱 Natural Scenery Features</h2>
    </div>
    """, unsafe_allow_html=True)
    
    # Feature cards
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="metric-card">
            <h4 style="color: #4caf50; margin: 0;">🌿 Animated Gradient</h4>
            <p style="color: #2e7d32; margin: 0.5rem 0;">Smooth color transitions that mimic natural light</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-card">
            <h4 style="color: #4caf50; margin: 0;">🌊 Subtle Patterns</h4>
            <p style="color: #2e7d32; margin: 0.5rem 0;">Radial gradients that add depth and texture</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="metric-card">
            <h4 style="color: #4caf50; margin: 0;">✨ Glass Effect</h4>
            <p style="color: #2e7d32; margin: 0.5rem 0;">Backdrop blur for modern glassmorphism</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Custom divider
    st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)
    
    # Demo section
    st.markdown("""
    <div class="analysis-card">
        <h2 style="color: #2e7d32; margin-bottom: 1rem;">🎨 Background Colors</h2>
        <p style="color: #2e7d32;">The background uses a sophisticated gradient with these natural colors:</p>
        <ul style="color: #2e7d32;">
            <li><strong>#e8f5e8</strong> - Light mint green (like fresh leaves)</li>
            <li><strong>#f0f8f0</strong> - Soft sage green (like morning grass)</li>
            <li><strong>#e6f3ff</strong> - Sky blue (like clear morning sky)</li>
        </ul>
        <p style="color: #2e7d32;">These colors create a calming, natural atmosphere that's easy on the eyes.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Interactive demo
    st.markdown("""
    <div class="analysis-card">
        <h2 style="color: #2e7d32; margin-bottom: 1rem;">🔄 Animation Demo</h2>
        <p style="color: #2e7d32;">Watch the background gradient shift smoothly through different natural color combinations.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Button to refresh
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🔄 Refresh Animation", type="primary", use_container_width=True):
            st.rerun()
    
    # Footer
    st.markdown("""
    <div style="text-align: center; margin-top: 2rem; color: #666;">
        <p>🌿 Natural Scenery UI - Enhanced Background Design</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
