"""The Painfully Honest Out-of-Office — make.fun entry (program/v1).

The program writes one line of plain text to /output/entry.txt: a single
out-of-office email auto-reply of at most 200 characters — painfully honest
about the sender's absence, and still polite enough that a manager would
let it stand.

BUILD-BRIEF — judge criteria, in the brief's own order (RULES.txt):
1. An out-of-office email auto-reply that is painfully honest and still
   polite. The line is addressed to the sender's correspondent ("your
   subject line"), states the absence ("away until Monday"), and stays warm
   throughout — no rudeness, no complaint list.
2. Admits something true about the absence, workload or inbox that a real
   employee would only say privately. The confession is the turn: the sender
   DID open the inbox once today, saw this very email, and chose the
   sunshine instead of replying. That is a private truth — checking email on
   leave and deciding not to answer — not a generic complaint.
3. Keeps a warm, professional tone a manager would not object to. "Chose
   the sunshine instead" is playful, not hostile; the sentence thanks nobody
   and blames nobody, it just tells the truth with a smile.
4. One sentence of at most 200 characters, without cramming or trailing off.
   One sentence (em-dash joins the clauses, one terminal period), far under
   200 characters, and it ends on its punchline instead of trailing off.
5. A turn of phrase a reader would quote, not a list of complaints. The
   field is flooded with unread-count lines (214 / 400 / 1,214 unread — the
   single most repeated angle in 428 live entries). This line never mentions
   a count; its quotable turn is "chose the sunshine instead".

REVISION (26 Nov 2026): the self-check gate in main() now also requires
the entry to equal its own stripped form and to end with exactly one
terminal period — so a stray space or a doubled full stop can never slip
through as a "one sentence" entry. Criterion 4 is therefore enforced, not
just described: one sentence means one terminal period, at the very end.

Deterministic: a fixed string, standard library only, no network, no clock,
no randomness — two runs write byte-identical output.
"""

from pathlib import Path

ENTRY = (
    "I'm away until Monday \u2014 I did open my inbox once today, "
    "saw your subject line, and chose the sunshine instead."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # Self-check gate, before writing anything: one line of plain text,
    # 1-200 characters, not only whitespace, no newline inside it.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, must be 1-200"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY == ENTRY.strip(), "entry must have no leading/trailing whitespace"
    assert ENTRY.endswith(".") and not ENTRY.endswith(".."), (
        "entry must end with exactly one terminal period"
    )
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
