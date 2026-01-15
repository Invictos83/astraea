from core.llm_adapter import NullLLMAdapter, LLMAdapter


_active_llm: LLMAdapter = NullLLMAdapter()


def get_llm() -> LLMAdapter:
    return _active_llm


def set_llm(adapter: LLMAdapter) -> None:
    global _active_llm
    _active_llm = adapter
