"""Khoj AI Agent integration"""

import asyncio
import httpx
from typing import Dict, Any, Optional

from ..utils.config import settings
from ..utils.logger import logger


class KhojAgent:
    """Khoj AI agent client for semantic search and knowledge management"""
    
    def __init__(self):
        self.base_url = settings.khoj_url
        self.api_key = settings.khoj_api_key
        self.client = httpx.AsyncClient(
            base_url=self.base_url,
            headers={"Authorization": f"Bearer {self.api_key}"} if self.api_key else {},
            timeout=30.0
        )
    
    async def get_status(self) -> Dict[str, Any]:
        """Get Khoj service status"""
        try:
            response = await self.client.get("/api/health")
            if response.status_code == 200:
                return {
                    "status": "healthy",
                    "service": "khoj",
                    "url": self.base_url
                }
            else:
                return {
                    "status": "unhealthy",
                    "service": "khoj",
                    "error": f"HTTP {response.status_code}"
                }
        except Exception as e:
            logger.error(f"Khoj health check failed: {e}")
            return {
                "status": "error",
                "service": "khoj",
                "error": str(e)
            }
    
    async def query(self, message: str, conversation_id: Optional[str] = None) -> str:
        """Send a query to Khoj and get AI response"""
        try:
            payload = {
                "q": message,
                "conversation_id": conversation_id,
                "stream": False
            }
            
            response = await self.client.post("/api/chat", json=payload)
            
            if response.status_code == 200:
                data = response.json()
                return data.get("response", "No response received")
            else:
                logger.error(f"Khoj query failed: HTTP {response.status_code}")
                return f"Error: Unable to process query (HTTP {response.status_code})"
                
        except Exception as e:
            logger.error(f"Khoj query error: {e}")
            return f"Error: {str(e)}"
    
    async def search(self, query: str, limit: int = 10) -> Dict[str, Any]:
        """Perform semantic search with Khoj"""
        try:
            params = {
                "q": query,
                "n": limit,
                "t": "all"  # search type
            }
            
            response = await self.client.get("/api/search", params=params)
            
            if response.status_code == 200:
                return response.json()
            else:
                logger.error(f"Khoj search failed: HTTP {response.status_code}")
                return {"error": f"Search failed (HTTP {response.status_code})"}
                
        except Exception as e:
            logger.error(f"Khoj search error: {e}")
            return {"error": str(e)}
    
    async def close(self):
        """Close the HTTP client"""
        await self.client.aclose()