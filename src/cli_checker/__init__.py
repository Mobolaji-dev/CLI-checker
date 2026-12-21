def main() -> None:
    print("Hello from cli-checker!")
    
    fetched_urls = load_urls("urls.txt")
    for each_url in fetched_urls:
        print(each_url)


def load_urls(path: str) :
    with open(path, "r") as file:
        urls = []
        for url in file:
            url = url.strip()
            if url :
                urls.append(url)
    return urls                   

