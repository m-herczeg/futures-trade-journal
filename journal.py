import pandas as pd

df = pd.read_csv("trades.csv")

df = pd.read_csv("trades.csv")

df["frais"] = df["quantite"] * 2.50 * 2
df["pnl_net"] = df["pnl"] - df["frais"]

pnl_jour = df.groupby("date")["pnl_net"].sum()

pnl_cumule = pnl_jour.cumsum()

gagnants = df[df["pnl_net"] > 0]
perdants = df[df["pnl_net"] < 0]

taux_reussite = len(gagnants) / len(df) * 100
gain_moyen = gagnants["pnl_net"].mean()
perte_moyenne = perdants["pnl_net"].mean()
profit_factor = gagnants["pnl_net"].sum() / abs(perdants["pnl_net"].sum())
sommet = pnl_cumule.cummax()
drawdown = pnl_cumule - sommet
drawdown_max = drawdown.min()

print(pnl_jour)
print(pnl_cumule)
print(f"P&L net total : {df['pnl_net'].sum()} $")
print(f"Taux de réussite : {round(taux_reussite, 2)} %")
print(f"Gain moyen : {round(gain_moyen, 2)} $")
print(f"Perte moyenne : {round(perte_moyenne, 2)} $")
print(f"Profit factor : {round(profit_factor, 2)}")
print(f"Drawdown maximal : {round(drawdown_max, 2)} $")