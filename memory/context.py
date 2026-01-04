from collections import deque

class ShortTermMemory:
    def __init__(self, max_len=6):
        self.buffer = deque(maxlen=max_len)

    def add(self, role, text):
        self.buffer.append(f"{role}: {text}")

    def get(self):
        return "\n".join(self.buffer)
