from fastapi import Fastapi

app=Fastapi()

@app.get("/")
async def home():
    return "hi"
 
home()