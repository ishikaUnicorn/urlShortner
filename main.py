import random
import json

counter = 0

digits = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"

def encode(num:int):
    divisor = len(digits)
    ans=[]
    while num/divisor>0:
        ans.append(num/divisor)
        num = num/divisor
    ans.reverse()
    return ans

def decode(key:str):
    ans=0
    for ch in key:
        char=digits.get(ch)
        ans=ans*len(digits)+char
    return ans

def generateKey():
    global counter #since we are reassigning counter, have to tell py that counter is global
    counter+=1
    return str(counter)

mapp = {}


def main(urls:[]):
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