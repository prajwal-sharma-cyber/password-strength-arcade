# 🕹️ Password Strength Arcade

Interactive game that scores practice passwords by entropy, estimates offline crack time, and gives tips. Web UI runs 100% locally; Python CLI version included with tests.

## Play / run
- Web: open `index.html` (or GitHub Pages). Never type a real password.
- CLI: `python3 src/password_strength.py` (hidden prompt) → e.g. `Excellent · 124.0 bits · offline crack estimate ~... centuries`
- Tests: `python3 -m pytest tests/` (or run test functions directly)

Educational/defensive only. Crack-time is a rough estimate at 10B guesses/sec.
Topics: `password-security`, `entropy`, `game`, `python`, `javascript`
