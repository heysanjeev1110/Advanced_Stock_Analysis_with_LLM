#!/bin/bash

# Stock Technical Analysis Assistant - Start Script

echo "=========================================="
echo "Stock Technical Analysis Assistant"
echo "=========================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✅ Python 3 found: $(python3 --version)"
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

# Create necessary directories
echo "Creating directories..."
mkdir -p logs
mkdir -p data

# Check if .env exists
if [ ! -f ".env" ]; then
    echo "⚠️  .env file not found. Creating template..."
    cat > .env << EOF
# Gmail OAuth Configuration
GMAIL_CREDS_FILE=credentials.json
GMAIL_TOKEN_PATH=token.json

# MCP Configuration (optional)
MCP_HOST=localhost
MCP_PORT=8000

# Yahoo Finance Configuration
YAHOO_FINANCE_TIMEOUT=30
EOF
    echo "✅ Created .env file."
    echo ""
fi

# Check for Gmail credentials
if [ ! -f "credentials.json" ]; then
    echo "⚠️  Gmail OAuth credentials not found!"
    echo "Please download credentials.json from Google Cloud Console."
    echo "See GMAIL_SETUP.md for detailed instructions."
    echo ""
fi

echo ""
echo "=========================================="
echo "Setup Complete!"
echo "=========================================="
echo ""
echo "Next steps:"
echo "1. Download Gmail OAuth credentials (credentials.json)"
echo "   See GMAIL_SETUP.md for instructions"
echo "2. Run the application:"
echo "   - Streamlit UI:  streamlit run main.py"
echo "   - MCP Server:    python mcp_server.py"
echo "   - Test:          python test_app.py"
echo ""
echo "Or run:"
echo "   streamlit run main.py"
echo ""
echo "Note: First run will open browser for Gmail authentication"
echo ""

