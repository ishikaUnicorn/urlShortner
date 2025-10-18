import random
import json

counter = 0

digits = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"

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

def generateKey():
    global counter #since we are reassigning counter, have to tell py that counter is global
    counter+=1
    return str(counter)

mapp = {}

def initalise_counter():
        global counter
        try:
            with open("urlMap.json","r") as f:
                exisiting=json.load(f)
                mapp.update(exisiting)
                if mapp:
                    counter = max(int(k) for k,v in mapp.items())
        except:
            counter = 0

def main(urls):
    with open("urlMap.json") as f:
        # existing_urls=[lines.strip() for lines in f.readlines()] - wrong cause json has everything in 1 line
        existing_urls=json.load(f)
    # nonlocal mapp #we are just adding to existing, if we had to reassing then would have neened global
    #have to update mapp with the urls from json
    mapp = existing_urls
    for x in urls:
        if x not in existing_urls:
            temp=generateKey()
            print(temp,x)
            mapp[temp] = x    #url_map["abc123"] = "https://example.com"

    with open("urlMap.json","w") as f:
        json.dump(mapp,f)
    
def fetch(key:str):
    # return mapp[key]
    return mapp.get(key,'not found')

if __name__ == "__main__":
    with open("urls.txt") as f:
        urls=[line.strip() for line in f.readlines() ]
    main(urls)
    print(fetch("3"))