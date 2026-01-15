
import requests
import time

API_URL = "http://127.0.0.1:8000/chat"

TEST_CASES = [
    "",                             # empty
    " ",                            # space
    "a",                            # single char
    "test",                         # simple
    "a" * 10000,                    # very long
    "word " * 2000,                 # repeated words
    "asdkj123!@#",                  # noise
    "Что-то на русском",            # unicode
    "中文测试",                       # unicode CJK
    "🙂🙃🙂🙃",                        # emoji
]

errors = 0
start = time.time()

for idx, text in enumerate(TEST_CASES, 1):
    try:
        r = requests.post(API_URL, json={"message": text})
        if r.status_code != 200:
            errors += 1
            print(f"[FAIL] Case {idx}: status {r.status_code}")
        else:
            print(f"[OK] Case {idx}")
    except Exception as e:
        errors += 1
        print(f"[EXCEPTION] Case {idx}: {e}")

end = time.time()

print("==== C3-C RESULT ====")
print("Cases:", len(TEST_CASES))
print("Errors:", errors)
print("Time:", round(end - start, 2), "sec")
