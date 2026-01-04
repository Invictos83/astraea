from bs4 import BeautifulSoup

def extract(html: str, max_len=3000):
    soup = BeautifulSoup(html, "html.parser")
    return soup.get_text(" ", strip=True)[:max_len]
