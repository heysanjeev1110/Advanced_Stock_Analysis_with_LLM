"""
Memory Module: Stores and retrieves analysis data
Acts as a cache/memory system for the analysis pipeline
"""
import json
import os
from datetime import datetime
from typing import Dict, List, Optional, Any
import logging
from models import TechnicalIndicators, AnalysisResult, FinalSummary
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


class MemoryModule:
    """Module responsible for storing and retrieving analysis data"""
    
    def __init__(self, storage_dir: str = "data"):
        self.storage_dir = storage_dir
        self.ensure_directory_exists()
        logger.info(f"MemoryModule initialized with storage_dir={storage_dir}")
    
    def ensure_directory_exists(self):
        """Create storage directory if it doesn't exist"""
        if not os.path.exists(self.storage_dir):
            os.makedirs(self.storage_dir)
            logger.info(f"Created storage directory: {self.storage_dir}")
    
    def store_indicators(self, symbol: str, indicators: TechnicalIndicators):
        """
        Store technical indicators for a stock
        
        Args:
            symbol: Stock symbol
            indicators: TechnicalIndicators object
        """
        try:
            logger.info(f"[MEMORY] Storing indicators for {symbol}")
            
            filename = f"{self.storage_dir}/{symbol}_indicators.json"
            
            with open(filename, 'w') as f:
                json.dump(indicators.dict(), f, indent=2, default=str)
            
            logger.info(f"✅ Indicators stored for {symbol}")
            
        except Exception as e:
            logger.error(f"⚠️ Error storing indicators for {symbol}: {str(e)}")
    
    def retrieve_indicators(self, symbol: str) -> Optional[TechnicalIndicators]:
        """
        Retrieve stored technical indicators
        
        Args:
            symbol: Stock symbol
            
        Returns:
            TechnicalIndicators object or None if not found
        """
        try:
            filename = f"{self.storage_dir}/{symbol}_indicators.json"
            
            if not os.path.exists(filename):
                logger.warning(f"No stored indicators found for {symbol}")
                return None
            
            with open(filename, 'r') as f:
                data = json.load(f)
            
            logger.info(f"✅ Retrieved indicators for {symbol}")
            return TechnicalIndicators(**data)
            
        except Exception as e:
            logger.error(f"⚠️ Error retrieving indicators for {symbol}: {str(e)}")
            return None
    
    def store_analysis_result(self, result: AnalysisResult):
        """
        Store individual analysis result
        
        Args:
            result: AnalysisResult object
        """
        try:
            logger.info(f"[MEMORY] Storing analysis result for {result.stock}")
            
            filename = f"{self.storage_dir}/{result.stock}_analysis_{result.analysis_type.replace(' ', '_')}.json"
            
            with open(filename, 'w') as f:
                json.dump(result.dict(), f, indent=2, default=str)
            
            logger.info(f"✅ Analysis result stored for {result.stock}")
            
        except Exception as e:
            logger.error(f"⚠️ Error storing analysis result: {str(e)}")
    
    def store_final_summary(self, symbol: str, summary: FinalSummary):
        """
        Store final analysis summary
        
        Args:
            symbol: Stock symbol
            summary: FinalSummary object
        """
        try:
            logger.info(f"[MEMORY] Storing final summary for {symbol}")
            
            filename = f"{self.storage_dir}/{symbol}_final_summary.json"
            
            with open(filename, 'w') as f:
                json.dump(summary.dict(), f, indent=2, default=str)
            
            logger.info(f"✅ Final summary stored for {symbol}")
            
        except Exception as e:
            logger.error(f"⚠️ Error storing final summary: {str(e)}")
    
    def retrieve_final_summary(self, symbol: str) -> Optional[FinalSummary]:
        """
        Retrieve stored final summary
        
        Args:
            symbol: Stock symbol
            
        Returns:
            FinalSummary object or None if not found
        """
        try:
            filename = f"{self.storage_dir}/{symbol}_final_summary.json"
            
            if not os.path.exists(filename):
                logger.warning(f"No stored summary found for {symbol}")
                return None
            
            with open(filename, 'r') as f:
                data = json.load(f)
            
            logger.info(f"✅ Retrieved final summary for {symbol}")
            return FinalSummary(**data)
            
        except Exception as e:
            logger.error(f"⚠️ Error retrieving final summary: {str(e)}")
            return None
    
    def store_session_data(self, session_id: str, data: Dict[str, Any]):
        """
        Store session-specific data
        
        Args:
            session_id: Unique session identifier
            data: Data dictionary to store
        """
        try:
            logger.info(f"[MEMORY] Storing session data for {session_id}")
            
            filename = f"{self.storage_dir}/session_{session_id}.json"
            
            with open(filename, 'w') as f:
                json.dump(data, f, indent=2, default=str)
            
            logger.info(f"✅ Session data stored for {session_id}")
            
        except Exception as e:
            logger.error(f"⚠️ Error storing session data: {str(e)}")
    
    def retrieve_session_data(self, session_id: str) -> Optional[Dict[str, Any]]:
        """
        Retrieve session-specific data
        
        Args:
            session_id: Unique session identifier
            
        Returns:
            Data dictionary or None if not found
        """
        try:
            filename = f"{self.storage_dir}/session_{session_id}.json"
            
            if not os.path.exists(filename):
                logger.warning(f"No stored session data found for {session_id}")
                return None
            
            with open(filename, 'r') as f:
                data = json.load(f)
            
            logger.info(f"✅ Retrieved session data for {session_id}")
            return data
            
        except Exception as e:
            logger.error(f"⚠️ Error retrieving session data: {str(e)}")
            return None
    
    def clear_cache(self, symbol: Optional[str] = None):
        """
        Clear cached data
        
        Args:
            symbol: Specific stock symbol to clear, or None to clear all
        """
        try:
            if symbol:
                logger.info(f"[MEMORY] Clearing cache for {symbol}")
                pattern = f"{symbol}_"
            else:
                logger.info("[MEMORY] Clearing all cache")
                pattern = ""
            
            count = 0
            for filename in os.listdir(self.storage_dir):
                if filename.endswith('.json') and pattern in filename:
                    filepath = os.path.join(self.storage_dir, filename)
                    os.remove(filepath)
                    count += 1
            
            logger.info(f"✅ Cleared {count} cached files")
            
        except Exception as e:
            logger.error(f"⚠️ Error clearing cache: {str(e)}")
    
    def get_storage_stats(self) -> Dict[str, Any]:
        """
        Get statistics about stored data
        
        Returns:
            Dictionary with storage statistics
        """
        try:
            files = [f for f in os.listdir(self.storage_dir) if f.endswith('.json')]
            
            stats = {
                'total_files': len(files),
                'storage_dir': self.storage_dir,
                'files': files
            }
            
            logger.info(f"Storage stats: {stats}")
            return stats
            
        except Exception as e:
            logger.error(f"⚠️ Error getting storage stats: {str(e)}")
            return {}


if __name__ == "__main__":
    # Test the module
    memory = MemoryModule()
    
    # Get storage stats
    stats = memory.get_storage_stats()
    print(f"\n✅ Storage stats: {stats}")

