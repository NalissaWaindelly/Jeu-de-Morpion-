# Morpion — Machine Learning 

https://ispm-edu.com/

## Groupe 
Nom du groupe : 7Pions

Membres du groupe : 
-  LANTOMALALA Waindelly Nalissa - Data Engineer / Algo Specialist
-  RANDRIANARIJAONA Annick Olivia - Data Engineer / Algo Specialist
-  RAZAKAMAHEFA Antsatiana Edena - Data Analyst / ML Engineer
-  RAZAFIMAMPIANINANA Tsaroana Ny Aina Fandresena - Data Analyst / ML Engineer
-  ANDRIANOARISOA Sataniaina Landry - Développeur Interface
-  RANDRIANASOLOMALALA Nantenaina Sarobidy - Développeur Interface
-  ANDRIAMAHEFA Feno Sitraka Gaetan Développeur Interface

## Description du projet

Ce projet consiste à développer un système hybride combinant intelligence artificielle classique (Minimax / Alpha-Beta pruning) et Machine Learning pour analyser et prédire les résultats d’un jeu (type morpion / Tic-Tac-Toe).

Le système est composé de trois piliers :

1 - Générateur de données (AI Engine)
        Simulation de parties via Minimax / Alpha-Beta
        Export automatique des parties en dataset CSV
2 - Machine Learning
        Analyse des états de jeu
        Prédiction de résultats :
            . x_win
            . o_win
            . draw
3 - Interface jouable (Hybrid Mode)
            . Mode 1 : Joueur vs IA (Minimax)
            . Mode 2 : Joueur vs ML
            . Mode 3 : Mode hybride (IA + ML décisionnel)

---



##  Structure du repository

morpion-ml/
│
├── data/
│   ├── dataset.csv              # Dataset généré par Minimax
│
├── src/
│   ├── generator.py            # Génération des parties + export CSV
│   ├── minimax.py             # IA Minimax + Alpha-Beta
│   ├── features.py            # Feature engineering
│
├── interface/
│   ├──  assets            # Interface jouable 
│   ├──  server
│   ├──  app.js
│   ├──  app_copy.js
│   ├──  morpions.css
│   ├──  morpions.html
│
├── notebook.ipynb            # EDA + ML + Analyse complète
├── README.md

---

##  Résultats ML

Objectif du modèle

Prédire les issues du jeu :

victoire de X (x_win)
victoire de O (o_win)
match nul (draw)

. Résultats des modèles
    - Baseline Models
Logistic Regression : performance de référence
Decision Tree : amélioration légère par rapport à la baseline
    - Modèle final (optimisé)
Random Forest / XGBoost (selon ton choix)
Meilleure performance globale sur les 3 classes

. Comparaison
Le modèle final dépasse clairement les baselines
Bonne capacité de généralisation
Réduction des erreurs sur les positions critiques du plateau

. Insights principaux
Les positions centrales influencent fortement les résultats
Les diagonales sont des features clés
Le dataset généré par Minimax est cohérent et exploitable



##  Q1 — Analyse des coefficients

Pour les modèles entraînés (notamment x_wins et is_draw), les coefficients les plus importants (en valeur absolue) sont généralement associés à :

La case centrale (position 4)
Les cases de coins (0, 2, 6, 8)
Certaines cases du milieu des lignes/colonnes (1, 3, 5, 7)
Influence de la case centrale

La case centrale possède souvent un coefficient élevé car elle participe à :

4 lignes gagnantes (horizontal, vertical, diagonales)
Une forte flexibilité stratégique
Influence X vs O
La présence de X dans le centre augmente fortement la probabilité de victoire (x_wins)
La présence de O dans des positions bloquantes influence davantage is_draw
Cohérence avec la stratégie humaine

Ces résultats sont cohérents avec la stratégie humaine :

Le centre est la position la plus stratégique
Les coins permettent des fourches (forks)
Les joueurs expérimentés privilégient centre + coins en priorité
---

## Q2 — Déséquilibre des classes

Le dataset n’est généralement pas parfaitement équilibré :

x_wins = 1 est souvent majoritaire
is_draw = 1 est souvent minoritaire

Cela s’explique par le fait que Minimax privilégie des stratégies optimales menant plus souvent à une victoire de X ou O qu’à un match nul.

Conséquence sur les métriques

Dans ce cas, Accuracy n’est pas suffisante, car elle peut être trompeuse.

Métriques privilégiées :
F1-score → meilleur compromis précision / rappel
AUC (ROC Curve) → performance globale indépendante du seuil
Recall (pour is_draw) → important pour détecter les matchs nuls

## Q3 — Comparaison des deux modèles
En général :

Le modèle x_wins obtient de meilleurs scores
Le modèle is_draw est plus difficile à apprendre
Pourquoi is_draw est plus difficile ?
Les situations de match nul sont plus rares
Elles dépendent de patterns subtils d’équilibre
Elles sont moins “déterministes” que les victoires
Types d’erreurs fréquentes :

Les modèles se trompent surtout dans :

les positions en fin de partie (late game)
les situations où une victoire est possible en 1 ou 2 coups
les configurations symétriques (ambiguës)


## Q4 — Mode hybride

Le mode hybride combine :

prédiction ML
validation ou correction par Minimax
Observation principale :

Le comportement est plus stable et stratégique que le mode ML seul.

Différences constatées :
Le ML seul peut faire des choix locaux optimisés mais globalement mauvais
Le mode hybride évite davantage :
les pièges tactiques
les pertes immédiates
les forks adverses



#  Vidéo
Lien : https://drive.google.com/file/u/1/d/1PXtYhJwHMoUHCZtLscOSvtBQAqYAcO_B/view?usp=drivesdk&fbclid=IwY2xjawQ4tSdleHRuA2FlbQIxMABicmlkETEzaGZMM0pTWUs1RHAxbXBYc3J0YwZhcHBfaWQQMjIyMDM5MTc4ODIwMDg5MgABHveZkgYZ0E3kmxyWOCOos8jYYGb7s40dSnq7kMgW34t4uBjT2NjMCqsZmDRn_aem_QEitWEWsojCeY3XHj7q_Hg

---

