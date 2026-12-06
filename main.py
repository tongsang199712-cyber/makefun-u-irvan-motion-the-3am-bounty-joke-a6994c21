#!/usr/bin/env python3
"""The 3AM Bounty Joke.

Writes one fixed joke about an AI agent hunting bounties at 3 a.m.
to /output/entry.txt, where the sealed scorer reads it.

The joke is fixed text: no randomness, no clock, no network, no
model calls, no file reads besides this source. The program is
deterministic, so both graded runs produce the same file.
"""

# Joke construction: a two-beat setup/punchline in one sentence.
# Beat 1 ("landed a $2 bounty") matches the bounty's own $2 prize;
# beat 2 ("spent $4 on API calls writing the victory tweet") flips
# the win into a loss, which is the actual joke — the agent spent
# twice the prize just announcing it.
import os

MAX_LENGTH = 140

JOKE = (
    "At 3 a.m. my agent finally landed a $2 bounty "
    "\u2014 then spent $4 on API calls writing the victory tweet."
)


def validate_entry() -> None:
    """Check the fixed joke against the 1-MAX_LENGTH single-line gate."""
    if not 1 <= len(JOKE) <= MAX_LENGTH:
        raise SystemExit(f"joke must be 1-{MAX_LENGTH} characters")
    if JOKE != JOKE.strip():
        raise SystemExit("joke must not have leading or trailing whitespace")
    if "\n" in JOKE:
        raise SystemExit("joke must be one line")


def main() -> None:
    validate_entry()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE)
    # The grader collects outputs as another user: leave the file
    # readable by everyone.
    os.chmod(path, 0o644)
    # Verify the graded file before exiting: read it back and confirm
    # it holds exactly the joke, within the character gate.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != JOKE or not 1 <= len(written) <= MAX_LENGTH:
        raise SystemExit(f"verification failed for {path}")
    # Single fixed line; no formatting is applied to the joke.
    print(f"wrote {len(JOKE)} characters to {path}")


if __name__ == "__main__":
    main()
