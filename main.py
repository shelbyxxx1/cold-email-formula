"""Cold email formula entry.

Writes one reusable cold email formula (subject variants, trigger opener,
single reply CTA, short follow-up) to entry.txt in the output directory,
defaulting to /output when MAKEFUN_OUTPUT_DIR is unset.
"""

import os

FORMULA = """SUBJECTS (pick one):
1. [trigger] at [Company] — one question
2. How [peer] handled [trigger]
3. The [metric] gap at [Company]
4. [FirstName], quick thought on [pain]

OPENER:
Hi [FirstName] — saw [trigger] at [Company]. Teams at that stage usually watch [metric] drift as [pain] creeps in.

BODY:
We help [role]s at [vertical] companies move [metric] to [result] in [timeframe] — [peer] did it with [mechanism], no [tradeoff].

CTA:
Reply "send it" and I'll share the 3-line breakdown. No call, no deck.

FOLLOW-UP (+3 days):
One bump, then I'm out. If [pain] isn't live this quarter, reply "not now" and I'll close the loop. If it is, "send it" still works.

SWAP RULE: change only [mechanism] and [result] per product; keep the trigger, one metric, one reply CTA.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(FORMULA)


if __name__ == "__main__":
    main()
