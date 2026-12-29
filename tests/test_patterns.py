import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from password_strength import score, pattern_penalty
def test_keyboard_walk_penalised():
    penalty, notes = pattern_penalty("Qwerty12345!")
    assert penalty >= 15 and notes
def test_year_and_repeat_penalised():
    penalty, _ = pattern_penalty("Melbourne2026aaa")
    assert penalty >= 16
def test_passphrase_unpenalised():
    assert pattern_penalty("correct horse battery staple")[0] == 0
    assert score("correct horse battery staple 42!")["label"] == "Excellent"
def test_pattern_password_drops_label():
    assert score("Qwerty2026!")["entropy_bits"] < score("Xk9#mQ2$vL8p")["entropy_bits"]
