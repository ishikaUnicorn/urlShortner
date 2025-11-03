from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from main import encode, decode, mapp, generateKey, initalise_counter
from pydantic import BaseModel
import json

try:
    with open("urlMap.json","r") as f:
        # exisiting=json.load(f)
        # mapp.update(exisiting)
        content=f.read().strip()
        if content:
            content_existing=json.load(content)
            mapp.update(content_existing)
        else:
            mapp={}
        

except FileNotFoundError:
    mapp={}

initalise_counter()

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/check")
async def root():
    return {"message": "check World"}

class URLCheck(BaseModel):
    url:str

@app.post("/shorten")
async def shortenURL(url_check:URLCheck):
    original_url = url_check.url
    #case1 - check if url already exists in our database
    for k,v in mapp.items():
        if v==original_url: #found url in our mapp
            return({"short_url": encode(int(k))})
    #case2 - we dont have it so need to encode it, store in mapp and return new key
    new_id = int(generateKey())
    new_url=encode(new_id)
    mapp[str(new_id)]=original_url
    with open("urlMap.json","w") as f:
        json.dump(mapp,f)
    return {"short_url":new_url}

@app.get("/fetch/{key}")
async def fetchURL(key:str):
    original_key=decode(str(key))
    original_url=mapp.get(str(original_key))
    if original_url: return {"url": original_url}
    else: return {"url": "error"}

@app.get("/{key}")
async def redirectURL(key:str):
    original_key=str(decode(key))
    original_url=mapp.get(original_key)
    if original_url:
        return RedirectResponse(url=original_url)
    else:
        return {"error":"url not found"}



# if __name__ == "__main__":
