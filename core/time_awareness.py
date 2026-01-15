
from datetime import datetime
import requests

def get_time():
    """
    Возвращает:
    - строку локального времени (YYYY-MM-DD HH:MM:SS)
    - источник: 'internet' или 'system'
    """
    try:
        r = requests.get("http://worldtimeapi.org/api/ip", timeout=3)
        if r.ok:
            data = r.json()
            dt = datetime.fromisoformat(data["datetime"])
            return dt.strftime("%Y-%m-%d %H:%M:%S"), "internet"
    except Exception:
        pass

    # fallback — системное локальное время
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "system"



