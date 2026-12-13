# Solana Risk Checker — no-key demo

**Free to try — run the demo, no key, no signup.** A mini token-risk scorer that runs **offline on sample data**. No network, no API key, no wallet.

![Python](https://img.shields.io/badge/python-3.9%2B-0969da) ![Solana](https://img.shields.io/badge/Solana-risk-2da44e) ![Demo](https://img.shields.io/badge/no--key-demo-8250df)

## Run it

```bash
python risk_checker.py            # score all sample tokens
python risk_checker.py RISKY1     # score one
```

```text
SAFE1    risk   0/100  [------------------------]  LOW
MID1     risk  30/100  [#######-----------------]  MEDIUM
RISKY1   risk 100/100  [########################]  EXTREME
```

## How scoring works

Five signals, 0–100 total (higher = riskier), each printed with its points so the score is auditable:

| Signal | Max points | Red flag |
|---|---|---|
| Liquidity depth | 30 | Under $5k pooled |
| Holder concentration | 25 | Top 10 wallets hold >60% |
| Mint / freeze authority | 25 | Either authority still active |
| Token age | 10 | Under 1 day old |
| Volume / liquidity | 10 | 24h volume >5× liquidity (wash-trading smell) |

Edit `data/sample_tokens.json` to score your own numbers.

## Full tools

This is a teaching-size slice of **SolLens** (token risk checker) and **Lookout** (autonomous pool-patrol agent). The full versions, plus Token Launch Radar, RedFlag scam checker, FieldProof, and 3 more tools, are in:

**Web3 & Crypto Tools Bundle — $19:** https://azuhanjun.gumroad.com/l/stcavk

> Live data in the full tools uses **your own CoinGecko key** (free Demo key works; Lookout replay and SolLens no-key fallback run without one). **API keys are not included — bring your own.**

Demo only, sample data, not financial advice. By AZU — https://2002111hhj.github.io/
