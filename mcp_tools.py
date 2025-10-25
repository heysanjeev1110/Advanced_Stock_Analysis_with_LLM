"""
MCP Tools: Utility functions for Model Context Protocol integration
"""
from typing import Dict, List, Any
import json
import requests
from models import MCPRequest, MCPResponse


class MCPTools:
    """Utility class for MCP operations"""
    
    def __init__(self, base_url: str = "http://localhost:8000"):
        self.base_url = base_url
    
    def analyze_stocks(
        self, 
        stocks: List[str], 
        analysis_types: List[str],
        custom_order: List[int] = None
    ) -> Dict[str, Any]:
        """
        Analyze stocks using MCP server
        
        Args:
            stocks: List of stock symbols
            analysis_types: List of analysis type names
            custom_order: Optional custom order for analyses
            
        Returns:
            Dictionary with analysis results
        """
        request_data = {
            "stocks": stocks,
            "analysis_types": analysis_types,
            "custom_order": custom_order
        }
        
        try:
            response = requests.post(
                f"{self.base_url}/analyze",
                json=request_data
            )
            response.raise_for_status()
            return response.json()
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
    
    def get_indicators(self, symbol: str) -> Dict[str, Any]:
        """
        Get technical indicators for a stock
        
        Args:
            symbol: Stock symbol
            
        Returns:
            Dictionary with indicators
        """
        try:
            response = requests.get(f"{self.base_url}/indicators/{symbol}")
            response.raise_for_status()
            return response.json()
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
    
    def get_summary(self, symbol: str) -> Dict[str, Any]:
        """
        Get analysis summary for a stock
        
        Args:
            symbol: Stock symbol
            
        Returns:
            Dictionary with summary
        """
        try:
            response = requests.get(f"{self.base_url}/summary/{symbol}")
            response.raise_for_status()
            return response.json()
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
    
    def health_check(self) -> Dict[str, Any]:
        """
        Check server health
        
        Returns:
            Dictionary with health status
        """
        try:
            response = requests.get(f"{self.base_url}/health")
            response.raise_for_status()
            return response.json()
        except Exception as e:
            return {
                "status": "unhealthy",
                "error": str(e)
            }


if __name__ == "__main__":
    # Test MCP tools
    tools = MCPTools()
    
    print("Testing MCP Tools...")
    
    # Health check
    health = tools.health_check()
    print(f"Health Status: {health}")
    
    # Get indicators
    indicators = tools.get_indicators("Reliance.NS")
    print(f"Indicators: {indicators}")

