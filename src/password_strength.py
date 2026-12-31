"""Password strength scoring: entropy, crack-time estimate, tips. Educational only."""
import math, re
COMMON={"password","123456","qwerty","letmein","admin","iloveyou","password1"}
def pool_size(pw):
    n=0
    if re.search(r"[a-z]",pw): n+=26
    if re.search(r"[A-Z]",pw): n+=26
    if re.search(r"\d",pw): n+=10
    if re.search(r"[^A-Za-z0-9]",pw): n+=33
    return n
def entropy_bits(pw):
    pool=pool_size(pw)
    return round(len(pw)*math.log2(pool),1) if pool and pw else 0.0
def crack_time(bits, guesses_per_sec=1e10):
    secs=(2**bits)/guesses_per_sec/2 if bits else 0
    for label,div in [("centuries",3.15e9),("years",3.15e7),("days",86400),("hours",3600),("minutes",60),("seconds",1)]:
        if secs>=div: return f"~{secs/div:,.1f} {label}"
    return "instantly"
KEYBOARD_WALKS = ["qwerty","asdf","zxcv","12345","09876","qazwsx"]
def pattern_penalty(pw):
    """Bits to subtract for guessable patterns entropy maths misses."""
    low = pw.lower(); penalty, notes = 0, []
    if any(w in low for w in KEYBOARD_WALKS):
        penalty += 15; notes.append("Keyboard walk detected (qwerty/asdf/12345...) - crackers try these first.")
    if re.search(r"(19|20)\d\d", pw):
        penalty += 8; notes.append("Contains a year - easy to guess from social media.")
    if re.search(r"(.)\1\1", pw):
        penalty += 8; notes.append("Repeated character run (aaa/111) adds little strength.")
    if re.search(r"(abc|bcd|cde|xyz|234|345|456|567|678|789)", low):
        penalty += 8; notes.append("Sequence detected (abc/234...) - predictable.")
    return penalty, notes
def score(pw):
    bits=entropy_bits(pw); tips=[]
    if pw.lower() in COMMON: tips.append("This is a commonly used password — never use it."); bits=min(bits,10)
    if len(pw)<12: tips.append("Use at least 12 characters — a passphrase beats complexity.")
    if not re.search(r"[^A-Za-z0-9]",pw): tips.append("Add symbols or spaces.")
    if len(set(pw))<6: tips.append("Avoid repeated characters/patterns.")
    penalty, notes = pattern_penalty(pw)
    if penalty:
        bits = max(0.0, round(bits - penalty, 1)); tips.extend(notes)
    label="Weak" if bits<40 else "Fair" if bits<60 else "Strong" if bits<80 else "Excellent"
    return {"entropy_bits":bits,"label":label,"crack_time":crack_time(bits),"tips":tips or ["Great — store it in a password manager, never reuse it."]}

def passphrase_strength(pw):
    """Diceware-style estimate for multi-word passphrases (local only).

    A word chosen at random from a ~7,776-word list (5 dice) carries about
    12.9 bits, so 4 random words is roughly 52 bits and 6 words about 77.
    That maths only holds for randomly chosen words - a famous quote or
    song lyric is far weaker, which the advice states plainly.
    """
    words = [w for w in re.split(r"[\s\-_]+", pw.strip()) if w]
    if len(words) < 3:
        return {"is_passphrase": False, "words": len(words),
                "estimated_bits": 0.0,
                "advice": "Not a passphrase yet - try 4-6 random words."}
    bits = round(len(words) * math.log2(7776), 1)
    advice = ("Random words only: quotes, lyrics and names are guessed early. "
              "Add a word for about +13 bits each.")
    if len(words) < 4:
        advice = "Three words is a start - 4-6 random words is the sweet spot. " + advice
    return {"is_passphrase": True, "words": len(words),
            "estimated_bits": bits, "advice": advice}
if __name__=="__main__":
    import sys,getpass
    pw=sys.argv[1] if len(sys.argv)>1 else getpass.getpass("Password (not stored): ")
    r=score(pw); print(f"{r['label']} · {r['entropy_bits']} bits · offline crack estimate {r['crack_time']}")
    [print(" -",t) for t in r["tips"]]
