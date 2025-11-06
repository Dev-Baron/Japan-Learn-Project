from .api_client import APIClient

async def random_word():
    client = APIClient()
    return await client._make_request("word")