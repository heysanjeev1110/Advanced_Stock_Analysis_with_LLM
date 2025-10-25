# 📈 Stock Technical Analysis Assistant

A comprehensive AI-powered stock technical analysis application specializing in Indian NSE stocks, providing real-time analysis with detailed technical indicators, option chain analysis, and sentiment analysis.

## 🎯 Project Overview

### Purpose
The Stock Technical Analysis Assistant is designed to provide professional-grade technical analysis for Indian stock markets, combining traditional technical indicators with modern AI capabilities to deliver actionable investment insights.

### Target Audience
- **Individual Investors**: Retail investors looking for comprehensive technical analysis
- **Traders**: Day traders and swing traders requiring detailed market insights
- **Financial Analysts**: Professionals needing systematic analysis tools
- **Students**: Finance students learning technical analysis concepts
- **Investment Advisors**: Professionals providing client advisory services

## 🏗️ Architecture Overview

### High-Level Design
The application follows a **modular, AI-driven architecture** with clear separation of concerns:

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Streamlit UI  │────│   Main Module   │────│  Analysis Core  │
│   (Frontend)    │    │  (Orchestrator) │    │   (Business)    │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         │                       │                       │
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Email System  │    │   Memory Store  │    │   Data Sources  │
│   (Gmail MCP)   │    │   (Persistence) │    │   (CSV/APIs)    │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

### Core Modules

#### 1. **Perceive Module** (`perceive.py`)
- **Purpose**: Data acquisition and preprocessing
- **Responsibilities**:
  - Fetch historical stock data from CSV files
  - Retrieve real-time prices from NSE/Yahoo Finance
  - Load option chain data
  - Calculate technical indicators (EMA, DMA, ADX, OBV)
- **Data Sources**:
  - Local CSV files for historical OHLCV data
  - NSE India API for real-time prices
  - Yahoo Finance API (fallback)
  - Local CSV files for option chain data

#### 2. **Memory Module** (`memory.py`)
- **Purpose**: Data persistence and storage
- **Responsibilities**:
  - Store technical indicators
  - Cache analysis results
  - Maintain historical analysis data
  - Manage data relationships

#### 3. **Decide Module** (`decide.py`)
- **Purpose**: Core analysis engine
- **Responsibilities**:
  - Perform technical analysis calculations
  - Execute option chain analysis
  - Conduct sentiment analysis from multiple sources
  - Generate trading signals and recommendations
- **Analysis Types**:
  - 200 EMA Analysis
  - 50 EMA Analysis
  - DMA Comparison (10, 20, 30)
  - Volume Analysis
  - Option Chain Analysis (CALLS/PUTS)
  - ADX Trend Analysis
  - Sentiment Analysis

#### 4. **Act Module** (`act.py`)
- **Purpose**: Action execution and reporting
- **Responsibilities**:
  - Send analysis reports via Gmail
  - Display results in Streamlit UI
  - Save analysis summaries to files
  - Handle email notifications

#### 5. **Main Module** (`main.py`)
- **Purpose**: Application orchestration and UI
- **Responsibilities**:
  - Coordinate all modules
  - Manage user interface
  - Handle user interactions
  - Control analysis workflow

## 🤖 LLM Integration

### How LLM is Used
The application leverages **Model Context Protocol (MCP)** for AI-powered analysis:

#### 1. **Gmail MCP Server** (`mcp_server_gmail.py`)
- **Purpose**: AI-powered email communication
- **Capabilities**:
  - Send analysis reports via Gmail API
  - Retrieve and manage emails
  - Handle OAuth 2.0 authentication
  - Process email content intelligently

#### 2. **Sentiment Analysis**
- **Multi-source sentiment analysis** using web scraping and AI:
  - Financial news analysis (Google News)
  - Social media sentiment (Twitter/Reddit)
  - Analyst reports analysis
  - Investment forum discussions
- **AI-powered reasoning** for sentiment interpretation
- **Source validation** with URLs and confidence scoring

#### 3. **Analysis Reasoning**
- **AI-generated explanations** for each analysis result
- **Confidence scoring** based on multiple data points
- **Intelligent signal interpretation** combining technical and fundamental factors

## 📊 Analysis Methodology

### High-Level Analysis Process

#### 1. **Data Collection Phase**
```
Stock Selection → Historical Data → Real-time Prices → Option Chain Data
```

#### 2. **Technical Analysis Phase**
```
Price Data → Indicator Calculation → Signal Generation → Confidence Scoring
```

#### 3. **Multi-dimensional Analysis**
- **Technical Indicators**: EMA, DMA, ADX, Volume analysis
- **Option Chain Analysis**: CALLS/PUTS sentiment and positioning
- **Market Sentiment**: News, social media, analyst reports
- **Risk Assessment**: Volatility and trend strength analysis

#### 4. **Decision Synthesis**
```
Multiple Signals → AI Reasoning → Final Recommendation → Risk Factors
```

### Analysis Types Explained

#### **EMA Analysis (200 & 50)**
- **200 EMA**: Long-term trend identification
- **50 EMA**: Medium-term momentum analysis
- **Signal Logic**: Price above/below EMA with percentage deviation

#### **DMA Comparison**
- **10, 20, 30 DMA**: Short to medium-term moving averages
- **Gap Analysis**: Percentage differences between DMAs
- **Trend Confirmation**: Multiple timeframe alignment

#### **Option Chain Analysis**
- **CALLS Analysis**: Bullish sentiment indicators
- **PUTS Analysis**: Bearish sentiment indicators
- **Signal Generation**: OI, LTP, Volume, ASK comparisons
- **Strike Selection**: Closest to current market price

#### **ADX Trend Analysis**
- **Trend Strength**: Strong (>40), Moderate (25-40), Weak (<25)
- **Direction Analysis**: Price vs EMA relationship
- **Momentum Confirmation**: Trend persistence indicators

## ✨ Key Features

### 🎨 **User Interface**
- **Beautiful Natural Scenery Background**: Animated gradient with natural colors
- **Responsive Design**: Works on desktop and mobile devices
- **Interactive Analysis**: Expandable sections with detailed data
- **Real-time Progress**: Smooth progress tracking with visual feedback
- **Professional Styling**: Glassmorphism effects and modern UI elements

### 📈 **Technical Analysis**
- **Comprehensive Indicators**: EMA, DMA, ADX, OBV, Volume analysis
- **Multi-timeframe Analysis**: Short, medium, and long-term perspectives
- **Signal Generation**: Bullish, Bearish, and Neutral signals
- **Confidence Scoring**: High, Medium, Low confidence levels
- **Detailed Reasoning**: AI-generated explanations for each analysis

### 📊 **Option Chain Analysis**
- **Real-time Option Data**: Current market prices and option chains
- **CALLS/PUTS Analysis**: Detailed breakdown of option sentiment
- **Strike Price Analysis**: Closest strikes to current market price
- **Volume and OI Analysis**: Open interest and volume patterns
- **Signal Interpretation**: Bullish/Bearish option positioning

### 🌐 **Sentiment Analysis**
- **Multi-source Sentiment**: News, social media, analyst reports, forums
- **Source Validation**: URLs and confidence scoring for each source
- **Real-time Updates**: Current market sentiment analysis
- **Sentiment Scoring**: Quantitative sentiment measurement
- **Source Transparency**: Full disclosure of data sources

### 📧 **Reporting & Communication**
- **Email Integration**: Gmail API for professional email delivery
- **Automated Reports**: Scheduled analysis reports
- **PDF Generation**: Professional report formatting
- **Multi-recipient Support**: Send to multiple email addresses
- **Report Archiving**: Historical analysis storage

### 🔍 **Data Management**
- **Local Data Storage**: CSV files for historical data
- **Real-time Price Updates**: NSE and Yahoo Finance integration
- **Data Validation**: Quality checks and error handling
- **Fallback Mechanisms**: Multiple data sources for reliability
- **Rate Limiting**: Smart API usage to avoid limits

## 🛠️ Technology Stack

### **Frontend**
- **Streamlit**: Modern web application framework
- **Custom CSS**: Advanced styling with animations and effects
- **HTML/CSS**: Enhanced UI components and layouts

### **Backend**
- **Python 3.8+**: Core programming language
- **Pydantic**: Data validation and serialization
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical computations

### **Data Processing**
- **TA-Lib**: Technical analysis indicators
- **BeautifulSoup**: Web scraping for sentiment analysis
- **Requests**: HTTP client for API calls
- **CSV Processing**: Local data file handling

### **AI & Communication**
- **Model Context Protocol (MCP)**: AI integration framework
- **Gmail API**: Email communication
- **OAuth 2.0**: Secure authentication
- **Google APIs**: News and search integration

### **Data Sources**
- **NSE India**: Real-time stock prices
- **Yahoo Finance**: Backup price data
- **Google News**: Financial news sentiment
- **Local CSV Files**: Historical data storage

### **Development Tools**
- **YAML**: Configuration management
- **Logging**: Comprehensive trace logging
- **Error Handling**: Robust exception management
- **Testing**: Unit and integration tests

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- Gmail account for email functionality
- Internet connection for real-time data

### Installation
```bash
# Clone the repository
git clone <repository-url>
cd "LLM based Stock Analysis"

# Install dependencies
pip install -r requirements.txt

# Set up Gmail credentials (optional)
# Download credentials.json from Google Cloud Console
# Place in project root directory

# Run the application
streamlit run main.py
```

### Configuration
1. **Gmail Setup**: Configure OAuth credentials for email functionality
2. **Data Sources**: Ensure CSV files are in the project directory
3. **API Keys**: Set up NSE/Yahoo Finance access if needed

## 📁 Project Structure
```
LLM based Stock Analysis/
├── main.py                 # Main application entry point
├── perceive.py            # Data acquisition module
├── memory.py              # Data persistence module
├── decide.py              # Analysis engine module
├── act.py                 # Action execution module
├── models.py              # Data models and schemas
├── config.yaml            # Application configuration
├── requirements.txt       # Python dependencies
├── trace_logger.py        # Enhanced logging system
├── gmail_server.py        # Gmail MCP server
├── mcp_server_gmail.py    # Gmail MCP implementation
├── *.csv                  # Stock data files
├── logs/                  # Application logs
└── README.md              # This file
```

## 🔧 Configuration

### Analysis Parameters
- **Lookback Period**: 200 days default
- **Volume Threshold**: 5% increase threshold
- **ADX Thresholds**: Strong (40), Moderate (25)
- **EMA Periods**: 200, 50 days
- **DMA Periods**: 10, 20, 30 days

### Email Settings
- **Recipient**: Configurable email address
- **Subject**: Customizable report subject
- **Frequency**: On-demand or scheduled reports

## 📊 Sample Analysis Output

### 200 EMA Analysis
```
Conclusion: BEARISH ❌
Confidence: Medium
Current Price: ₹1451.60
EMA 200: ₹1482.83
Difference: -2.11%
```

### Option Chain Analysis
```
Overall Signal: BULLISH ✅
CALLS Analysis:
- Open Interest Sum: 1,250,000
- LTP Sum: ₹45.50
- Volume Sum: 850,000

PUTS Analysis:
- Open Interest Sum: 980,000
- LTP Sum: ₹38.20
- Volume Sum: 720,000
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For support and questions:
- Create an issue in the repository
- Check the documentation
- Review the test files for examples

## 🔮 Future Enhancements

- **Machine Learning Integration**: Predictive modeling capabilities
- **More Exchanges**: Support for BSE and international markets
- **Advanced Charting**: Interactive price charts and technical overlays
- **Portfolio Management**: Multi-stock portfolio analysis
- **Mobile App**: Native mobile application
- **API Development**: RESTful API for third-party integrations

---

**Built with ❤️ for the Indian Stock Market Community**