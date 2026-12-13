"""Solana token risk checker — no-key demo (offline sample data).

Scores a token 0-100 (higher = riskier) from five signals:
liquidity depth, holder concentration, mint/freeze authority,
token age, and volume/liquidity ratio.

Run:  python risk_checker.py                 # all sample tokens
      python risk_checker.py SAFE1 RISKY1    # specific symbols

This demo reads data/sample_tokens.json only — no network, no API key.
The full SolLens/Lookout tools in the Web3 bundle use live data with
your own CoinGecko key (keys are NOT included — bring your own):
https://azuhanjun.gumroad.com/l/stcavk
"""
import json
import sys


def score_token(t):
    """Return (score 0-100, list of (signal, points, note))."""
    parts = []

    liq = t["liquidity_usd"]
    pts = 30 if liq < 5_000 else 20 if liq < 25_000 else 10 if liq < 100_000 else 0
    parts.append(("Liquidity", pts, f"${liq:,.0f} pooled"))

    top10 = t["top10_holder_pct"]
    pts = 25 if top10 > 60 else 15 if top10 > 40 else 5 if top10 > 25 else 0
    parts.append(("Holder concentration", pts, f"top 10 hold {top10:.0f}%"))

    pts = (15 if t["mint_authority_active"] else 0) + \
          (10 if t["freeze_authority_active"] else 0)
    note = ", ".join(
        [n for n, on in [("mint", t["mint_authority_active"]),
                         ("freeze", t["freeze_authority_active"])] if on]
    ) or "both revoked"
    parts.append(("Authorities", pts, note))

    age = t["age_days"]
    pts = 10 if age < 1 else 5 if age < 7 else 0
    parts.append(("Token age", pts, f"{age:g} days old"))

    ratio = t["volume_24h_usd"] / liq if liq else 0
    pts = 10 if ratio > 5 else 5 if ratio > 2 else 0
    parts.append(("Volume / liquidity", pts, f"{ratio:.1f}x in 24h"))

    return sum(p for _, p, _ in parts), parts


def verdict(score):
    return "LOW" if score < 25 else "MEDIUM" if score < 50 else \
           "HIGH" if score < 75 else "EXTREME"


def bar(score, width=24):
    filled = round(score / 100 * width)
    return "#" * filled + "-" * (width - filled)


def main(argv):
    tokens = json.load(open("data/sample_tokens.json"))
    if argv:
        wanted = {a.upper() for a in argv}
        tokens = [t for t in tokens if t["symbol"] in wanted]
        if not tokens:
            print(f"No sample token matches {sorted(wanted)}")
            return 1
    for t in tokens:
        score, parts = score_token(t)
        print(f"\n{t['symbol']:<8} risk {score:>3}/100  [{bar(score)}]  {verdict(score)}")
        for name, pts, note in parts:
            print(f"  {name:<22} +{pts:<3} {note}")
    print("\nDemo on sample data — not financial advice.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
