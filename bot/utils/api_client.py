import aiohttp
import structlog
from typing import Dict, Any

logger = structlog.get_logger()

class APIClient:
    def __init__(self, base_url: str = 'http://127.0.0.1:8000'):
        self.base_url = base_url
    
    async def _make_request(self, endpoint: str) -> Dict[str, Any]:
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(f"{self.base_url}/{endpoint}") as response:
                    if response.status == 200:
                        return await response.json()
                    else:
                        logger.error(f"API ERROR: {response.status}")
                        return {"japan": "エラー", "russian": "Ошибка загрузки"}
        
        except Exception as e:
            logger.error(f"Request FAILED: {e}")
            return {"japan": "エラー", "russian": "Ошибка соединения"}