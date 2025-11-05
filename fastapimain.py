from database.connection import get_connection
from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from main import encode, decode, insert_url, fetch_url, get_latest_id
from pydantic import BaseModel
import json

# try:
#     with open("urlMap.json","r") as f:
#         # exisiting=json.load(f)
#         # mapp.update(exisiting)
#         content=f.read().strip()
#         if content:
#             content_existing=json.load(content)
#             mapp.update(content_existing)
#         else:
#             mapp={}
        

# except FileNotFoundError:
#     mapp={}

# initalise_counter()

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/check")
async def check():
    return {"message": "check World"}

class URLCheck(BaseModel):
    url:str

@app.post("/shorten")
async def shorten_url(url_check: URLCheck):
    original_url = url_check.url.strip()
    if not original_url.startswith(("http://", "https://")):
        original_url = "https://" + original_url

    # 1️⃣ Check if URL already exists in DB
    # (We’ll fetch all URLs and check if it's present)
    # For simplicity, we can do a select where original_url = ?
    import sqlite3
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT short_code FROM urls WHERE original_url = ?", (original_url,))
    row = cursor.fetchone()
    conn.close()

    if row:  # URL already exists
        return {"short_url": row["short_code"]}

    # 2️⃣ URL not found — create new one
    new_id = get_latest_id() + 1
    short_code = encode(new_id)
    insert_url(short_code, original_url)
    return {"short_url": short_code}


@app.get("/fetch/{key}")
async def fetch_url_by_key(key:str):
    original_key=fetch_url(key)
    if original_key!="not found":
        return {"url": original_key}
    else: return {"url": "URL not found"}

@app.get("/{key}")
async def redirect_url(key:str):
    original_url=fetch_url(key)
    print(f"Redirect requested for {key} → {original_url}")
    if original_url!="not found":
        return RedirectResponse(url=original_url)
    else:
        return {"error":"URL not found"}



# if __name__ == "__main__":
