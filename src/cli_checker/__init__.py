import httpx
import time

def main() -> None:
    fetched_urls = load_urls("urls.txt")

    for each_url in fetched_urls:
        start_time = time.perf_counter()
        url_status = check_url(each_url)
        end_time = time.perf_counter()

        elapsed_time = (end_time - start_time) * 1000

        is_up = (url_status is not None) and (url_status < 400) 

        print(f"{each_url} - Status: {url_status} - Active: {is_up} Elapsed time: {(elapsed_time):.0f}ms \n" )    


def load_urls(path: str) :
    with open(path, "r") as file:
        urls = []
        for url in file:
            url = url.strip()
            if url :
                urls.append(url)
    return urls                   

def check_url(url: str) :
    try:
        res = httpx.get(url, timeout = 5)
        return res.status_code
    except httpx.RequestError: 
        return None   