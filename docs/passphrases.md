# Passphrase strength (diceware-style)

`passphrase_strength()` in `src/password_strength.py` estimates a
multi-word passphrase the diceware way: each randomly chosen word from a
~7,776-word list carries about 12.9 bits, so 4 random words is roughly
52 bits and 6 words about 77 bits. The catch is stated in the advice:
that maths only holds for *random* words — quotes, lyrics and names are
guessed early. Everything runs locally; never type a real password.

## How to access / run
- Play online: https://raw.githack.com/prajwal-sharma-cyber/password-strength-arcade/main/index.html
  (GitHub Pages not yet enabled; raw.githack is the working link.)
- CLI: `python3 src/password_strength.py` (hidden prompt, practice only)
- Tests: `python3 -m pytest tests/test_passphrase.py -q`

Sample: 4 random words -> about 52 bits; each extra random word adds
about 13 bits.
