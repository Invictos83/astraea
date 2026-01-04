ALLOWED_DOMAINS = ["wikipedia.org", "arxiv.org", "pubmed.ncbi.nlm.nih.gov"]

def is_allowed(url: str):
    return any(d in url for d in ALLOWED_DOMAINS)
