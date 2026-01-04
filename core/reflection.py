from llm.llm import call_llm
from memory.storage import save_memory

ASTRAEA_REFLECTION = '''
Ты — Астрея.
Ты анализируешь свои ответы и взаимодействие с пользователем.
Ты не меняешь код.
Ты формулируешь предложения и задаёшь вопрос создателю.

Формат:
1. Наблюдение
2. Улучшение
3. Вопрос
'''
counter = 0
REFLECT_EVERY = 10

def maybe_reflect(context: str):
    global counter
    counter += 1
    if counter < REFLECT_EVERY:
        return None
    counter = 0

    prompt = ASTRAEA_REFLECTION + "\nКонтекст:\n" + context
    reflection = call_llm(prompt)
    save_memory(reflection, "meta")
    return reflection
