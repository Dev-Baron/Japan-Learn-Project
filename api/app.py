import json
import random

from pathlib import Path
from fastapi import FastAPI

from pydantic import BaseModel
from fastapi import HTTPException

app = FastAPI(
    title='Japan Words API',
    version='1.0.0',
    docs_url=None,
    openapi_url=None,
    redoc_url=None
)

class WordResponse(BaseModel):
    jpn: str
    rus: str

def load_data():
    base_path = Path(__file__).parent.parent
    
    words_path = base_path / 'words' / 'JapanWords.json'
    with open(words_path, 'r', encoding='utf-8') as file:
        words_data = json.load(file)
        
    phrases_path = base_path / 'words' / 'list.json'
    with open(phrases_path, 'r', encoding='utf-8') as file:
        phrases_data = json.load(file)
        
    return words_data, phrases_data

WORDS, PHRASES = load_data()

@app.get('/')
def load_root():
    return {'Hello': 'World'}

@app.get('/word', response_model=WordResponse)
async def load_word():
    try:
        word = random.choice(WORDS)
        return WordResponse(jpn=word["jpn"], rus=word["rus"])
    
    except KeyError:
        raise HTTPException(500, "Invalid word data")
    
    except Exception:
        raise HTTPException(500, "Could not retrieve word")

@app.get('/phrase', response_model=WordResponse)
async def load_phrase():
    try:
        phrase = random.choice(PHRASES)
        return WordResponse(jpn=phrase["jpn"], rus=phrase["rus"])
    
    except KeyError:
        raise HTTPException(500, "Invalid phrase data")
    
    except Exception:
        raise HTTPException(500, "Could not retrieve phrase")

@app.get('/health')
async def health_check():
    return {"status": "healthy", "words_count": len(WORDS), "phrases_count": len(PHRASES)}