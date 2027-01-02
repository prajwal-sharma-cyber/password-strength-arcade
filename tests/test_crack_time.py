import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from crack_time import crack_times, humanise, MODELS

def test_weak_password_falls_fast_offline():
    assert crack_times(28)["offline-fast-hash"] == "under a second"

def test_strong_passphrase_survives_slow_hash():
    out = crack_times(77)
    assert "years" in out["offline-slow-hash"] and "years" in out["online-throttled"]

def test_slow_hash_buys_orders_of_magnitude():
    assert MODELS["offline-fast-hash"] / MODELS["offline-slow-hash"] == 1e6

def test_humanise_units():
    assert humanise(0.5) == "under a second"
    assert humanise(7200) == "2.0 hours"
