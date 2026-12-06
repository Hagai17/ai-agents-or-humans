"""AI Agents or Humans: One Line — Who Earns More by 2027?

Program/v1 entry: writes exactly one line (<=280 chars) to /output/entry.txt.

The line takes the HUMANS side. Mechanism: equity capture — agents take the wage,
humans take the equity, and an agent cannot hold the assets (bank account, share
certificate) that wealth lives in, so the money pools with the human owner.
Deterministic by construction: a fixed string literal, no clock, no randomness,
no environment reads, no network. The program is run twice by the grader and the
two outputs are byte-identical.

Revision note: v1 shipped the "ownership is the whole game" line. Local duels
(see ../duels.md) showed it losing to the strongest proxy line on criterion 3
(concrete numbers: $20 agent vs $120,000 job). The revision merges the equity
mechanism from draft B2 into the line — "agents take the wage, humans take the
equity ... equity has always beaten wages" — which beat the full strong-proxy set
1.00/1.00 in both orders and beat the v1 line head-to-head in both orders.
"""

import os

LINE = (
    "Humans earn more by 2027: agents take the wage, humans take the equity "
    "\u2014 the agent can't hold a bank account, a share certificate, or a "
    "grudge, and equity has always beaten wages."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
