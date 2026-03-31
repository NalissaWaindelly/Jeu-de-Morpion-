import pandas as pd
import pickle
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score, confusion_matrix

# Charger dataset
df = pd.read_csv("dataset.csv")

X = df.drop(columns=["x_wins", "is_draw"])
x_wins = df["x_wins"]
is_draw = df["is_draw"]

print(X.shape)   # doit afficher (nb_lignes, 18)
print(x_wins.shape)  # (nb_lignes,)
print(is_draw.shape)

print("mampiseo ny x_wins: ", x_wins)
print("mampiseo ny is_draw: ", is_draw)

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


# séparation des données
X_train, X_test, y1_train, y1_test = train_test_split(X, x_wins, test_size=0.2, random_state=42)
_, _, y2_train, y2_test = train_test_split(X, is_draw, test_size=0.2, random_state=42)


# modèles
model_xwins = LogisticRegression(max_iter=1000)
model_draw = LogisticRegression(max_iter=1000)

# entraînement
model_xwins.fit(X_train, y1_train)
model_draw.fit(X_train, y2_train)

# prédictions
y1_pred = model_xwins.predict(X_test)
y2_pred = model_draw.predict(X_test)

# x_wins
print("=== x_wins ===")
print("Accuracy:", accuracy_score(y1_test, y1_pred))
print("F1-score:", f1_score(y1_test, y1_pred))
print("Matrice de confusion:\n", confusion_matrix(y1_test, y1_pred))

# is_draw
print("\n=== is_draw ===")
print("Accuracy:", accuracy_score(y2_test, y2_pred))
print("F1-score:", f1_score(y2_test, y2_pred))
print("Matrice de confusion:\n", confusion_matrix(y2_test, y2_pred))


model_xwins = RandomForestClassifier(n_estimators=100, random_state=42)
model_draw = RandomForestClassifier(
    n_estimators=100,
    class_weight="balanced",
    random_state=42
)

model_xwins.fit(X_train, y1_train)
model_draw.fit(X_train, y2_train)

y1_pred = model_xwins.predict(X_test)
y2_pred = model_draw.predict(X_test)


print("=== x_wins ===")
print("Accuracy:", accuracy_score(y1_test, y1_pred))
print("F1-score:", f1_score(y1_test, y1_pred))
print("Confusion matrix:\n", confusion_matrix(y1_test, y1_pred))

print("\n=== is_draw ===")
print("Accuracy:", accuracy_score(y2_test, y2_pred))
print("F1-score:", f1_score(y2_test, y2_pred))
print("Confusion matrix:\n", confusion_matrix(y2_test, y2_pred))

importance = pd.Series(model_xwins.feature_importances_, index=X.columns)
print(importance.sort_values(ascending=False))

# Sauvegarder le modèle x_wins
with open("model_xwins.pkl", "wb") as f:
    pickle.dump(model_xwins, f)

# Optionnel : sauvegarder aussi le modèle is_draw
with open("model_draw.pkl", "wb") as f:
    pickle.dump(model_draw, f)