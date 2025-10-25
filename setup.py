"""
Setup script for Stock Technical Analysis Assistant
"""
import os

def setup_environment():
    """Setup directories and files"""
    
    # Create logs directory
    if not os.path.exists('logs'):
        os.makedirs('logs')
        print("✅ Created logs directory")
    
    # Create data directory
    if not os.path.exists('data'):
        os.makedirs('data')
        print("✅ Created data directory")
    
    # Create .env file if it doesn't exist
    if not os.path.exists('.env'):
        with open('.env', 'w') as f:
            f.write("""# Gmail OAuth Configuration
GMAIL_CREDS_FILE=credentials.json
GMAIL_TOKEN_PATH=token.json

# MCP Configuration (optional)
MCP_HOST=localhost
MCP_PORT=8000

# Yahoo Finance Configuration
YAHOO_FINANCE_TIMEOUT=30
""")
        print("✅ Created .env file")
    
    # Check for Gmail credentials
    if not os.path.exists('credentials.json'):
        print("\n⚠️  Gmail OAuth credentials not found!")
        print("Please download credentials.json from Google Cloud Console:")
        print("1. Go to https://console.cloud.google.com/")
        print("2. Create a new project or select existing one")
        print("3. Enable Gmail API")
        print("4. Create OAuth 2.0 credentials")
        print("5. Download credentials.json")
        print("6. Place it in the project directory")
    
    print("\nSetup complete! Please:")
    print("1. Update .env file with your email credentials")
    print("2. Run: pip install -r requirements.txt")
    print("3. Run: streamlit run main.py")


if __name__ == "__main__":
    setup_environment()

