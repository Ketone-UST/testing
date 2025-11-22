from fastapi import FastAPI
import uvicorn
import os
app = FastAPI()
@app.get('/')
def home():
    return ("Hello")

@app.get('/health')

def health():
    return ("OK")

if __name__ == "__main__":
    uvicorn.run(host="0.0.0.0", port=8000)