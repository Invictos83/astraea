import copy
from core.dialog import dialog_step_with_memory


def test_memory_does_not_mutate_past_states():
    memory = []
    r1 = dialog_step_with_memory("hello", memory)
    snapshot = copy.deepcopy(memory)
    r2 = dialog_step_with_memory("hello", memory)
    assert memory == snapshot


def test_memory_append_only():
    memory = []
    dialog_step_with_memory("hello", memory)
    l1 = len(memory)
    dialog_step_with_memory("world", memory)
    assert len(memory) >= l1
