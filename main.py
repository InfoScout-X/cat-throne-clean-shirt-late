"""One Line: The Funniest Reason You Are Running Late Today.

The cat promoted the clean shirt; negotiation took time.
Gate: /output/entry.txt, UTF-8, 1-200 characters, not only whitespace.
Revised: 'maintained eye contact' is the vivid beat; keep it.
"""

import os

TEXT = "I'm late because my cat sat on my clean shirt, maintained eye contact, and promoted it to her throne — I had to negotiate."


def main() -> None:
    assert 1 <= len(TEXT) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
