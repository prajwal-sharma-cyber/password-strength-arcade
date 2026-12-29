# 🕹️ Password Strength Arcade

Interactive game that scores practice passwords by entropy, estimates offline crack time, and gives tips. Web UI runs 100% locally; Python CLI version included with tests.

## Play / run
- Web: open `index.html` (or GitHub Pages). Never type a real password.
- CLI: `python3 src/password_strength.py` (hidden prompt) → e.g. `Excellent · 124.0 bits · offline crack estimate ~... centuries`
- Tests: `python3 -m pytest tests/` (or run test functions directly)

Educational/defensive only. Crack-time is a rough estimate at 10B guesses/sec.
Topics: `password-security`, `entropy`, `game`, `python`, `javascript`

## Pattern penalties (Dec 2026)

Entropy maths alone overrates `Qwerty2026!`. The CLI now subtracts bits
for keyboard walks (`qwerty`, `asdf`, `12345`), years, repeated-character
runs and sequences (`abc`, `234`), and explains each penalty.

```bash
python3 src/password_strength.py "Qwerty2026!"   # practice passwords only
python3 -m pytest tests/
```

## How to access

- Play online: https://raw.githack.com/prajwal-sharma-cyber/password-strength-arcade/main/index.html
- Or clone and open `index.html`: `git clone https://github.com/prajwal-sharma-cyber/password-strength-arcade`
