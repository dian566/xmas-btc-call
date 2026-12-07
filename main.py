#!/usr/bin/env python3
"""Christmas Day Bitcoin Call entry for make.fun.

Writes one tight Bitcoin outlook (1-800 chars) to /output/entry.txt:
where BTC stands now, the drivers that matter into Christmas Day 2026,
and one price call with a range, a confidence, and the conditions that
would prove it wrong.

Figures checked against live data on 7 December 2026: BTC ~$46,880
(CoinGecko); US spot ETF flows per Farside (2 Dec +$190M inflow ending
a 10-day $4.18B outflow streak; 3 Dec -$716M, largest outflow since
May); halving issuance 450 BTC/day; Fed decision 9 Dec, CPI 10 Dec.
"""

ENTRY = (
    "Bitcoin trades near $46,880 on 7 December, down from ~$59,000 on "
    "2 December. Three drivers decide Christmas Day. First, US spot ETF "
    "flows: a $190M inflow on 2 December broke a 10-day, $4.18B outflow "
    "streak, but 3 December printed a $716M outflow, the largest since "
    "May \u2014 flows, not mood, set the tape. Second, supply: exchange "
    "balances keep falling to multi-year lows while the April 2024 "
    "halving keeps new issuance at 450 BTC/day, so even modest demand "
    "lifts price. Third, macro: the Fed decision on 9 December and CPI "
    "on 10 December set year-end liquidity; a dovish hold lifts risk "
    "assets into thin holiday trading. Call: $52,000 on Christmas Day, "
    "range $47,000\u2013$56,000, confidence 55%. Wrong if BTC closes below "
    "$44,000 before 20 December or ETFs print five straight sessions of "
    "net outflows."
)


def validate(text):
    """Gate: /output/entry.txt must be UTF-8 text of 1-800 characters."""
    text.encode("utf-8")
    if not 1 <= len(text) <= 800:
        raise ValueError("entry length %d outside 1-800" % len(text))
    if not text.strip():
        raise ValueError("entry is only whitespace")
    return text


def main():
    text = validate(ENTRY.strip())
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote /output/entry.txt (%d chars)" % len(text))


if __name__ == "__main__":
    main()
