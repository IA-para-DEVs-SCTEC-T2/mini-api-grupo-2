"""
Simple script to run the FastAPI Items REST API server.

This script starts the uvicorn server with the FastAPI application.
The API will be available at http://localhost:8000
Interactive API documentation will be available at http://localhost:8000/docs
"""

import uvicorn

if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
