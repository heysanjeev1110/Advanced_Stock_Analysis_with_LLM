"""
MCP Server: Model Context Protocol server for Stock Analysis
Provides API endpoints for stock analysis functionality
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Optional
import logging
import yaml
from pydantic import BaseModel
from datetime import datetime

from models import MCPRequest, MCPResponse, AnalysisType
from perceive import PerceiveModule
from memory import MemoryModule
from decide import DecideModule
from act import ActModule

# Load configuration
with open('config.yaml', 'r') as f:
    config = yaml.safe_load(f)

# Setup logging
logging.basicConfig(
    level=getattr(logging, config['logging']['level']),
    format=config['logging']['format']
)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(title="Stock Technical Analysis MCP Server")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize modules
perceive = PerceiveModule()
memory = MemoryModule()
decide = DecideModule()
act = ActModule()


class MCPAnalysisRequest(BaseModel):
    """Request model for MCP analysis"""
    stocks: List[str]
    analysis_types: List[str]
    custom_order: Optional[List[int]] = None


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Stock Technical Analysis MCP Server",
        "version": "1.0.0",
        "endpoints": [
            "/analyze",
            "/health",
            "/docs"
        ]
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat()
    }


@app.post("/analyze", response_model=MCPResponse)
async def analyze_stocks(request: MCPAnalysisRequest):
    """
    Analyze stocks using specified analysis types
    
    Args:
        request: MCPAnalysisRequest with stocks and analysis types
        
    Returns:
        MCPResponse with analysis results
    """
    try:
        logger.info(f"MCP Request received: {request.stocks}")
        
        summaries = []
        
        for stock in request.stocks:
            # Fetch data
            hist_data, indicators = perceive.fetch_all_data(stock)
            
            if indicators is None:
                logger.warning(f"No data for {stock}")
                continue
            
            # Store indicators
            memory.store_indicators(stock, indicators)
            
            # Perform analyses
            results = []
            
            for analysis_type_str in request.analysis_types:
                # Convert string to AnalysisType enum
                analysis_type = None
                for at in AnalysisType:
                    if at.value == analysis_type_str:
                        analysis_type = at
                        break
                
                if analysis_type is None:
                    logger.warning(f"Unknown analysis type: {analysis_type_str}")
                    continue
                
                # Perform analysis
                result = perform_analysis(stock, analysis_type, indicators)
                
                if result:
                    results.append(result)
                    memory.store_analysis_result(result)
            
            # Create summary
            summary = decide.create_final_summary(stock, results)
            summaries.append(summary)
            
            # Store summary
            memory.store_final_summary(stock, summary)
        
        # Send email
        email_sent = act.send_analysis_email(summaries)
        
        # Prepare response
        response_data = {
            "summaries": [s.dict() for s in summaries],
            "email_sent": email_sent,
            "timestamp": datetime.now().isoformat()
        }
        
        return MCPResponse(
            success=True,
            message=f"Analysis complete for {len(summaries)} stocks",
            data=response_data,
            timestamp=datetime.now()
        )
        
    except Exception as e:
        logger.error(f"Error in MCP analyze endpoint: {str(e)}")
        return MCPResponse(
            success=False,
            message=f"Error: {str(e)}",
            data=None,
            timestamp=datetime.now()
        )


def perform_analysis(stock: str, analysis_type: AnalysisType, indicators) -> any:
    """Perform specific analysis type"""
    
    try:
        if analysis_type == AnalysisType.EMA_200:
            return decide.analyze_200_ema(indicators)
        
        elif analysis_type == AnalysisType.EMA_50:
            return decide.analyze_50_ema(indicators)
        
        elif analysis_type == AnalysisType.COMPARE_DMA:
            return decide.analyze_compare_dma(indicators)
        
        elif analysis_type == AnalysisType.VOLUME_INCREASE:
            return decide.analyze_volume_increase(indicators)
        
        elif analysis_type == AnalysisType.OPTION_CHAIN:
            option_data = perceive.fetch_option_chain(stock)
            return decide.analyze_option_chain(stock, option_data)
        
        elif analysis_type == AnalysisType.TREND_ADX:
            return decide.analyze_trend_adx(indicators)
        
        elif analysis_type == AnalysisType.SENTIMENT:
            return decide.analyze_sentiment(stock)
        
        else:
            logger.warning(f"Unknown analysis type: {analysis_type}")
            return None
            
    except Exception as e:
        logger.error(f"Error performing {analysis_type.value} for {stock}: {str(e)}")
        return None


@app.get("/indicators/{symbol}")
async def get_indicators(symbol: str):
    """
    Get technical indicators for a specific stock
    
    Args:
        symbol: Stock symbol
        
    Returns:
        Technical indicators
    """
    try:
        indicators = memory.retrieve_indicators(symbol)
        
        if indicators is None:
            raise HTTPException(status_code=404, detail=f"No indicators found for {symbol}")
        
        return {
            "success": True,
            "data": indicators.dict(),
            "timestamp": datetime.now().isoformat()
        }
        
    except Exception as e:
        logger.error(f"Error getting indicators for {symbol}: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/summary/{symbol}")
async def get_summary(symbol: str):
    """
    Get final summary for a specific stock
    
    Args:
        symbol: Stock symbol
        
    Returns:
        Final summary
    """
    try:
        summary = memory.retrieve_final_summary(symbol)
        
        if summary is None:
            raise HTTPException(status_code=404, detail=f"No summary found for {symbol}")
        
        return {
            "success": True,
            "data": summary.dict(),
            "timestamp": datetime.now().isoformat()
        }
        
    except Exception as e:
        logger.error(f"Error getting summary for {symbol}: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    
    mcp_config = config['mcp']
    uvicorn.run(
        app,
        host=mcp_config['host'],
        port=mcp_config['port']
    )

