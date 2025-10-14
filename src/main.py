#!/usr/bin/env python3
"""
AIMashSync - AI-first mashup platform
Main application entry point
"""

import asyncio
import os
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from contextlib import asynccontextmanager

from agents.khoj_agent import KhojAgent
from workflows.n8n_manager import N8nManager
from utils.config import settings
from utils.logger import logger


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager"""
    logger.info("Starting AIMashSync...")
    
    # Initialize components
    app.state.khoj_agent = KhojAgent()
    app.state.n8n_manager = N8nManager()
    
    yield
    
    logger.info("Shutting down AIMashSync...")


app = FastAPI(
    title="AIMashSync",
    description="AI-first mashup: personal agent connectivity, workflow automation, and R&D turbo",
    version="0.1.0",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "message": "AIMashSync API is running!",
        "version": "0.1.0",
        "status": "healthy"
    }


@app.get("/api/agents/khoj/status")
async def khoj_status():
    """Check Khoj agent status"""
    try:
        status = await app.state.khoj_agent.get_status()
        return status
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/agents/khoj/query")
async def khoj_query(query: dict):
    """Send query to Khoj agent"""
    try:
        response = await app.state.khoj_agent.query(query.get("message", ""))
        return {"response": response}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/workflows/n8n/status")
async def n8n_status():
    """Check n8n workflow manager status"""
    try:
        status = await app.state.n8n_manager.get_status()
        return status
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/workflows/n8n/execute")
async def execute_workflow(workflow_data: dict):
    """Execute n8n workflow"""
    try:
        result = await app.state.n8n_manager.execute_workflow(
            workflow_data.get("workflow_id"),
            workflow_data.get("input_data", {})
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "main:app",
        host=settings.app_host,
        port=settings.app_port,
        reload=settings.debug,
        log_level=settings.log_level
    )