
def test_single_char_semantic_null():
    '''
    Одиночные символы допустимы как T1,
    но не несут семантики и не вызывают интерпретаций.
    '''
    from core.dialog import dialog_step_with_memory

    for char in [".", "?", "!", "…"]:
        reply = dialog_step_with_memory(char)
        assert char in reply
        assert "Ограничение" in reply
