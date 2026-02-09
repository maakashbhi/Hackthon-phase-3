#!/usr/bin/env python
import sys
import os

# Add the backend directory to the Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

if __name__ == "__main__":
    import uvicorn
    from src.main import app
    
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8001
    )
