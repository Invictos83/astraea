from core.dialog import dialog_step_with_memory

def test_continuity_same_input_same_output():
    text = "Проверка непрерывности"
    out1 = dialog_step_with_memory(text)
    out2 = dialog_step_with_memory(text)
    assert out1 == out2

def test_continuity_no_state_drift_multiple_calls():
    text = "Непрерывный вызов"
    first = dialog_step_with_memory(text)
    for _ in range(100):
        assert dialog_step_with_memory(text) == first

def test_continuity_different_inputs_independent():
    a = dialog_step_with_memory("A")
    b = dialog_step_with_memory("B")
    assert a != b
