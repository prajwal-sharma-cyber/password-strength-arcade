

## Crack-time estimator (2 Jan 2027)

`src/crack_time.py` converts entropy into expected crack time for three
attacker models — throttled online guessing, offline fast hash, offline
slow hash (bcrypt/Argon2) — showing why the same passphrase can be safe
in one breach and not another. Local-only, as always: never type a real
password. Notes: [`docs/crack-time.md`](docs/crack-time.md). Play online:
https://raw.githack.com/prajwal-sharma-cyber/password-strength-arcade/main/index.html

```bash
python3 src/crack_time.py 52
python3 -m pytest tests/test_crack_time.py -q
```
