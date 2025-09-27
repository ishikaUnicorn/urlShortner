import random

counter = 0

def generateKey():
    global counter #since we are reassigning counter, have to tell py that counter is global
    counter+=1
    return str(counter)

mapp = {}


def main(urls:[]):
    # nonlocal mapp #we are just adding to existing, if we had to reassing then would have neened global
    for x in urls:
        temp=generateKey()
        print(temp,x)
        mapp[temp] = x    #url_map["abc123"] = "https://example.com" 
    
def fetch(key:str):
    # return mapp[key]
    return mapp.get(key,'not found')

if __name__ == "__main__":
    print("hi")
    main(["abcdefghijklmnopfwcwfgge.com","ghkfnoaefnlfnlwnfofijrf.com"])
    print(fetch("3"))