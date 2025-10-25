"""
Pydantic models for input validation and data structures
"""
from pydantic import BaseModel, Field, validator
from typing import List, Optional, Dict, Any
from enum import Enum
from datetime import datetime


class AnalysisType(str, Enum):
    """Available analysis types"""
    EMA_200 = "200 EMA Analysis"
    EMA_50 = "50 EMA Analysis"
    COMPARE_DMA = "Compare DMA"
    VOLUME_INCREASE = "Volume Increase Analysis"
    OPTION_CHAIN = "Option Chain Analysis"
    TREND_ADX = "Trend Analysis (ADX)"
    SENTIMENT = "Sentiment Analysis"


class AnalysisRequest(BaseModel):
    """Request model for stock analysis"""
    stocks: List[str] = Field(
        default_factory=lambda: ["Reliance.NS", "Infy.NS", "HindUnilvr.NS", "HDFCBANK.NS", "BAJFINANCE.NS"],
        description="List of stock symbols to analyze"
    )
    analysis_types: List[AnalysisType] = Field(
        default_factory=lambda: list(AnalysisType),
        description="Types of analysis to perform"
    )
    analysis_order: Optional[List[int]] = Field(
        default=None,
        description="Custom order for analysis (by index)"
    )
    
    @validator('stocks')
    def validate_stocks(cls, v):
        if not v:
            raise ValueError("At least one stock must be specified")
        return v
    
    @validator('analysis_types')
    def validate_analysis_types(cls, v):
        if not v:
            raise ValueError("At least one analysis type must be specified")
        return v


class StockData(BaseModel):
    """Model for stock OHLCV data"""
    symbol: str
    timestamp: datetime
    open: float
    high: float
    low: float
    close: float
    volume: int
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }


class TechnicalIndicators(BaseModel):
    """Model for calculated technical indicators"""
    symbol: str
    timestamp: datetime
    current_price: float
    ema_200: float
    ema_50: float
    dma_10: float
    dma_20: float
    dma_30: float
    obv_last_5_days: List[int]
    adx: float
    calculation_notes: str
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }


class AnalysisResult(BaseModel):
    """Model for individual analysis result"""
    stock: str
    analysis_type: str
    conclusion: str  # BULLISH / BEARISH / NEUTRAL
    confidence: str  # High / Medium / Low
    reasoning: str
    data_points: Dict[str, Any]
    timestamp: datetime
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }


class VolumeAnalysisData(BaseModel):
    """Model for volume analysis data"""
    days: List[str]
    volumes: List[int]
    percentage_changes: List[float]
    meets_threshold: List[bool]


class SentimentData(BaseModel):
    """Model for sentiment analysis data"""
    positive_count: int
    negative_count: int
    neutral_count: int
    key_themes: List[str]
    conclusion: str
    confidence: str


class FinalSummary(BaseModel):
    """Model for final analysis summary"""
    stock: str
    date: str
    results: List[AnalysisResult]
    overall_signal: str
    reasoning: str
    recommendation: str
    risk_factors: str
    bullish_count: int
    bearish_count: int
    neutral_count: int


class EmailContent(BaseModel):
    """Model for email content"""
    subject: str
    body: str
    recipient: str


class MCPRequest(BaseModel):
    """Model for MCP server requests"""
    stocks: List[str]
    analysis_types: List[str]
    custom_order: Optional[List[int]] = None


class MCPResponse(BaseModel):
    """Model for MCP server responses"""
    success: bool
    message: str
    data: Optional[Dict[str, Any]] = None
    timestamp: datetime
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }

