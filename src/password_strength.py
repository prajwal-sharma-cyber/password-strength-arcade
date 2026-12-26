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
def score(pw):
    bits=entropy_bits(pw); tips=[]
    if pw.lower() in COMMON: tips.append("This is a commonly used password — never use it."); bits=min(bits,10)
    if len(pw)<12: tips.append("Use at least 12 characters — a passphrase beats complexity.")
    if not re.search(r"[^A-Za-z0-9]",pw): tips.append("Add symbols or spaces.")
    if len(set(pw))<6: tips.append("Avoid repeated characters/patterns.")
    label="Weak" if bits<40 else "Fair" if bits<60 else "Strong" if bits<80 else "Excellent"
    return {"entropy_bits":bits,"label":label,"crack_time":crack_time(bits),"tips":tips or ["Great — store it in a password manager, never reuse it."]}
if __name__=="__main__":
    import sys,getpass
    pw=sys.argv[1] if len(sys.argv)>1 else getpass.getpass("Password (not stored): ")
    r=score(pw); print(f"{r['label']} · {r['entropy_bits']} bits · offline crack estimate {r['crack_time']}")
    [print(" -",t) for t in r["tips"]]
