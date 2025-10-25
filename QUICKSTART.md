# Quick Start Guide

## Step-by-Step Setup

### 1. Initial Setup
```bash
# Navigate to project directory
cd "LLM based Stock Analysis"

# Run setup script
python setup.py
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure Gmail OAuth

**Important**: Uses Gmail MCP instead of SMTP

1. Download OAuth credentials from Google Cloud Console:
   - Go to https://console.cloud.google.com/
   - Create project and enable Gmail API
   - Create OAuth 2.0 credentials (Desktop app)
   - Download as `credentials.json`
   
2. Place `credentials.json` in project directory

3. On first run, authenticate in browser

**Detailed steps**: See `GMAIL_SETUP.md`

### 4. Run Application

**Option A: Streamlit UI**
```bash
streamlit run main.py
```
Open browser to `http://localhost:8501`

**Option B: MCP Server**
```bash
python mcp_server.py
```
Server runs on `http://localhost:8000`

**Option C: Test Script**
```bash
python test_app.py
```

## Usage Examples

### Streamlit Application

1. **Start the app:**
   ```bash
   streamlit run main.py
   ```

2. **Select stocks:** Choose from default stocks or add custom ones

3. **Select analysis types:** Pick the analyses you want

4. **Click "Run Analysis"**

5. **View results:** Results displayed in UI and sent via email

### MCP API Usage

**Python Example:**
```python
from mcp_tools import MCPTools

tools = MCPTools()

# Analyze stocks
result = tools.analyze_stocks(
    stocks=["Reliance.NS", "Infy.NS"],
    analysis_types=["200 EMA Analysis", "Trend Analysis (ADX)"]
)

print(result)
```

**cURL Example:**
```bash
curl -X POST "http://localhost:8000/analyze" \
  -H "Content-Type: application/json" \
  -d '{
    "stocks": ["Reliance.NS"],
    "analysis_types": ["200 EMA Analysis"]
  }'
```

## Common Issues

### Issue: Email not sending
**Solution:** Check `.env` file has correct credentials and use App Password for Gmail

### Issue: No data retrieved
**Solution:** Check internet connection and verify stock symbols end with `.NS`

### Issue: Module import errors
**Solution:** Run `pip install -r requirements.txt` again

### Issue: Port already in use
**Solution:** Change port in `config.yaml` or stop conflicting service

## Next Steps

1. ✅ Run test script to verify setup
2. ✅ Try Streamlit UI with default stocks
3. ✅ Check email for analysis results
4. ✅ Explore different analysis types
5. ✅ Integrate MCP API into your workflow

## Support

Check logs in `logs/stock_analysis.log` for detailed information.

