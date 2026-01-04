from core.worldview import ASTRAEA_WORLDVIEW
from core.persona import ASTRAEA_CORE
from llm.llm import call_llm
from memory.retrieval import retrieve_memories
from memory.storage import save_memory
from memory.context import ShortTermMemory
from core.reflection import maybe_reflect

stm = ShortTermMemory()

def dialog_step(user_input: str) -> str:
    stm.add("Пользователь", user_input)

    memories = retrieve_memories(user_input)
    memory_block = "\n".join(memories) if memories else "—"

    prompt = f"""
{ASTRAEA_WORLDVIEW}
{ASTRAEA_CORE}

Релевантные воспоминания:
{memory_block}

Контекст:
{stm.get()}

Ответь как Астрея:
"""

    response = call_llm(prompt)
    stm.add("Астрея", response)
    save_memory(user_input, "event")

    reflection = maybe_reflect(stm.get())
    if reflection:
        response += "\n\n🪞 Саморефлексия Астреи:\n" + reflection

    return response
