# Futures Trade Journal

Python tool that analyses a futures trading journal: net P&L per trade and per day, cumulative P&L, and key trading statistics.

> **Note:** the trades are simulated (random generator with a fixed seed), so results are reproducible.

## What it does

- Generates 100 simulated trades on ES, NQ, CL and GC with contract-specific multipliers
- Computes net P&L after fees, per trade and per day
- Reports win rate, average win and loss, profit factor and maximum drawdown

## Results (October 2026, simulated)

| Metric | Value |
|---|---|
| Net P&L | -8,898.90 $ |
| Win rate | 49 % |
| Average win | 580.72 $ |
| Average loss | -732.43 $ |
| Profit factor | 0.76 |
| Max drawdown | -14,141.10 $ |

A 49 % win rate is not enough on its own: the average loss (-732 USD) is larger
than the average win (+581 USD), so each trade loses about 89 USD on average and the
profit factor is only 0.76. This is expected with random entries: without an
edge, gross P&L stays close to zero and fees push it below. The maximum drawdown
(-14,141 USD) is much deeper than the final loss (-8,899 USD), which is why trading
desks set drawdown limits and not only loss limits per trade.

## How to run

```
pip install -r requirements.txt
python generateur.py
python journal.py
```
## Learning exercises

The `exercices/` folder contains the Python exercises written while learning the basics
(variables, functions, loops, dictionaries, first steps with pandas).

## About

Former CME futures and options trader (2 years) and MSc Finance student at
Université des Antilles, available from February 2027 for roles in trading,
execution, risk control or middle office in the Nordics.