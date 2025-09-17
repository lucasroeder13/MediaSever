from fastapi import FastAPI
from fastapi.responses import RedirectResponse
app = FastAPI()

@app.post("/")
async def read_root():
    return {"status": "running"}

# redirect user to main page 
@app.get("/")
async def read_home():
    return RedirectResponse(url="/docs")


