"""Crack-time estimator: same password, three attacker models (local-only).

Entropy alone does not say how long a password survives — the attacker's
guessing rate does. This converts an entropy estimate into expected crack
time (half the keyspace on average) for: a throttled online login
(100 guesses/hour), an offline fast hash such as unsalted MD5 on a GPU rig
(10 billion/second), and a slow password hash such as bcrypt/Argon2
(10,000/second). Rates are order-of-magnitude teaching figures, stated
openly. Never type a real password anywhere to test it.
"""
import math, sys

MODELS = {"online-throttled": 100 / 3600,
          "offline-fast-hash": 1e10,
          "offline-slow-hash": 1e4}

def humanise(seconds):
    if seconds < 1: return "under a second"
    units = [("years", 365.25 * 86400), ("days", 86400), ("hours", 3600),
             ("minutes", 60), ("seconds", 1)]
    for name, size in units:
        if seconds >= size:
            value = seconds / size
            if value >= 1e6: return f"{value:.1e} {name}"
            return f"{value:,.0f} {name}" if value >= 10 else f"{value:.1f} {name}"
    return "under a second"

def crack_times(bits):
    guesses = 2 ** (bits - 1)  # expected guesses: half the keyspace
    return {model: humanise(guesses / rate) for model, rate in MODELS.items()}

if __name__ == "__main__":
    bits = float(sys.argv[1]) if len(sys.argv) > 1 else 52
    print(f"{bits:.0f} bits of entropy, expected time to crack:")
    for model, when in crack_times(bits).items():
        print(f"  {model:18} {when}")
