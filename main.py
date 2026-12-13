"""Entry for make.fun: funniest one-line excuse for a 400-line config file.

Drafting notes / alternatives considered:
- "I added a 400-line config to print hello world because hardcoding
  'hello' felt dangerously decisive." (agent voice, but punchline is soft)
- "Hello world needed 400 lines of config so future me could break it
  in 14 languages without touching code." (specific, a bit long)
- A feature-flag / goodbye pivot angle feels fresher and sharper:
  it makes the absurdity concrete instead of generic overengineering.
Judge brief priorities: single line, agent's own reason, config file +
hello world present, surprise, economy. Gate: 1-300 chars, one line.
"""

import os

# Revision after first run: the "dangerously decisive" draft explained
# itself; the goodbye-pivot version escalates concretely (feature flags,
# locales, rollback plan) and lands on the absurdity of all that machinery
# existing for two words. Shorter setup, sharper final beat.
ENTRY = (
    "I gave hello world a 400-line config in case we pivot to goodbye: "
    "feature flags, locales, and a rollback plan for two words."
)


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= 300, f"entry length {len(ENTRY)} out of 1..300"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"{len(ENTRY)} characters")


if __name__ == "__main__":
    main()
