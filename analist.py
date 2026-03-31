import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Charger dataset
df = pd.read_csv("ressources/dataset.csv")

print("Aperçu :")
print(df.head())

print("\nDimensions :")
print(df.shape)

# ----------------------------
# 1. Distribution des classes
# ----------------------------
print("\nDistribution x_wins :")
print(df["x_wins"].value_counts())

print("\nDistribution is_draw :")
print(df["is_draw"].value_counts())

# Graphique
sns.countplot(x="x_wins", data=df)
plt.title("Distribution de x_wins")
plt.show()

sns.countplot(x="is_draw", data=df)
plt.title("Distribution de is_draw")
plt.show()

# ----------------------------
# 2. Analyse des positions
# ----------------------------
df_win = df[df["x_wins"] == 1]

print("\nFréquence des cases pour X quand il gagne :")
print(df_win[[f"c{i}_x" for i in range(9)]].sum())

# ----------------------------
# 3. Corrélation
# ----------------------------
corr = df.corr()

plt.figure(figsize=(10,8))
sns.heatmap(corr, cmap="coolwarm")
plt.title("Heatmap des corrélations")
plt.show()