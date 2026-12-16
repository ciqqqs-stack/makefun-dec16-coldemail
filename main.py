#!/usr/bin/env python3
"""Write a reusable cold email formula to entry.txt."""
import os
from pathlib import Path

FORMULA = """SUBJECT - pick one, A/B test:
1. [Name], quick idea for [company]
2. [specific trigger] -> [result]?
3. Cut [pain] at [company]?
4. [similar team] cut [pain] by [%] - relevant?

Hi [Name],

Saw [specific trigger: launch/hiring/post/expansion] at [company]. That usually creates [pain] for [team/role] - is that live for you?

We help [similar team/customer] get [result + number] in [timeframe] with [product]: [one-line mechanism], no [objection: new headcount/tool switch]. [Proof: e.g. "Acme saved 6 hrs/week."]

Open to it? Reply "send" and I'll send a 2-minute teardown mapped to [company] - no call, no deck.

- [Your name], [role], [product]

P.S. Wrong person? Point me to who owns [pain] and I'll leave you alone.

FOLLOW-UP (day 3, same thread):
[Name], quick bump - want the [company] teardown, or should I close this out? A "not now" is fine too.

SWAP RULE: change only the [] fields; keep one trigger, one pain, one result, one ask. Works for any product.
"""

def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(FORMULA, encoding="utf-8")
    print(FORMULA)
    print(f"[{len(FORMULA)} characters]")

if __name__ == "__main__":
    main()
