from .api_client import APIClient

async def random_phrase():
    client = APIClient()
    return await client._make_request("phrase")