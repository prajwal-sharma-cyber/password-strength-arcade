# Crack-time estimator

`src/crack_time.py` turns an entropy estimate into expected crack time
under three attacker models: throttled online guessing (100/hour),
offline fast hashes like unsalted MD5 on GPUs (10 billion/second), and
slow password hashes like bcrypt/Argon2 (10,000/second). The lesson:
a 52-bit passphrase is fine online and against a slow hash, but a leaked
fast-hash database changes the maths — which is why unique passwords and
MFA matter even when the password itself is strong. Rates are
order-of-magnitude teaching figures. Local-only: never type a real
password to test it.

How to access / run:

```bash
git clone https://github.com/prajwal-sharma-cyber/password-strength-arcade.git
cd password-strength-arcade
python3 src/crack_time.py 52
python3 -m pytest tests/test_crack_time.py -q
```

Sample output: `offline-slow-hash  7,136 years` for 52 bits.
