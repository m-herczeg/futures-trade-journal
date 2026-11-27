import pandas as pd

df = pd.read_csv("trades.csv")

df = pd.read_csv("trades.csv")

df["frais"] = df["quantite"] * 2.50 * 2
df["pnl_net"] = df["pnl"] - df["frais"]

pnl_jour = df.groupby("date")["pnl_net"].sum()

pnl_cumule = pnl_jour.cumsum()

print(pnl_jour)
print(pnl_cumule)
print(f"P&L net total : {df['pnl_net'].sum()} $")