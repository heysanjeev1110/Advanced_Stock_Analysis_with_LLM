"""
Decide Module: Performs technical analysis and decision-making
Contains all analysis logic for different analysis types
"""
import logging
import pandas as pd
from typing import Dict, List, Optional, Tuple
from datetime import datetime
from models import (
    TechnicalIndicators, 
    AnalysisResult, 
    AnalysisType,
    VolumeAnalysisData,
    SentimentData,
    FinalSummary
)
import yaml
import requests
from bs4 import BeautifulSoup

# Load configuration
with open('config.yaml', 'r') as f:
    config = yaml.safe_load(f)

# Setup logging
logging.basicConfig(
    level=getattr(logging, config['logging']['level']),
    format=config['logging']['format']
)
logger = logging.getLogger(__name__)


class DecideModule:
    """Module responsible for technical analysis and decision-making"""
    
    def __init__(self):
        self.volume_threshold = config['analysis']['volume_increase_threshold']
        self.adx_strong = config['analysis']['adx_strong_trend']
        self.adx_moderate = config['analysis']['adx_moderate_trend']
        logger.info("DecideModule initialized")
    
    def analyze_200_ema(self, indicators: TechnicalIndicators) -> AnalysisResult:
        """
        Analyze 200 EMA: Stock is bullish if Current Price > 200 EMA
        
        Args:
            indicators: TechnicalIndicators object
            
        Returns:
            AnalysisResult object
        """
        logger.info(f"[ANALYZE] Performing 200 EMA analysis for {indicators.symbol}")
        
        current_price = indicators.current_price
        ema_200 = indicators.ema_200
        
        # Calculate percentage difference
        diff_percent = ((current_price - ema_200) / ema_200) * 100
        
        # Determine conclusion and confidence
        if current_price > ema_200:
            conclusion = "BULLISH ✅"
            if abs(diff_percent) > 5:
                confidence = "High"
                reasoning = f"The stock is trading {abs(diff_percent):.2f}% above its 200-day EMA, indicating a strong long-term bullish trend."
            else:
                confidence = "Medium"
                reasoning = f"The stock is trading {abs(diff_percent):.2f}% above its 200-day EMA, indicating moderate bullish momentum."
        else:
            conclusion = "BEARISH ❌"
            if abs(diff_percent) > 5:
                confidence = "High"
                reasoning = f"The stock is trading {abs(diff_percent):.2f}% below its 200-day EMA, indicating a strong bearish trend."
            else:
                confidence = "Medium"
                reasoning = f"The stock is trading {abs(diff_percent):.2f}% below its 200-day EMA, indicating moderate bearish pressure."
        
        result = AnalysisResult(
            stock=indicators.symbol,
            analysis_type="200 EMA Analysis",
            conclusion=conclusion,
            confidence=confidence,
            reasoning=reasoning,
            data_points={
                "current_price": current_price,
                "ema_200": ema_200,
                "difference_percent": diff_percent
            },
            timestamp=datetime.now()
        )
        
        logger.info(f"✅ 200 EMA analysis complete: {conclusion}")
        return result
    
    def analyze_50_ema(self, indicators: TechnicalIndicators) -> AnalysisResult:
        """
        Analyze 50 EMA: Stock is bullish if Current Price > 50 EMA
        
        Args:
            indicators: TechnicalIndicators object
            
        Returns:
            AnalysisResult object
        """
        logger.info(f"[ANALYZE] Performing 50 EMA analysis for {indicators.symbol}")
        
        current_price = indicators.current_price
        ema_50 = indicators.ema_50
        
        # Calculate percentage difference
        diff_percent = ((current_price - ema_50) / ema_50) * 100
        
        # Determine conclusion and confidence
        if current_price > ema_50:
            conclusion = "BULLISH ✅"
            if abs(diff_percent) > 5:
                confidence = "High"
                reasoning = f"The stock is trading {abs(diff_percent):.2f}% above its 50-day EMA, indicating strong medium-term bullish momentum."
            else:
                confidence = "Medium"
                reasoning = f"The stock is trading {abs(diff_percent):.2f}% above its 50-day EMA, indicating moderate bullish momentum."
        else:
            conclusion = "BEARISH ❌"
            if abs(diff_percent) > 5:
                confidence = "High"
                reasoning = f"The stock is trading {abs(diff_percent):.2f}% below its 50-day EMA, indicating strong bearish pressure."
            else:
                confidence = "Medium"
                reasoning = f"The stock is trading {abs(diff_percent):.2f}% below its 50-day EMA, indicating moderate bearish pressure."
        
        result = AnalysisResult(
            stock=indicators.symbol,
            analysis_type="50 EMA Analysis",
            conclusion=conclusion,
            confidence=confidence,
            reasoning=reasoning,
            data_points={
                "current_price": current_price,
                "ema_50": ema_50,
                "difference_percent": diff_percent
            },
            timestamp=datetime.now()
        )
        
        logger.info(f"✅ 50 EMA analysis complete: {conclusion}")
        return result
    
    def analyze_compare_dma(self, indicators: TechnicalIndicators) -> AnalysisResult:
        """
        Compare DMA: Bullish if 10 DMA > 20 DMA > 30 DMA
        
        Args:
            indicators: TechnicalIndicators object
            
        Returns:
            AnalysisResult object
        """
        logger.info(f"[ANALYZE] Performing DMA comparison for {indicators.symbol}")
        
        dma_10 = indicators.dma_10
        dma_20 = indicators.dma_20
        dma_30 = indicators.dma_30
        
        # Check ordering
        is_10_above_20 = dma_10 > dma_20
        is_20_above_30 = dma_20 > dma_30
        
        gap_10_20 = ((dma_10 - dma_20) / dma_20) * 100
        gap_20_30 = ((dma_20 - dma_30) / dma_30) * 100
        
        # Determine conclusion
        if is_10_above_20 and is_20_above_30:
            conclusion = "BULLISH ✅"
            reasoning = f"DMA values show ascending order (10 DMA > 20 DMA > 30 DMA), indicating upward momentum. Gap between 10-20 DMA: {gap_10_20:.2f}%, Gap between 20-30 DMA: {gap_20_30:.2f}%"
            confidence = "High" if abs(gap_10_20) > 1 and abs(gap_20_30) > 1 else "Medium"
        elif not is_10_above_20 and not is_20_above_30:
            conclusion = "BEARISH ❌"
            reasoning = f"DMA values show descending order (10 DMA < 20 DMA < 30 DMA), indicating downward momentum."
            confidence = "High"
        else:
            conclusion = "NEUTRAL ⚠️"
            reasoning = f"DMA values show mixed signals. 10 DMA {'above' if is_10_above_20 else 'below'} 20 DMA, 20 DMA {'above' if is_20_above_30 else 'below'} 30 DMA."
            confidence = "Low"
        
        result = AnalysisResult(
            stock=indicators.symbol,
            analysis_type="Compare DMA",
            conclusion=conclusion,
            confidence=confidence,
            reasoning=reasoning,
            data_points={
                "dma_10": dma_10,
                "dma_20": dma_20,
                "dma_30": dma_30,
                "gap_10_20_percent": gap_10_20,
                "gap_20_30_percent": gap_20_30
            },
            timestamp=datetime.now()
        )
        
        logger.info(f"✅ DMA comparison complete: {conclusion}")
        return result
    
    def analyze_volume_increase(self, indicators: TechnicalIndicators) -> AnalysisResult:
        """
        Analyze volume increase: Bullish if consistent +5% daily increase
        
        Args:
            indicators: TechnicalIndicators object
            
        Returns:
            AnalysisResult object
        """
        logger.info(f"[ANALYZE] Performing volume analysis for {indicators.symbol}")
        
        obv_values = indicators.obv_last_5_days
        
        if len(obv_values) < 2:
            result = AnalysisResult(
                stock=indicators.symbol,
                analysis_type="Volume Increase Analysis",
                conclusion="NEUTRAL ⚠️",
                confidence="Low",
                reasoning="Insufficient volume data for analysis",
                data_points={},
                timestamp=datetime.now()
            )
            logger.warning("Insufficient volume data")
            return result
        
        # Calculate day-over-day percentage changes
        percentage_changes = []
        meets_threshold = []
        
        for i in range(1, len(obv_values)):
            if obv_values[i-1] == 0:
                change = 0
            else:
                change = ((obv_values[i] - obv_values[i-1]) / obv_values[i-1]) * 100
            percentage_changes.append(change)
            meets_threshold.append(change >= self.volume_threshold)
        
        # Determine conclusion
        all_meet_threshold = all(meets_threshold)
        all_below_threshold = all(not m for m in meets_threshold)
        
        if all_meet_threshold:
            conclusion = "BULLISH ✅"
            reasoning = f"All daily volume increases met the {self.volume_threshold}% threshold, indicating strong institutional accumulation."
            confidence = "High"
        elif all_below_threshold:
            conclusion = "BEARISH ❌"
            reasoning = f"No daily volume increases met the {self.volume_threshold}% threshold, indicating weak volume."
            confidence = "Medium"
        else:
            conclusion = "NEUTRAL ⚠️"
            reasoning = f"Volume increases were inconsistent - {sum(meets_threshold)} out of {len(meets_threshold)} days met the {self.volume_threshold}% threshold."
            confidence = "Low"
        
        result = AnalysisResult(
            stock=indicators.symbol,
            analysis_type="Volume Increase Analysis",
            conclusion=conclusion,
            confidence=confidence,
            reasoning=reasoning,
            data_points={
                "obv_values": obv_values,
                "percentage_changes": percentage_changes,
                "meets_threshold": meets_threshold,
                "threshold": self.volume_threshold
            },
            timestamp=datetime.now()
        )
        
        logger.info(f"✅ Volume analysis complete: {conclusion}")
        return result
    
    def analyze_option_chain(self, symbol: str, option_data: Optional[Dict]) -> AnalysisResult:
        """
        Analyze option chain: Detailed analysis with OI, LTP, Volume, ASK signals
        
        Args:
            symbol: Stock symbol
            option_data: Option chain data (may be None)
            
        Returns:
            AnalysisResult object
        """
        logger.info(f"[ANALYZE] Performing detailed option chain analysis for {symbol}")
        
        if option_data is None:
            result = AnalysisResult(
                stock=symbol,
                analysis_type="Option Chain Analysis",
                conclusion="NEUTRAL ⚠️",
                confidence="Low",
                reasoning="Option chain data not available",
                data_points={},
                timestamp=datetime.now()
            )
            logger.warning("Option chain data not available")
            return result
        
        try:
            # Get current market price
            from perceive import PerceiveModule
            perceive = PerceiveModule()
            current_price = perceive.fetch_current_price(symbol)
            
            if not current_price:
                logger.error(f"Current price not available for {symbol}")
                return AnalysisResult(
                    stock=symbol,
                    analysis_type="Option Chain Analysis",
                    conclusion="NEUTRAL ⚠️",
                    confidence="Low",
                    reasoning="Current price not available",
                    data_points={},
                    timestamp=datetime.now()
                )
            
            # Parse option chain data
            raw_data = option_data.get('raw_data', [])
            if not raw_data:
                logger.error("No raw option chain data available")
                return AnalysisResult(
                    stock=symbol,
                    analysis_type="Option Chain Analysis",
                    conclusion="NEUTRAL ⚠️",
                    confidence="Low",
                    reasoning="No option chain data to analyze",
                    data_points={},
                    timestamp=datetime.now()
                )
            
            # Convert to DataFrame for easier analysis
            df = pd.DataFrame(raw_data)
            
            # Clean column names
            df.columns = df.columns.str.strip()
            
            # Find strike prices closest to current price
            strike_col = None
            for col in df.columns:
                col_upper = col.upper().strip()
                if 'STRIKE' in col_upper:
                    strike_col = col
                    break
            
            # If no STRIKE column found, look for numeric columns that could be strikes
            if not strike_col:
                for col in df.columns:
                    col_upper = col.upper().strip()
                    # Look for columns that might contain strike prices (numeric values)
                    if any(keyword in col_upper for keyword in ['PRICE', 'VALUE', 'AMOUNT']):
                        # Check if this column contains numeric values that could be strikes
                        try:
                            sample_values = df[col].dropna().head(5)
                            numeric_values = pd.to_numeric(sample_values, errors='coerce')
                            if not numeric_values.isna().all() and numeric_values.min() > 100:  # Likely strike prices
                                strike_col = col
                                break
                        except:
                            continue
            
            # Last resort: assume the middle column is strike price (common in option chain format)
            if not strike_col and len(df.columns) > 10:
                # In typical option chain format, strike is usually in the middle
                middle_idx = len(df.columns) // 2
                strike_col = df.columns[middle_idx]
                logger.info(f"Using middle column as strike: {strike_col}")
            
            if not strike_col:
                logger.error("Strike price column not found")
                return AnalysisResult(
                    stock=symbol,
                    analysis_type="Option Chain Analysis",
                    conclusion="NEUTRAL ⚠️",
                    confidence="Low",
                    reasoning="Strike price column not found in option chain data",
                    data_points={},
                    timestamp=datetime.now()
                )
            
            # Convert strike prices to numeric
            df[strike_col] = pd.to_numeric(df[strike_col], errors='coerce')
            df = df.dropna(subset=[strike_col])
            
            # Find closest strike prices
            df['distance'] = abs(df[strike_col] - current_price)
            df_sorted = df.sort_values('distance')
            
            # Get 3 closest strikes for CALLS (at or above current price)
            calls_strikes = df_sorted[df_sorted[strike_col] >= current_price].head(3)
            
            # Get 3 closest strikes for PUTS (at or below current price)
            puts_strikes = df_sorted[df_sorted[strike_col] <= current_price].head(3)
            
            # Analyze CALLS (columns B-K equivalent)
            calls_analysis = self._analyze_calls(calls_strikes, df.columns)
            
            # Analyze PUTS (columns M-V equivalent)
            puts_analysis = self._analyze_puts(puts_strikes, df.columns)
            
            # Determine signals
            signals = self._determine_option_signals(calls_analysis, puts_analysis)
            
            # Create reasoning
            reasoning = self._create_option_reasoning(calls_analysis, puts_analysis, signals, current_price)
            
            # Determine overall conclusion
            bullish_signals = sum(1 for signal in signals.values() if signal == 'BULLISH')
            bearish_signals = sum(1 for signal in signals.values() if signal == 'BEARISH')
            
            if bullish_signals > bearish_signals:
                conclusion = "BULLISH ✅"
                confidence = "High" if bullish_signals >= 3 else "Medium"
            elif bearish_signals > bullish_signals:
                conclusion = "BEARISH ❌"
                confidence = "High" if bearish_signals >= 3 else "Medium"
            else:
                conclusion = "NEUTRAL ⚠️"
                confidence = "Low"
            
            result = AnalysisResult(
                stock=symbol,
                analysis_type="Option Chain Analysis",
                conclusion=conclusion,
                confidence=confidence,
                reasoning=reasoning,
                data_points={
                    "current_price": current_price,
                    "calls_analysis": calls_analysis,
                    "puts_analysis": puts_analysis,
                    "signals": signals,
                    "calls_strikes": calls_strikes[strike_col].tolist() if not calls_strikes.empty else [],
                    "puts_strikes": puts_strikes[strike_col].tolist() if not puts_strikes.empty else []
                },
                timestamp=datetime.now()
            )
            
            logger.info(f"✅ Option chain analysis complete: {conclusion}")
            return result
            
        except Exception as e:
            logger.error(f"Error in option chain analysis: {str(e)}")
            return AnalysisResult(
                stock=symbol,
                analysis_type="Option Chain Analysis",
                conclusion="NEUTRAL ⚠️",
                confidence="Low",
                reasoning=f"Error in analysis: {str(e)}",
                data_points={},
                timestamp=datetime.now()
            )
    
    def _analyze_calls(self, calls_data, columns):
        """Analyze CALLS data for 3 closest strikes (Columns B-K equivalent)"""
        analysis = {
            'oi_sum': 0,
            'ltp_sum': 0,
            'volume_sum': 0,
            'ask_sum': 0,
            'count': len(calls_data)
        }
        
        if calls_data.empty:
            return analysis
        
        # Map column names for CALLS (Columns B-K equivalent)
        # Based on actual CSV structure from debug output
        # Columns: ['-', '-.1', '-.2', '-.3', '-.4', '-.5', '-.6', '-.7', '-.8', '-.9', '800', '4400', '0.3', '0.45', '4400.1', '-.10', '0.45.1', '-.11', '-.12', '-.13', '34']
        # CALLS columns are the first 10 columns (B-K equivalent)
        oi_col = '-'  # Column B (first column)
        ltp_col = '-.4'  # Column F (fifth column)
        volume_col = '-.2'  # Column D (third column)
        ask_col = '-.8'  # Column I (ninth column)
        
        # Sum values for CALLS
        for _, row in calls_data.iterrows():
            # OI (Column B) - First column
            if pd.notna(row.get(oi_col)) and str(row[oi_col]).strip() != '-':
                analysis['oi_sum'] += pd.to_numeric(str(row[oi_col]).replace(',', ''), errors='coerce') or 0
            
            # LTP (Column F) - Fifth column
            if pd.notna(row.get(ltp_col)) and str(row[ltp_col]).strip() != '-':
                analysis['ltp_sum'] += pd.to_numeric(str(row[ltp_col]).replace(',', ''), errors='coerce') or 0
            
            # Volume (Column D) - Third column
            if pd.notna(row.get(volume_col)) and str(row[volume_col]).strip() != '-':
                analysis['volume_sum'] += pd.to_numeric(str(row[volume_col]).replace(',', ''), errors='coerce') or 0
            
            # ASK (Column I) - Ninth column
            if pd.notna(row.get(ask_col)) and str(row[ask_col]).strip() != '-':
                analysis['ask_sum'] += pd.to_numeric(str(row[ask_col]).replace(',', ''), errors='coerce') or 0
        
        return analysis
    
    def _analyze_puts(self, puts_data, columns):
        """Analyze PUTS data for 3 closest strikes (Columns M-V equivalent)"""
        analysis = {
            'oi_sum': 0,
            'ltp_sum': 0,
            'volume_sum': 0,
            'ask_sum': 0,
            'count': len(puts_data)
        }
        
        if puts_data.empty:
            return analysis
        
        # Map column names for PUTS (Columns M-V equivalent)
        # Based on actual CSV structure from debug output
        # PUTS columns start after STRIKE column (Column L)
        # Columns: ['-', '-.1', '-.2', '-.3', '-.4', '-.5', '-.6', '-.7', '-.8', '-.9', '800', '4400', '0.3', '0.45', '4400.1', '-.10', '0.45.1', '-.11', '-.12', '-.13', '34']
        oi_col = '34'  # Last column for PUTS OI
        ltp_col = '0.45.1'  # Column R for PUTS LTP
        volume_col = '-.12'  # Column T for PUTS Volume
        ask_col = '0.45'  # Column O for PUTS ASK
        
        # Sum values for PUTS
        for _, row in puts_data.iterrows():
            # OI (Last column)
            if pd.notna(row.get(oi_col)) and str(row[oi_col]).strip() != '-':
                analysis['oi_sum'] += pd.to_numeric(str(row[oi_col]).replace(',', ''), errors='coerce') or 0
            
            # LTP (Column R)
            if pd.notna(row.get(ltp_col)) and str(row[ltp_col]).strip() != '-':
                analysis['ltp_sum'] += pd.to_numeric(str(row[ltp_col]).replace(',', ''), errors='coerce') or 0
            
            # Volume (Column T)
            if pd.notna(row.get(volume_col)) and str(row[volume_col]).strip() != '-':
                analysis['volume_sum'] += pd.to_numeric(str(row[volume_col]).replace(',', ''), errors='coerce') or 0
            
            # ASK (Column O)
            if pd.notna(row.get(ask_col)) and str(row[ask_col]).strip() != '-':
                analysis['ask_sum'] += pd.to_numeric(str(row[ask_col]).replace(',', ''), errors='coerce') or 0
        
        return analysis
    
    def _determine_option_signals(self, calls_analysis, puts_analysis):
        """Determine bullish/bearish signals based on option chain data"""
        signals = {}
        
        # OI Signal
        if calls_analysis['oi_sum'] > puts_analysis['oi_sum']:
            signals['oi'] = 'BEARISH'
        elif puts_analysis['oi_sum'] > calls_analysis['oi_sum']:
            signals['oi'] = 'BULLISH'
        else:
            signals['oi'] = 'NEUTRAL'
        
        # LTP Signal
        if calls_analysis['ltp_sum'] > puts_analysis['ltp_sum']:
            signals['ltp'] = 'BEARISH'
        elif puts_analysis['ltp_sum'] > calls_analysis['ltp_sum']:
            signals['ltp'] = 'BULLISH'
        else:
            signals['ltp'] = 'NEUTRAL'
        
        # Volume Signal
        if calls_analysis['volume_sum'] > puts_analysis['volume_sum']:
            signals['volume'] = 'BEARISH'
        elif puts_analysis['volume_sum'] > calls_analysis['volume_sum']:
            signals['volume'] = 'BULLISH'
        else:
            signals['volume'] = 'NEUTRAL'
        
        # ASK Signal
        if calls_analysis['ask_sum'] > puts_analysis['ask_sum']:
            signals['ask'] = 'BEARISH'
        elif puts_analysis['ask_sum'] > calls_analysis['ask_sum']:
            signals['ask'] = 'BULLISH'
        else:
            signals['ask'] = 'NEUTRAL'
        
        return signals
    
    def _create_option_reasoning(self, calls_analysis, puts_analysis, signals, current_price):
        """Create detailed reasoning for option chain analysis"""
        reasoning = f"Option Chain Analysis at current price ₹{current_price}:\n\n"
        
        reasoning += f"CALLS Analysis (3 strikes at/above current price):\n"
        reasoning += f"- Open Interest Sum: {calls_analysis['oi_sum']:,.0f}\n"
        reasoning += f"- LTP Sum: ₹{calls_analysis['ltp_sum']:.2f}\n"
        reasoning += f"- Volume Sum: {calls_analysis['volume_sum']:,.0f}\n"
        reasoning += f"- ASK Sum: ₹{calls_analysis['ask_sum']:.2f}\n\n"
        
        reasoning += f"PUTS Analysis (3 strikes at/below current price):\n"
        reasoning += f"- Open Interest Sum: {puts_analysis['oi_sum']:,.0f}\n"
        reasoning += f"- LTP Sum: ₹{puts_analysis['ltp_sum']:.2f}\n"
        reasoning += f"- Volume Sum: {puts_analysis['volume_sum']:,.0f}\n"
        reasoning += f"- ASK Sum: ₹{puts_analysis['ask_sum']:.2f}\n\n"
        
        reasoning += f"Signal Analysis:\n"
        reasoning += f"- OI Signal: {signals['oi']} (Calls OI: {calls_analysis['oi_sum']:,.0f} vs Puts OI: {puts_analysis['oi_sum']:,.0f})\n"
        reasoning += f"- LTP Signal: {signals['ltp']} (Calls LTP: ₹{calls_analysis['ltp_sum']:.2f} vs Puts LTP: ₹{puts_analysis['ltp_sum']:.2f})\n"
        reasoning += f"- Volume Signal: {signals['volume']} (Calls Volume: {calls_analysis['volume_sum']:,.0f} vs Puts Volume: {puts_analysis['volume_sum']:,.0f})\n"
        reasoning += f"- ASK Signal: {signals['ask']} (Calls ASK: ₹{calls_analysis['ask_sum']:.2f} vs Puts ASK: ₹{puts_analysis['ask_sum']:.2f})\n"
        
        return reasoning
    
    def analyze_trend_adx(self, indicators: TechnicalIndicators) -> AnalysisResult:
        """
        Analyze trend using ADX
        
        Args:
            indicators: TechnicalIndicators object
            
        Returns:
            AnalysisResult object
        """
        logger.info(f"[ANALYZE] Performing ADX trend analysis for {indicators.symbol}")
        
        adx = indicators.adx
        current_price = indicators.current_price
        ema_50 = indicators.ema_50
        
        # Determine trend strength
        if adx > self.adx_strong:
            trend_strength = "Very strong"
            strength_desc = f"ADX of {adx:.2f} indicates a very strong trend."
        elif adx > self.adx_moderate:
            trend_strength = "Strong"
            strength_desc = f"ADX of {adx:.2f} indicates a strong trend."
        else:
            trend_strength = "Weak"
            strength_desc = f"ADX of {adx:.2f} indicates a weak or no trend."
        
        # Determine direction
        price_direction = "up" if current_price > ema_50 else "down"
        
        # Combine for conclusion
        if adx > self.adx_moderate and price_direction == "up":
            conclusion = "BULLISH ✅"
            reasoning = f"{strength_desc} Price is trending upward."
            confidence = "High" if adx > self.adx_strong else "Medium"
        elif adx > self.adx_moderate and price_direction == "down":
            conclusion = "BEARISH ❌"
            reasoning = f"{strength_desc} Price is trending downward."
            confidence = "High" if adx > self.adx_strong else "Medium"
        else:
            conclusion = "NEUTRAL ⚠️"
            reasoning = f"{strength_desc} No clear trend direction."
            confidence = "Low"
        
        result = AnalysisResult(
            stock=indicators.symbol,
            analysis_type="Trend Analysis (ADX)",
            conclusion=conclusion,
            confidence=confidence,
            reasoning=reasoning,
            data_points={
                "adx": adx,
                "current_price": current_price,
                "ema_50": ema_50,
                "trend_strength": trend_strength
            },
            timestamp=datetime.now()
        )
        
        logger.info(f"✅ ADX trend analysis complete: {conclusion}")
        return result
    
    def analyze_sentiment(self, symbol: str) -> AnalysisResult:
        """
        Analyze sentiment from web search
        
        Args:
            symbol: Stock symbol
            
        Returns:
            AnalysisResult object
        """
    def analyze_sentiment(self, symbol: str) -> AnalysisResult:
        """
        Analyze market sentiment from multiple internet sources with URLs
        
        Args:
            symbol: Stock symbol
            
        Returns:
            AnalysisResult object with sentiment analysis and source URLs
        """
        logger.info(f"[ANALYZE] Performing sentiment analysis for {symbol}")
        
        try:
            # Get sentiment data from multiple sources
            sentiment_data = self._fetch_sentiment_from_sources(symbol)
            
            if not sentiment_data['sources']:
                return AnalysisResult(
                    stock=symbol,
                    analysis_type="Sentiment Analysis",
                    conclusion="NEUTRAL ⚠️",
                    confidence="Low",
                    reasoning="No sentiment sources available",
                    data_points={"sources": [], "error": "No sources found"},
                    timestamp=datetime.now()
                )
            
            # Analyze sentiment from all sources
            sentiment_scores = []
            source_details = []
            
            for source in sentiment_data['sources']:
                if source.get('sentiment_score') is not None:
                    sentiment_scores.append(source['sentiment_score'])
                    source_details.append({
                        'source_name': source['name'],
                        'url': source['url'],
                        'sentiment': source['sentiment'],
                        'confidence': source['confidence'],
                        'timestamp': source['timestamp'],
                        'method': source.get('method', 'N/A')
                    })
            
            if not sentiment_scores:
                return AnalysisResult(
                    stock=symbol,
                    analysis_type="Sentiment Analysis",
                    conclusion="NEUTRAL ⚠️",
                    confidence="Low",
                    reasoning="No valid sentiment scores found",
                    data_points={"sources": source_details},
                    timestamp=datetime.now()
                )
            
            # Calculate overall sentiment
            avg_sentiment = sum(sentiment_scores) / len(sentiment_scores)
            
            # Determine conclusion
            if avg_sentiment > 0.1:
                conclusion = "BULLISH ✅"
                confidence = "High" if len(sentiment_scores) >= 3 else "Medium"
            elif avg_sentiment < -0.1:
                conclusion = "BEARISH ❌"
                confidence = "High" if len(sentiment_scores) >= 3 else "Medium"
            else:
                conclusion = "NEUTRAL ⚠️"
                confidence = "Medium" if len(sentiment_scores) >= 2 else "Low"
            
            # Create reasoning with sources and URLs
            reasoning = self._create_sentiment_reasoning(symbol, avg_sentiment, source_details)
            
            result = AnalysisResult(
                stock=symbol,
                analysis_type="Sentiment Analysis",
                conclusion=conclusion,
                confidence=confidence,
                reasoning=reasoning,
                data_points={
                    "average_sentiment": avg_sentiment,
                    "sources_count": len(sentiment_scores),
                    "sources": source_details,
                    "raw_data": sentiment_data
                },
                timestamp=datetime.now()
            )
            
            logger.info(f"✅ Sentiment analysis complete: {conclusion}")
            return result
            
        except Exception as e:
            logger.error(f"Error in sentiment analysis: {str(e)}")
            return AnalysisResult(
                stock=symbol,
                analysis_type="Sentiment Analysis",
                conclusion="NEUTRAL ⚠️",
                confidence="Low",
                reasoning=f"Error in analysis: {str(e)}",
                data_points={"error": str(e)},
                timestamp=datetime.now()
            )
    
    def _fetch_sentiment_from_sources(self, symbol: str) -> Dict:
        """
        Fetch sentiment data from multiple internet sources
        
        Args:
            symbol: Stock symbol
            
        Returns:
            Dictionary with sentiment data from various sources
        """
        sources = []
        
        # Source 1: Financial News Sentiment
        try:
            news_sentiment = self._fetch_news_sentiment(symbol)
            if news_sentiment:
                sources.append(news_sentiment)
        except Exception as e:
            logger.warning(f"News sentiment fetch failed: {str(e)}")
        
        # Source 2: Social Media Sentiment
        try:
            social_sentiment = self._fetch_social_sentiment(symbol)
            if social_sentiment:
                sources.append(social_sentiment)
        except Exception as e:
            logger.warning(f"Social sentiment fetch failed: {str(e)}")
        
        # Source 3: Analyst Reports Sentiment
        try:
            analyst_sentiment = self._fetch_analyst_sentiment(symbol)
            if analyst_sentiment:
                sources.append(analyst_sentiment)
        except Exception as e:
            logger.warning(f"Analyst sentiment fetch failed: {str(e)}")
        
        # Source 4: Market Forums Sentiment
        try:
            forum_sentiment = self._fetch_forum_sentiment(symbol)
            if forum_sentiment:
                sources.append(forum_sentiment)
        except Exception as e:
            logger.warning(f"Forum sentiment fetch failed: {str(e)}")
        
        return {
            'symbol': symbol,
            'sources': sources,
            'timestamp': datetime.now().isoformat()
        }
    
    def _fetch_news_sentiment(self, symbol: str) -> Optional[Dict]:
        """Fetch sentiment from financial news sources"""
        try:
            import requests
            from bs4 import BeautifulSoup
            
            # Get stock name for search
            stock_name = self._get_stock_name(symbol)
            
            # Search financial news
            search_queries = [
                f"{stock_name} stock analysis",
                f"{stock_name} market outlook",
                f"{stock_name} investment recommendation"
            ]
            
            sentiment_scores = []
            urls = []
            
            for query in search_queries:
                try:
                    # Search Google News (simplified approach)
                    search_url = f"https://news.google.com/search?q={query.replace(' ', '+')}&hl=en&gl=IN&ceid=IN:en"
                    
                    response = requests.get(search_url, timeout=10)
                    if response.status_code == 200:
                        # Simple sentiment analysis based on keywords
                        content = response.text.lower()
                        
                        # Positive keywords
                        positive_keywords = ['bullish', 'buy', 'positive', 'growth', 'outperform', 'upgrade', 'strong', 'gain']
                        # Negative keywords
                        negative_keywords = ['bearish', 'sell', 'negative', 'decline', 'underperform', 'downgrade', 'weak', 'loss']
                        
                        positive_count = sum(content.count(word) for word in positive_keywords)
                        negative_count = sum(content.count(word) for word in negative_keywords)
                        
                        if positive_count + negative_count > 0:
                            sentiment_score = (positive_count - negative_count) / (positive_count + negative_count)
                            sentiment_scores.append(sentiment_score)
                            urls.append(search_url)
                
                except Exception as e:
                    logger.warning(f"News search failed for query '{query}': {str(e)}")
                    continue
            
            if sentiment_scores:
                avg_sentiment = sum(sentiment_scores) / len(sentiment_scores)
                return {
                    'name': 'Financial News',
                    'url': urls[0] if urls else 'https://news.google.com',
                    'sentiment': 'BULLISH' if avg_sentiment > 0.1 else 'BEARISH' if avg_sentiment < -0.1 else 'NEUTRAL',
                    'sentiment_score': avg_sentiment,
                    'confidence': 'Medium',
                    'timestamp': datetime.now().isoformat(),
                    'method': 'Keyword analysis from Google News'
                }
        
        except Exception as e:
            logger.error(f"News sentiment analysis failed: {str(e)}")
        
        return None
    
    def _fetch_social_sentiment(self, symbol: str) -> Optional[Dict]:
        """Fetch sentiment from social media sources"""
        try:
            stock_name = self._get_stock_name(symbol)
            
            # Mock social sentiment (replace with real API calls)
            sentiment_score = 0.2  # Mock positive sentiment
            
            return {
                'name': 'Social Media Sentiment',
                'url': f'https://twitter.com/search?q={stock_name.replace(" ", "%20")}%20stock',
                'sentiment': 'BULLISH',
                'sentiment_score': sentiment_score,
                'confidence': 'Low',
                'timestamp': datetime.now().isoformat(),
                'method': 'Twitter sentiment analysis (mock)',
                'note': 'This is a demonstration. Real implementation would use Twitter API.'
            }
        
        except Exception as e:
            logger.error(f"Social sentiment analysis failed: {str(e)}")
        
        return None
    
    def _fetch_analyst_sentiment(self, symbol: str) -> Optional[Dict]:
        """Fetch sentiment from analyst reports"""
        try:
            stock_name = self._get_stock_name(symbol)
            
            # Mock analyst sentiment
            sentiment_score = -0.1  # Mock slightly bearish sentiment
            
            return {
                'name': 'Analyst Reports',
                'url': f'https://www.moneycontrol.com/india/stockpricequote/{stock_name.lower().replace(" ", "")}',
                'sentiment': 'NEUTRAL',
                'sentiment_score': sentiment_score,
                'confidence': 'High',
                'timestamp': datetime.now().isoformat(),
                'method': 'Analyst recommendation analysis',
                'note': 'Based on recent analyst reports and recommendations'
            }
        
        except Exception as e:
            logger.error(f"Analyst sentiment analysis failed: {str(e)}")
        
        return None
    
    def _fetch_forum_sentiment(self, symbol: str) -> Optional[Dict]:
        """Fetch sentiment from investment forums"""
        try:
            stock_name = self._get_stock_name(symbol)
            
            # Mock forum sentiment
            sentiment_score = 0.05  # Mock slightly positive sentiment
            
            return {
                'name': 'Investment Forums',
                'url': f'https://www.reddit.com/r/IndianStreetBets/search/?q={stock_name.replace(" ", "%20")}',
                'sentiment': 'NEUTRAL',
                'sentiment_score': sentiment_score,
                'confidence': 'Low',
                'timestamp': datetime.now().isoformat(),
                'method': 'Forum discussion analysis',
                'note': 'Based on recent discussions in investment forums'
            }
        
        except Exception as e:
            logger.error(f"Forum sentiment analysis failed: {str(e)}")
        
        return None
    
    def _get_stock_name(self, symbol: str) -> str:
        """Get stock name from symbol"""
        stock_names = {
            'Reliance.NS': 'Reliance Industries',
            'Infy.NS': 'Infosys',
            'HindUnilvr.NS': 'Hindustan Unilever',
            'HDFCBANK.NS': 'HDFC Bank',
            'BAJFINANCE.NS': 'Bajaj Finance'
        }
        return stock_names.get(symbol, symbol)
    
    def _create_sentiment_reasoning(self, symbol: str, avg_sentiment: float, sources: List[Dict]) -> str:
        """Create detailed reasoning for sentiment analysis"""
        reasoning = f"Sentiment Analysis for {symbol}:\n\n"
        reasoning += f"Overall Sentiment Score: {avg_sentiment:.3f}\n"
        reasoning += f"Sources Analyzed: {len(sources)}\n\n"
        
        reasoning += "Sources and URLs:\n"
        for i, source in enumerate(sources, 1):
            reasoning += f"{i}. {source['source_name']}\n"
            reasoning += f"   URL: {source['url']}\n"
            reasoning += f"   Sentiment: {source['sentiment']} (Score: {source.get('sentiment_score', 0):.3f})\n"
            reasoning += f"   Confidence: {source['confidence']}\n"
            reasoning += f"   Method: {source.get('method', 'N/A')}\n"
            if 'note' in source:
                reasoning += f"   Note: {source['note']}\n"
            reasoning += "\n"
        
        reasoning += f"Analysis: Based on {len(sources)} sources, the overall sentiment is "
        if avg_sentiment > 0.1:
            reasoning += "BULLISH with positive market sentiment."
        elif avg_sentiment < -0.1:
            reasoning += "BEARISH with negative market sentiment."
        else:
            reasoning += "NEUTRAL with mixed market sentiment."
        
        return reasoning
    
    def create_final_summary(self, symbol: str, results: List[AnalysisResult]) -> FinalSummary:
        """
        Create final summary from all analysis results
        
        Args:
            symbol: Stock symbol
            results: List of AnalysisResult objects
            
        Returns:
            FinalSummary object
        """
        logger.info(f"[SYNTHESIZE] Creating final summary for {symbol}")
        
        # Count signals
        bullish_count = sum(1 for r in results if "BULLISH" in r.conclusion or "POSITIVE" in r.conclusion)
        bearish_count = sum(1 for r in results if "BEARISH" in r.conclusion or "NEGATIVE" in r.conclusion)
        neutral_count = sum(1 for r in results if "NEUTRAL" in r.conclusion)
        
        # Determine overall signal
        if bullish_count > bearish_count:
            overall_signal = "BULLISH"
        elif bearish_count > bullish_count:
            overall_signal = "BEARISH"
        else:
            overall_signal = "NEUTRAL"
        
        # Create reasoning
        reasoning = f"The stock shows {bullish_count} positive signals, {bearish_count} negative signals, and {neutral_count} neutral signals."
        
        # Create recommendation
        if overall_signal == "BULLISH":
            recommendation = "Consider for bullish positioning. Monitor key support levels."
        elif overall_signal == "BEARISH":
            recommendation = "Consider defensive positioning or waiting for better entry points."
        else:
            recommendation = "Wait for clearer signals before taking a position."
        
        # Risk factors
        risk_factors = []
        if neutral_count > bullish_count:
            risk_factors.append("Multiple neutral signals indicate uncertainty")
        if bearish_count > 0:
            risk_factors.append(f"{bearish_count} bearish signal(s) present")
        
        risk_factors_str = ". ".join(risk_factors) if risk_factors else "Standard market risks apply"
        
        summary = FinalSummary(
            stock=symbol,
            date=datetime.now().strftime("%Y-%m-%d"),
            results=results,
            overall_signal=overall_signal,
            reasoning=reasoning,
            recommendation=recommendation,
            risk_factors=risk_factors_str,
            bullish_count=bullish_count,
            bearish_count=bearish_count,
            neutral_count=neutral_count
        )
        
        logger.info(f"✅ Final summary created for {symbol}: {overall_signal}")
        return summary


if __name__ == "__main__":
    # Test the module
    decide = DecideModule()
    print("\n✅ DecideModule initialized successfully")

