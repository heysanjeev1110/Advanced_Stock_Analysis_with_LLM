# Rate Limiting Guide - Fixing Yahoo Finance Errors

## Problem

You're seeing this error:
```
Unable to retrieve historical data for Reliance.NS. Reason: Too Many Requests. Rate limited.
```

## Why This Happens

Yahoo Finance API has rate limits to prevent abuse. When you make too many requests too quickly, they temporarily block your requests.

## Solution Implemented

The application now includes **automatic rate limiting and retry logic**:

### Features Added

1. **Automatic Delays**: 2-second delay between requests
2. **Retry Logic**: Up to 3 attempts with exponential backoff
3. **Smart Detection**: Detects rate limit errors automatically
4. **Wait Times**: Longer waits for rate limit errors (5s, 10s, 15s)

## How It Works

### Request Flow

```
Fetch Request → Check Rate Limit → Wait if Needed → Make Request
                                      ↓
                             If Rate Limited
                                      ↓
                    Wait (5-15 seconds) → Retry
                                      ↓
                             Up to 3 attempts
```

### Configuration

In `config.yaml`:
```yaml
yahoo_finance:
  request_delay: 2  # Seconds between requests
  max_retries: 3    # Number of retry attempts
  timeout: 30       # Request timeout
```

## Adjusting Settings

### If Still Getting Rate Limited

Increase the delay in `config.yaml`:
```yaml
yahoo_finance:
  request_delay: 5  # Increased from 2 to 5 seconds
```

### If Requests Too Slow

Decrease the delay (risky - may hit rate limits):
```yaml
yahoo_finance:
  request_delay: 1  # Reduced from 2 to 1 second
```

## Quick Fixes

### Option 1: Wait and Retry
Simply wait 5-10 minutes and try again. Yahoo Finance rate limits reset quickly.

### Option 2: Reduce Stock Count
Analyze fewer stocks at once:
- Instead of 5 stocks, analyze 2-3
- Complete analysis, then run again for other stocks

### Option 3: Use Different Data Source
If rate limiting persists, consider:
- Using alternative APIs (Alpha Vantage, IEX Cloud)
- Caching data locally
- Using paid Yahoo Finance API

## Testing the Fix

Run the test script:
```bash
python test_app.py
```

You should see:
```
✅ Perceive module working
   Current Price: 2500.15
   EMA 200: 2450.32
   ADX: 45.2
```

## Monitoring

Check logs for rate limiting behavior:
```bash
tail -f logs/stock_analysis.log
```

Look for:
- `Rate limiting: waiting X seconds`
- `Rate limited. Waiting X seconds before retry...`
- `Successfully fetched X days of data`

## Best Practices

1. **Don't Run Tests Too Often**: Space out your tests
2. **Cache Data**: The `memory.py` module stores data locally
3. **Analyze During Off-Hours**: Yahoo Finance may have different limits
4. **Use Single Stock for Testing**: Test with one stock first

## Expected Behavior

### Normal Operation
```
[FETCH] Fetching data for Reliance.NS (attempt 1/3)
✅ Successfully fetched 200 days of data for Reliance.NS
```

### Rate Limited
```
[FETCH] Fetching data for Reliance.NS (attempt 1/3)
⚠️ Attempt 1 failed: Too Many Requests
Rate limited. Waiting 5 seconds before retry...
[FETCH] Fetching data for Reliance.NS (attempt 2/3)
✅ Successfully fetched 200 days of data for Reliance.NS
```

## Troubleshooting

### Issue: Still getting rate limited after changes

**Cause**: Yahoo Finance may have temporarily banned your IP
**Solution**: 
1. Wait 15-30 minutes
2. Check if you can access finance.yahoo.com in browser
3. Restart your application

### Issue: Requests taking too long

**Cause**: Large delay settings
**Solution**: Reduce `request_delay` in config.yaml

### Issue: Some stocks work, others don't

**Cause**: Different rate limits for different symbols
**Solution**: Normal behavior, retry logic handles this

## Contact

If rate limiting persists after following this guide:
1. Check Yahoo Finance status: https://status.yahoo.com/
2. Review logs in `logs/stock_analysis.log`
3. Try analyzing one stock at a time

## Summary

The application now:
- ✅ Automatically handles rate limits
- ✅ Retries failed requests
- ✅ Waits between requests
- ✅ Uses exponential backoff
- ✅ Is configurable via config.yaml

**You shouldn't see rate limit errors anymore!**

