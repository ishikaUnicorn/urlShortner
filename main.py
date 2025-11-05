import random
import json
import sqlite3
from database.connection import get_connection

# counter = 0

digits = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"

from database.connection import init_db
init_db()

def encode(num:int):
    if num==0: 
        return digits[0]
    divisor = len(digits)
    ans=""
    while num>0:
        num,rem=divmod(num,divisor) #this will give us % for rem and // for quotient for new num
        ans=digits[rem]+ans
    return ans

def decode(key:str):
    ans=0
    for ch in key:
        char=digits.index(ch) #get works in maps in python but for strings we need to use index
        ans=ans*len(digits)+char
    return ans

# def generateKey():
#     global counter #since we are reassigning counter, have to tell py that counter is global
#     counter+=1
#     return str(counter)

# mapp = {}

# def initalise_counter():
#         global counter
#         try:
#             with open("urlMap.json","r") as f:
#                 exisiting=json.load(f)
#                 mapp.update(exisiting)
#                 if mapp:
#                     counter = max(int(k) for k,v in mapp.items())
#         except:
#             counter = 0

def insert_url(short_code, original_url):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            INSERT INTO urls (short_code, original_url)
            VALUES (?, ?)
        """, (short_code, original_url))
        conn.commit()
    except sqlite3.IntegrityError:
        print(f"[!] Skipping duplicate short_code or URL: {original_url}")
    conn.close()

def fetch_url(short_code):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT original_url FROM urls WHERE short_code = ?", (short_code,))
    row = cursor.fetchone()
    conn.close()
    return row["original_url"] if row else "not found"

def get_latest_id():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT MAX(id) FROM urls")
    result = cursor.fetchone()
    conn.close()
    return result[0] if result and result[0] else 0

def main(urls):
    counter = get_latest_id()
    for url in urls:
        counter += 1
        short_code = encode(counter)
        print(short_code, url)
        insert_url(short_code, url)
    
# def fetch(key:str):
#     # return mapp[key]
#     return mapp.get(key,'not found')

if __name__ == "__main__":
    with open("urls.txt") as f:
        urls=[line.strip() for line in f.readlines() ]
    main(urls)
    print(fetch_url("3"))