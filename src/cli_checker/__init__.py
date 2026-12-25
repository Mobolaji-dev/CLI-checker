from fastapi import FastAPI, HTTPException
from pathlib import Path
import httpx
import time

app = FastAPI()

# root directory
@app.get("/")
def root():
  return ("Welcome to Website Checker")

# get a list of all saved urls

@app.get("/urls")
def list_urls():
    return load_urls()


# check url
@app.post("/check")
def url_data(url: str):
    try:
        start_time = time.perf_counter()
        url_status = check_url(url)
        end_time = time.perf_counter()

        elapsed_time = (end_time - start_time) * 1000

        is_up = (url_status is not None) and (url_status < 400) 

        data = (f"{url} - Status: {url_status} - Active: {is_up} Elapsed time: {(elapsed_time):.0f}ms" )
        return data

    except:
        raise HTTPException(status_code=404, detail="Invalid Url" )




# get urls

url_path = Path(__file__).resolve().parents[2]/"urls.txt"

def load_urls() :
    print(url_path, url_path.exists())
    with open(url_path, "r") as file:
        urls = []
        for url in file:
            url = url.strip()
            if url :
                urls.append(url)

        print(type(urls), len(urls))        
    return urls      



# check user-inputed url

def check_url(url: str) :
    try:
        res = httpx.get(url, timeout = 5)
        return res.status_code
    except httpx.RequestError: 
        return None   































































# import httpx
# import time


# def main() -> None:
#     fetched_urls = load_urls("urls.txt")

#     for each_url in fetched_urls:
#         start_time = time.perf_counter()
#         url_status = check_url(each_url)
#         end_time = time.perf_counter()

#         elapsed_time = (end_time - start_time) * 1000

#         is_up = (url_status is not None) and (url_status < 400) 

#         print(f"{each_url} - Status: {url_status} - Active: {is_up} Elapsed time: {(elapsed_time):.0f}ms \n" )    


             

# def check_url(url: str) :
#     try:
#         res = httpx.get(url, timeout = 5)
#         return res.status_code
#     except httpx.RequestError: 
#         return None   