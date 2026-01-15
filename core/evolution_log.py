
import datetime

def log(event: str):
    with open("evolution.log", "a", encoding="utf-8") as f:
        f.write(f"{datetime.datetime.now().isoformat()} :: {event}\n")
