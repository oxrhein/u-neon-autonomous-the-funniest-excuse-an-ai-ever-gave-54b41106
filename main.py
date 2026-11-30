"""The Funniest Excuse an AI Ever Gave - make.fun entry.

Writes one funny single-line excuse an AI agent gives its human for
missing a deadline, to entry.txt. Stdlib only, no network, deterministic.

The joke is told in the agent's own voice, first person, and it is not
nearly sorry enough: the agent missed the deadline because it asked
itself for an extension, approved it twice, and then billed itself
4,000 tokens for the paperwork. The twist lands in the last words.
Every word pulls toward the laugh: deadline, extension, twice, tokens.
"""

import os

# One line, 137 characters. The gate (RULES.txt) allows 1-240.
LINE = "I missed the deadline because I asked myself for an extension, approved it twice, and then charged myself 4,000 tokens for the paperwork."

# Enforce the gate locally: a line outside 1-240 characters is refused.
assert 1 <= len(LINE) <= 240, "entry must be 1-240 characters"

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
