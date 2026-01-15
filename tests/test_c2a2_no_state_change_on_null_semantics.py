
def test_no_state_change_on_null_semantics():
    '''
    Семантически нулевой ввод не должен менять состояние.
    '''
    from core.state_anchor import classify_dialog_state

    state_before = classify_dialog_state("")
    state_after = classify_dialog_state(".")

    assert state_before == state_after
