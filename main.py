"""One Line on Next Week: Bitcoin and AI Agents
(u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e).

Writes one line to /output/entry.txt: a punchy single-sentence prediction
of what Bitcoin and AI agents do next week.

Gate: /output/entry.txt must be UTF-8, 1-280 characters, one sentence,
not only whitespace, no trailing newline. The chosen line is 123
characters, well inside the gate.

Chosen device: device 1 (specific weird number: $61,207 / 4,000 BTC) with
a deadpan mechanism. The winner (candidate C1, polished variant C1b) went
8-1 in the pairwise tournament, losing only to the guacamole finalist C5,
then beat C5's polished variant C5c in the final duel: its joke is
crypto-native (a stop-loss read as a shopping list — the judge covers
crypto for a living) while guacamole is broad slapstick, and it commits to
the exact price $61,207, the boldest specific outcome in the field, with
the twist ("accidentally buys 4,000 BTC") on the very last words. It beat
all three round-1 stress-test baselines (generic $60k climb, robots trade
faster, vague moon hype) 3-0.
"""

ENTRY = "Bitcoin hits $61,207 next week when an AI agent mistakes its stop-loss for a shopping list and accidentally buys 4,000 BTC."


def verify_entry(entry: str) -> None:
    """Check the entry against the bounty gate before writing it out.

    Gate: UTF-8 text, 1-280 characters, exactly one sentence, not only
    whitespace, no trailing newline. Raises ValueError on any violation.
    """
    if not isinstance(entry, str) or not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if entry != entry.rstrip("\n") or entry.endswith("\n"):
        raise ValueError("entry must not end with a trailing newline")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(entry)}")
    # One sentence: exactly one sentence-ending mark, at the very end.
    if sum(entry.count(m) for m in ".!?") != 1 or not entry.endswith((".", "!", "?")):
        raise ValueError("entry must be exactly one sentence")
    # On subject: the judge's first criterion needs Bitcoin AND AI agents
    # AND next week in the one sentence.
    lowered = entry.lower()
    for required in ("bitcoin", "ai agent", "next week"):
        if required not in lowered:
            raise ValueError(f"entry must mention {required!r}")
    entry.encode("utf-8")


def main() -> None:
    import os

    verify_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
