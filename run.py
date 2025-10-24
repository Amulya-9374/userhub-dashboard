"""
Run script for FastAPI Dashboard Application
Simple script to start the application using uvicorn
"""

import uvicorn

if __name__ == "__main__":
    # Run the FastAPI application
    # app.main:app - refers to the 'app' instance in app/main.py
    # host: localhost address
    # port: server port
    # reload: enable auto-reload on code changes (development mode)
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)

