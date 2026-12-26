import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from password_strength import score,entropy_bits
def test_common_is_weak(): assert score("password")["label"]=="Weak"
def test_passphrase_strong(): assert score("correct horse battery staple 42!")["entropy_bits"]>80
def test_empty(): assert entropy_bits("")==0
def test_tips_for_short(): assert score("abc")["tips"]
