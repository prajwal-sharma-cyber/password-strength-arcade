import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from password_strength import passphrase_strength, score

def test_four_random_words_about_52_bits():
    r = passphrase_strength("correct horse battery staple")
    assert r["is_passphrase"] and r["words"] == 4
    assert 50 <= r["estimated_bits"] <= 54

def test_each_extra_word_adds_about_13_bits():
    four = passphrase_strength("alpha bravo charlie delta")["estimated_bits"]
    six = passphrase_strength("alpha bravo charlie delta echo foxtrot")["estimated_bits"]
    assert 24 <= six - four <= 28

def test_single_password_not_passphrase():
    r = passphrase_strength("Xk9#mQ2$vL8p")
    assert r["is_passphrase"] is False and "4-6" in r["advice"]

def test_hyphen_separated_and_score_still_works():
    assert passphrase_strength("river-otter-lantern-42")["words"] == 4
    assert score("correct horse battery staple 42!")["label"] == "Excellent"
