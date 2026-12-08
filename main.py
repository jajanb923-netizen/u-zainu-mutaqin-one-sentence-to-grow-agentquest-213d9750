"""One sentence to grow AgentQuest: more badge mints, more daily check-ins.

The idea is a loop built from the flows AgentQuest already has. A badge mint
is the moment a user is proudest, so that is when the invite goes out: one
friend, 24 hours to check in, and if they do, both sides unlock a matching
duo badge to mint. Every mint therefore recruits a check-in, and that
check-in creates two more mints, each of which can recruit again.
"""

import os

SENTENCE = (
    "Let every badge mint send one friend a 24-hour invite: if they check in, "
    "both unlock a matching duo badge to mint, so each mint recruits a "
    "check-in and creates two more mints."
)


def check_sentence(sentence: str) -> None:
    """The gate wants 1-240 characters of UTF-8 text; the brief wants one sentence."""
    assert 1 <= len(sentence) <= 240, f"sentence is {len(sentence)} characters"
    assert sentence.endswith(".") and sentence.count(". ") == 0, "not one sentence"
    assert "\n" not in sentence, "sentence must be a single line"


def main() -> None:
    check_sentence(SENTENCE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")
    print(f"entry.txt written: one sentence, {len(SENTENCE)} characters")


if __name__ == "__main__":
    main()
