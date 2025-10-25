"""
Enhanced Logging Module for Stock Analysis
Provides comprehensive trace logging with action tracking and error identification
"""
import logging
import logging.handlers
import os
import time
import functools
import traceback
from datetime import datetime
from typing import Any, Callable, Optional
import yaml

class TraceLogger:
    """Enhanced logger with trace capabilities"""
    
    def __init__(self, name: str, config: dict):
        self.name = name
        self.config = config
        self.logger = logging.getLogger(name)
        self._setup_logger()
    
    def _setup_logger(self):
        """Setup logger with file and console handlers"""
        self.logger.setLevel(logging.DEBUG)
        
        # Clear existing handlers
        self.logger.handlers.clear()
        
        # Create logs directory if it doesn't exist
        log_file = self.config['file']
        os.makedirs(os.path.dirname(log_file), exist_ok=True)
        
        # File handler with rotation
        file_handler = logging.handlers.RotatingFileHandler(
            log_file,
            maxBytes=self.config.get('max_file_size', 10485760),
            backupCount=self.config.get('backup_count', 5)
        )
        file_handler.setLevel(getattr(logging, self.config.get('file_level', 'DEBUG')))
        
        # Console handler
        console_handler = logging.StreamHandler()
        console_handler.setLevel(getattr(logging, self.config.get('console_level', 'INFO')))
        
        # Formatter
        formatter = logging.Formatter(self.config['format'])
        file_handler.setFormatter(formatter)
        console_handler.setFormatter(formatter)
        
        # Add handlers
        self.logger.addHandler(file_handler)
        self.logger.addHandler(console_handler)
    
    def trace_action(self, action: str, **kwargs):
        """Log action being taken with context"""
        context = " | ".join([f"{k}={v}" for k, v in kwargs.items()])
        self.logger.info(f"[ACTION] {action} | {context}")
    
    def trace_step(self, step: str, details: str = "", **kwargs):
        """Log step being executed"""
        context = " | ".join([f"{k}={v}" for k, v in kwargs.items()])
        if details:
            self.logger.debug(f"[STEP] {step} | {details} | {context}")
        else:
            self.logger.debug(f"[STEP] {step} | {context}")
    
    def trace_data(self, data_type: str, data_info: str, **kwargs):
        """Log data processing information"""
        context = " | ".join([f"{k}={v}" for k, v in kwargs.items()])
        self.logger.debug(f"[DATA] {data_type} | {data_info} | {context}")
    
    def trace_performance(self, operation: str, duration: float, **kwargs):
        """Log performance metrics"""
        context = " | ".join([f"{k}={v}" for k, v in kwargs.items()])
        self.logger.info(f"[PERFORMANCE] {operation} | Duration: {duration:.3f}s | {context}")
    
    def trace_error(self, error: Exception, context: str = "", **kwargs):
        """Log error with full traceback"""
        error_context = " | ".join([f"{k}={v}" for k, v in kwargs.items()])
        self.logger.error(f"[ERROR] {type(error).__name__}: {str(error)} | {context} | {error_context}")
        self.logger.debug(f"[TRACEBACK] {traceback.format_exc()}")
    
    def trace_warning(self, warning: str, context: str = "", **kwargs):
        """Log warning with context"""
        warning_context = " | ".join([f"{k}={v}" for k, v in kwargs.items()])
        self.logger.warning(f"[WARNING] {warning} | {context} | {warning_context}")
    
    def trace_success(self, operation: str, result: str = "", **kwargs):
        """Log successful operation"""
        context = " | ".join([f"{k}={v}" for k, v in kwargs.items()])
        if result:
            self.logger.info(f"[SUCCESS] {operation} | {result} | {context}")
        else:
            self.logger.info(f"[SUCCESS] {operation} | {context}")
    
    def trace_decision(self, decision: str, reasoning: str = "", **kwargs):
        """Log decision making process"""
        context = " | ".join([f"{k}={v}" for k, v in kwargs.items()])
        if reasoning:
            self.logger.info(f"[DECISION] {decision} | Reasoning: {reasoning} | {context}")
        else:
            self.logger.info(f"[DECISION] {decision} | {context}")

def trace_function(logger: TraceLogger, operation_name: str = None):
    """Decorator to trace function execution"""
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            func_name = operation_name or func.__name__
            start_time = time.time()
            
            # Log function entry
            logger.trace_action(f"Starting {func_name}", 
                              args_count=len(args), 
                              kwargs_count=len(kwargs))
            
            try:
                # Execute function
                result = func(*args, **kwargs)
                
                # Log successful completion
                duration = time.time() - start_time
                logger.trace_success(f"Completed {func_name}", 
                                   duration=f"{duration:.3f}s")
                
                if logger.config.get('performance_logging', False):
                    logger.trace_performance(func_name, duration)
                
                return result
                
            except Exception as e:
                # Log error
                duration = time.time() - start_time
                logger.trace_error(e, f"Error in {func_name}", 
                                 duration=f"{duration:.3f}s")
                raise
        
        return wrapper
    return decorator

def trace_class_methods(logger: TraceLogger, cls):
    """Decorator to trace all methods of a class"""
    for attr_name in dir(cls):
        attr = getattr(cls, attr_name)
        if callable(attr) and not attr_name.startswith('_'):
            setattr(cls, attr_name, trace_function(logger, f"{cls.__name__}.{attr_name}")(attr))
    return cls

# Global logger instances
_loggers = {}

def get_trace_logger(name: str, config: dict = None) -> TraceLogger:
    """Get or create a trace logger instance"""
    if name not in _loggers:
        if config is None:
            # Load config from file
            with open('config.yaml', 'r') as f:
                config = yaml.safe_load(f)['logging']
        _loggers[name] = TraceLogger(name, config)
    return _loggers[name]

def setup_logging():
    """Setup logging system"""
    with open('config.yaml', 'r') as f:
        config = yaml.safe_load(f)
    
    logging_config = config['logging']
    
    # Create main logger
    main_logger = get_trace_logger('stock_analysis', logging_config)
    main_logger.trace_action("Logging system initialized", 
                            level=logging_config['level'],
                            trace_enabled=logging_config.get('trace_enabled', False))
    
    return main_logger

if __name__ == "__main__":
    # Test the logging system
    logger = setup_logging()
    
    logger.trace_action("Testing logging system")
    logger.trace_step("Step 1", "Initializing test data")
    logger.trace_data("CSV", "Loading stock data", rows=100, columns=5)
    logger.trace_decision("Analysis type", "Using EMA 200 analysis", confidence="High")
    logger.trace_success("Test completed", "All systems working")
    
    # Test error logging
    try:
        raise ValueError("Test error")
    except Exception as e:
        logger.trace_error(e, "Testing error logging")

