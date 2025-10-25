"""
Perceive Module: Data fetching and perception from external sources
Fetches stock data from local CSV files and current prices from NSE
"""
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple
import logging
import time
import requests
from bs4 import BeautifulSoup
from models import StockData, TechnicalIndicators
import yaml

# Load configuration
with open('config.yaml', 'r') as f:
    config = yaml.safe_load(f)

# Setup logging
logging.basicConfig(
    level=getattr(logging, config['logging']['level']),
    format=config['logging']['format']
)
logger = logging.getLogger(__name__)


class PerceiveModule:
    """Module responsible for fetching and perceiving market data"""
    
    def __init__(self):
        self.lookback_days = config['analysis']['lookback_days']
        
        # Stock symbol to CSV file mapping
        self.stock_files = {
            'Reliance.NS': 'RELIANCE.csv',
            'Infy.NS': 'INFY.csv',
            'HindUnilvr.NS': 'HINDUNILVR.csv',
            'HDFCBANK.NS': 'HDFCBANK.csv',
            'BAJFINANCE.NS': 'BAJFINANCE.csv'
        }
        
        # Current market prices (as of latest update)
        self.current_prices = {
            'Reliance.NS': 1451.6,
            'HDFCBANK.NS': 994.75,
            'Infy.NS': 1525.4,
            'BAJFINANCE.NS': 1089.8,
            'HindUnilvr.NS': 2516.4
        }
        
        # NSE symbol mapping for real-time prices (backup)
        self.nse_symbols = {
            'Reliance.NS': 'RELIANCE',
            'Infy.NS': 'INFY',
            'HindUnilvr.NS': 'HINDUNILVR',
            'HDFCBANK.NS': 'HDFCBANK',
            'BAJFINANCE.NS': 'BAJFINANCE'
        }
        
        # Option chain file mapping
        self.option_files = {
            'Reliance.NS': 'option-chain-RELIANCE.csv',
            'Infy.NS': 'option-chain-INFY.csv',
            'HindUnilvr.NS': 'option-chain-HINDUNILVR.csv',
            'HDFCBANK.NS': 'option-chain-HDFCBANK.csv',
            'BAJFINANCE.NS': 'option-chain-BAJFINANCE.csv'
        }
        
        logger.info(f"PerceiveModule initialized with lookback_days={self.lookback_days}")
        logger.info("Using local CSV files for historical data and stored current prices")
    
    def _rate_limit(self):
        """Implement rate limiting between requests"""
        current_time = time.time()
        time_since_last = current_time - self.last_request_time
        
        if time_since_last < self.request_delay:
            sleep_time = self.request_delay - time_since_last
            logger.info(f"Rate limiting: waiting {sleep_time:.2f} seconds")
            time.sleep(sleep_time)
        
        self.last_request_time = time.time()
    
    def fetch_stock_data(self, symbol: str) -> Optional[pd.DataFrame]:
        """
        Fetch historical OHLCV data from local CSV files
        
        Args:
            symbol: Stock symbol (e.g., 'Reliance.NS')
            
        Returns:
            DataFrame with OHLCV data or None if fetch fails
        """
        try:
            logger.info(f"[FETCH] Loading data for {symbol} from CSV")
            
            # Get CSV file for this symbol
            csv_file = self.stock_files.get(symbol)
            if not csv_file:
                logger.error(f"⚠️ No CSV file found for {symbol}")
                return None
            
            # Read CSV file
            df = pd.read_csv(csv_file)
            
            # Clean column names (remove extra spaces)
            df.columns = df.columns.str.strip()
            
            # Parse date column
            df['Date'] = pd.to_datetime(df['Date'], format='%d-%b-%Y')
            
            # Select and rename columns to match expected format
            hist_data = pd.DataFrame({
                'Open': pd.to_numeric(df['Open Price'].str.replace(',', ''), errors='coerce'),
                'High': pd.to_numeric(df['High Price'].str.replace(',', ''), errors='coerce'),
                'Low': pd.to_numeric(df['Low Price'].str.replace(',', ''), errors='coerce'),
                'Close': pd.to_numeric(df['Close Price'].str.replace(',', ''), errors='coerce'),
                'Volume': pd.to_numeric(df['Total Traded Quantity'].str.replace(',', ''), errors='coerce')
            })
            
            # Set date as index
            hist_data.index = df['Date']
            
            # Sort by date
            hist_data = hist_data.sort_index()
            
            if hist_data.empty:
                logger.warning(f"⚠️ Unable to load data for {symbol}. Data is empty.")
                return None
            
            logger.info(f"✅ Successfully loaded {len(hist_data)} days of data for {symbol}")
            return hist_data
            
        except Exception as e:
            logger.error(f"⚠️ Unable to load data for {symbol}. Reason: {str(e)}")
            return None
    
    def fetch_current_price_nse(self, symbol: str) -> Optional[float]:
        """
        Fetch current stock price from NSE website using alternative methods
        
        Args:
            symbol: Stock symbol (e.g., 'Reliance.NS')
            
        Returns:
            Current price or None if fetch fails
        """
        try:
            logger.info(f"[FETCH] Fetching current price from NSE for {symbol}")
            
            # Get NSE symbol
            nse_symbol = self.nse_symbols.get(symbol)
            if not nse_symbol:
                logger.error(f"⚠️ No NSE symbol mapping found for {symbol}")
                return None
            
            # Try multiple NSE endpoints
            urls = [
                f"https://www.nseindia.com/api/quote-equity?symbol={nse_symbol}",
                f"https://www.nseindia.com/api/quote-equity?symbol={nse_symbol}&section=trade_info",
                f"https://www.nseindia.com/api/allIndices",
                f"https://query1.finance.yahoo.com/v8/finance/chart/{nse_symbol}.NS"
            ]
            
            headers = {
                'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
                'Accept': 'application/json, text/html, */*',
                'Accept-Language': 'en-US,en;q=0.9',
                'Accept-Encoding': 'gzip, deflate, br',
                'Connection': 'keep-alive',
                'Referer': 'https://www.nseindia.com/',
                'Origin': 'https://www.nseindia.com',
                'Sec-Fetch-Dest': 'empty',
                'Sec-Fetch-Mode': 'cors',
                'Sec-Fetch-Site': 'same-origin',
            }
            
            for i, url in enumerate(urls):
                try:
                    logger.info(f"[FETCH] Trying URL {i+1}/{len(urls)}: {url}")
                    
                    # Make request with timeout
                    response = requests.get(url, headers=headers, timeout=15)
                    
                    if response.status_code == 200:
                        data = response.json()
                        
                        # Try different price extraction methods
                        current_price = None
                        
                        if 'priceInfo' in data:
                            current_price = data['priceInfo'].get('lastPrice')
                        elif 'chart' in data and 'result' in data['chart']:
                            result = data['chart']['result'][0]
                            if 'meta' in result:
                                current_price = result['meta'].get('regularMarketPrice')
                        elif 'data' in data:
                            # For indices API
                            for item in data['data']:
                                if item.get('symbol') == nse_symbol:
                                    current_price = item.get('lastPrice')
                                    break
                        
                        if current_price:
                            logger.info(f"✅ Current NSE price for {symbol}: ₹{current_price}")
                            return float(current_price)
                        else:
                            logger.warning(f"⚠️ Price not found in response from URL {i+1}")
                    
                    else:
                        logger.warning(f"⚠️ HTTP {response.status_code} from URL {i+1}")
                        
                except requests.exceptions.RequestException as e:
                    logger.warning(f"⚠️ Request error for URL {i+1}: {str(e)}")
                    continue
                except Exception as e:
                    logger.warning(f"⚠️ Parse error for URL {i+1}: {str(e)}")
                    continue
            
            logger.warning(f"⚠️ All NSE URLs failed for {symbol}")
            return None
                
        except Exception as e:
            logger.error(f"⚠️ Error fetching NSE price for {symbol}: {str(e)}")
            return None
    
    def fetch_current_price_yahoo(self, symbol: str) -> Optional[float]:
        """
        Fetch current stock price from Yahoo Finance
        
        Args:
            symbol: Stock symbol (e.g., 'Reliance.NS')
            
        Returns:
            Current price or None if fetch fails
        """
        try:
            logger.info(f"[FETCH] Fetching current price from Yahoo Finance for {symbol}")
            
            # Get NSE symbol
            nse_symbol = self.nse_symbols.get(symbol)
            if not nse_symbol:
                logger.error(f"⚠️ No NSE symbol mapping found for {symbol}")
                return None
            
            # Yahoo Finance URL
            url = f"https://query1.finance.yahoo.com/v8/finance/chart/{nse_symbol}.NS"
            
            headers = {
                'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
                'Accept': 'application/json',
                'Accept-Language': 'en-US,en;q=0.9',
            }
            
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            
            # Extract price from Yahoo Finance response
            if 'chart' in data and 'result' in data['chart']:
                result = data['chart']['result'][0]
                if 'meta' in result:
                    current_price = result['meta'].get('regularMarketPrice')
                    if current_price:
                        logger.info(f"✅ Current Yahoo price for {symbol}: ₹{current_price}")
                        return float(current_price)
            
            logger.warning(f"⚠️ Price not found in Yahoo Finance response for {symbol}")
            return None
                
        except Exception as e:
            logger.error(f"⚠️ Error fetching Yahoo price for {symbol}: {str(e)}")
            return None
    
    def fetch_current_price(self, symbol: str) -> Optional[float]:
        """
        Fetch current stock price from stored prices (with internet fallback)
        
        Args:
            symbol: Stock symbol
            
        Returns:
            Current price or None if fetch fails
        """
        # Use stored current prices first
        stored_price = self.current_prices.get(symbol)
        if stored_price:
            logger.info(f"✅ Using stored current price for {symbol}: ₹{stored_price}")
            return stored_price
        
        # Fallback to internet sources if not in stored prices
        logger.info(f"[FETCH] No stored price for {symbol}, trying internet sources...")
        
        # Add delay to prevent rate limiting
        time.sleep(2)
        
        # Try Yahoo Finance first (usually more reliable)
        yahoo_price = self.fetch_current_price_yahoo(symbol)
        if yahoo_price:
            return yahoo_price
        
        # Try NSE
        nse_price = self.fetch_current_price_nse(symbol)
        if nse_price:
            return nse_price
        
        # Fallback to CSV data
        logger.info(f"[FETCH] All online sources failed, using CSV data for {symbol}")
        try:
            # Load data from CSV
            hist_data = self.fetch_stock_data(symbol)
            
            if hist_data is None or hist_data.empty:
                return None
            
            # Get most recent close price
            current_price = float(hist_data['Close'].iloc[-1])
            
            logger.info(f"✅ Current price from CSV for {symbol}: ₹{current_price}")
            return current_price
                
        except Exception as e:
            logger.error(f"⚠️ Unable to retrieve current price for {symbol}. Reason: {str(e)}")
            return None
    
    def fetch_volume_data(self, symbol: str, days: int = 5) -> Optional[List[int]]:
        """
        Fetch volume data for last N days
        
        Args:
            symbol: Stock symbol
            days: Number of days to fetch
            
        Returns:
            List of volume values or None if fetch fails
        """
        try:
            logger.info(f"[FETCH] Fetching volume data for {symbol} (last {days} days)")
            hist_data = self.fetch_stock_data(symbol)
            
            if hist_data is None or hist_data.empty:
                return None
            
            # Get last N days of volume
            volumes = hist_data['Volume'].tail(days).tolist()
            volumes = [int(v) for v in volumes]
            
            logger.info(f"✅ Volume data for {symbol}: {volumes}")
            return volumes
            
        except Exception as e:
            logger.error(f"⚠️ Unable to retrieve volume data for {symbol}. Reason: {str(e)}")
            return None
    
    def fetch_option_chain(self, symbol: str) -> Optional[Dict]:
        """
        Fetch option chain data from local CSV
        
        Args:
            symbol: Stock symbol
            
        Returns:
            Dictionary with option chain data or None if unavailable
        """
        try:
            logger.info(f"[FETCH] Loading option chain for {symbol}")
            
            # Get option chain file for this symbol
            option_file = self.option_files.get(symbol)
            if not option_file:
                logger.warning(f"⚠️ No option chain file found for {symbol}")
                return None
            
            # Read option chain CSV (skip first row, use second as header)
            option_df = pd.read_csv(option_file, skiprows=1)
            
            # Return as dictionary
            result = {
                'symbol': symbol,
                'raw_data': option_df.to_dict('records'),
                'columns': list(option_df.columns),
                'shape': option_df.shape
            }
            
            logger.info(f"✅ Option chain data loaded for {symbol}")
            return result
                
        except Exception as e:
            logger.error(f"⚠️ Unable to load option chain for {symbol}. Reason: {str(e)}")
            return None
    
    def calculate_indicators(self, symbol: str, hist_data: pd.DataFrame) -> Optional[TechnicalIndicators]:
        """
        Calculate all technical indicators
        
        Args:
            symbol: Stock symbol
            hist_data: Historical OHLCV DataFrame
            
        Returns:
            TechnicalIndicators object or None if calculation fails
        """
        try:
            logger.info(f"[COMPUTE] Calculating indicators for {symbol}")
            
            if hist_data is None or hist_data.empty:
                logger.error(f"Cannot calculate indicators: no data for {symbol}")
                return None
            
            # Get current price (most recent close)
            current_price = float(hist_data['Close'].iloc[-1])
            
            # Calculate 200 EMA
            ema_200 = hist_data['Close'].ewm(span=200, adjust=False).mean().iloc[-1]
            
            # Calculate 50 EMA
            ema_50 = hist_data['Close'].ewm(span=50, adjust=False).mean().iloc[-1]
            
            # Calculate DMAs
            dma_10 = hist_data['Close'].rolling(window=10).mean().iloc[-1]
            dma_20 = hist_data['Close'].rolling(window=20).mean().iloc[-1]
            dma_30 = hist_data['Close'].rolling(window=30).mean().iloc[-1]
            
            # Calculate OBV for last 5 days
            obv_values = self._calculate_obv(hist_data, days=5)
            
            # Calculate ADX
            adx_value = self._calculate_adx(hist_data)
            
            # Create TechnicalIndicators object
            indicators = TechnicalIndicators(
                symbol=symbol,
                timestamp=datetime.now(),
                current_price=current_price,
                ema_200=float(ema_200),
                ema_50=float(ema_50),
                dma_10=float(dma_10),
                dma_20=float(dma_20),
                dma_30=float(dma_30),
                obv_last_5_days=obv_values,
                adx=float(adx_value),
                calculation_notes="EMA calculated using standard formula: EMA = (Close - Previous EMA) × (2/(n+1)) + Previous EMA"
            )
            
            logger.info(f"✅ Indicators calculated for {symbol}")
            logger.debug(f"Price: {current_price}, EMA200: {ema_200}, EMA50: {ema_50}, ADX: {adx_value}")
            
            return indicators
            
        except Exception as e:
            logger.error(f"⚠️ Error calculating indicators for {symbol}: {str(e)}")
            return None
    
    def _calculate_obv(self, hist_data: pd.DataFrame, days: int = 5) -> List[int]:
        """
        Calculate On Balance Volume for last N days
        
        Args:
            hist_data: Historical OHLCV DataFrame
            days: Number of days
            
        Returns:
            List of OBV values
        """
        try:
            # Calculate OBV
            price_change = hist_data['Close'].diff()
            volume = hist_data['Volume']
            
            obv = (volume * np.sign(price_change)).fillna(0).cumsum()
            
            # Get last N days
            obv_values = obv.tail(days).tolist()
            return [int(v) for v in obv_values]
            
        except Exception as e:
            logger.error(f"Error calculating OBV: {str(e)}")
            return [0] * days
    
    def _calculate_adx(self, hist_data: pd.DataFrame, period: int = 14) -> float:
        """
        Calculate Average Directional Index (ADX)
        
        Args:
            hist_data: Historical OHLCV DataFrame
            period: ADX period (default 14)
            
        Returns:
            ADX value
        """
        try:
            high = hist_data['High']
            low = hist_data['Low']
            close = hist_data['Close']
            
            # Calculate True Range
            tr1 = high - low
            tr2 = abs(high - close.shift())
            tr3 = abs(low - close.shift())
            tr = pd.concat([tr1, tr2, tr3], axis=1).max(axis=1)
            
            # Calculate Directional Movement
            plus_dm = high.diff()
            minus_dm = -low.diff()
            
            plus_dm[plus_dm < 0] = 0
            minus_dm[minus_dm < 0] = 0
            
            # Smooth the values
            atr = tr.rolling(window=period).mean()
            plus_di = 100 * (plus_dm.rolling(window=period).mean() / atr)
            minus_di = 100 * (minus_dm.rolling(window=period).mean() / atr)
            
            # Calculate DX
            dx = 100 * abs(plus_di - minus_di) / (plus_di + minus_di)
            
            # Calculate ADX
            adx = dx.rolling(window=period).mean()
            
            return float(adx.iloc[-1])
            
        except Exception as e:
            logger.error(f"Error calculating ADX: {str(e)}")
            return 0.0
    
    def fetch_all_data(self, symbol: str) -> Tuple[Optional[pd.DataFrame], Optional[TechnicalIndicators]]:
        """
        Fetch all required data for a stock
        
        Args:
            symbol: Stock symbol
            
        Returns:
            Tuple of (historical_data, indicators)
        """
        logger.info(f"[FETCH] Fetching all data for {symbol}")
        
        # Fetch historical data
        hist_data = self.fetch_stock_data(symbol)
        
        if hist_data is None:
            return None, None
        
        # Calculate indicators
        indicators = self.calculate_indicators(symbol, hist_data)
        
        return hist_data, indicators


if __name__ == "__main__":
    # Test the module
    perceive = PerceiveModule()
    
    # Test with Reliance
    symbol = "Reliance.NS"
    hist_data, indicators = perceive.fetch_all_data(symbol)
    
    if indicators:
        print(f"\n✅ Test successful for {symbol}")
        print(f"Current Price: {indicators.current_price}")
        print(f"EMA 200: {indicators.ema_200}")
        print(f"EMA 50: {indicators.ema_50}")
        print(f"ADX: {indicators.adx}")
    else:
        print(f"❌ Test failed for {symbol}")

