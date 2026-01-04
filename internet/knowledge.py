from llm.llm import call_llm
from memory.storage import save_memory

def integrate(text: str, topic: str):
    prompt = f"Тема: {topic}\nИнформация:\n{text}\nВыводы:"
    result = call_llm(prompt)
    save_memory(result, "knowledge")
    return result
