"""n8n Workflow Manager integration"""

import asyncio
import httpx
from typing import Dict, Any, List, Optional

from ..utils.config import settings
from ..utils.logger import logger


class N8nManager:
    """n8n workflow automation manager"""
    
    def __init__(self):
        self.base_url = settings.n8n_url
        self.api_key = settings.n8n_api_key
        self.client = httpx.AsyncClient(
            base_url=self.base_url,
            headers={
                "X-N8N-API-KEY": self.api_key,
                "Content-Type": "application/json"
            } if self.api_key else {},
            timeout=60.0
        )
    
    async def get_status(self) -> Dict[str, Any]:
        """Get n8n service status"""
        try:
            response = await self.client.get("/rest/health")
            if response.status_code == 200:
                return {
                    "status": "healthy",
                    "service": "n8n",
                    "url": self.base_url
                }
            else:
                return {
                    "status": "unhealthy",
                    "service": "n8n",
                    "error": f"HTTP {response.status_code}"
                }
        except Exception as e:
            logger.error(f"n8n health check failed: {e}")
            return {
                "status": "error",
                "service": "n8n",
                "error": str(e)
            }
    
    async def list_workflows(self) -> List[Dict[str, Any]]:
        """List all available workflows"""
        try:
            response = await self.client.get("/rest/workflows")
            
            if response.status_code == 200:
                workflows = response.json()
                return workflows.get("data", [])
            else:
                logger.error(f"Failed to list workflows: HTTP {response.status_code}")
                return []
                
        except Exception as e:
            logger.error(f"Error listing workflows: {e}")
            return []
    
    async def execute_workflow(
        self, 
        workflow_id: str, 
        input_data: Dict[str, Any] = None
    ) -> Dict[str, Any]:
        """Execute a workflow by ID with optional input data"""
        try:
            payload = {}
            if input_data:
                payload["data"] = input_data
            
            response = await self.client.post(
                f"/rest/workflows/{workflow_id}/execute",
                json=payload
            )
            
            if response.status_code == 200:
                result = response.json()
                return {
                    "success": True,
                    "execution_id": result.get("executionId"),
                    "result": result
                }
            else:
                logger.error(f"Workflow execution failed: HTTP {response.status_code}")
                return {
                    "success": False,
                    "error": f"Execution failed (HTTP {response.status_code})"
                }
                
        except Exception as e:
            logger.error(f"Workflow execution error: {e}")
            return {
                "success": False,
                "error": str(e)
            }
    
    async def get_execution_status(self, execution_id: str) -> Dict[str, Any]:
        """Get the status of a workflow execution"""
        try:
            response = await self.client.get(f"/rest/executions/{execution_id}")
            
            if response.status_code == 200:
                return response.json()
            else:
                logger.error(f"Failed to get execution status: HTTP {response.status_code}")
                return {"error": f"Status check failed (HTTP {response.status_code})"}
                
        except Exception as e:
            logger.error(f"Execution status error: {e}")
            return {"error": str(e)}
    
    async def close(self):
        """Close the HTTP client"""
        await self.client.aclose()