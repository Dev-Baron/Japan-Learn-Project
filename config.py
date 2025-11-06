import os
from pathlib import Path
from dotenv import load_dotenv

class SecConfig:
    def __init__(self):
        load_dotenv()
        if not Path('.env').exists():
            raise FileNotFoundError('Файл .env не был найден')
        
        self.BOT_TOKEN = os.getenv('BOT_TOKEN')
        
Config = SecConfig()