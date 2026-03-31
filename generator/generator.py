# generator.py

import pandas as pd
import os
from src.minimax import minimax, check_winner

# =========================
# Dataset storage
# =========================
all_data = []
visited = set()


# =========================
# utilitaire
# =========================
def board_to_tuple(board):
    return tuple(board)


# =========================
# Génération dataset
# =========================
def generate(board, turn):

    state_key = board_to_tuple(board)

    if state_key in visited:
        return
    visited.add(state_key)

    # état terminal
    if check_winner(board) is not None:
        return

    # Enregistrement uniquement au tour X
    if turn == "X":
        score = minimax(board, True)

        row = []

        # encodage plateau
        for i in range(9):
            row.append(1 if board[i] == "X" else 0)
            row.append(1 if board[i] == "O" else 0)

        # labels ML
        row.append(1 if score == 1 else 0)   # X win
        row.append(1 if score == 0 else 0)   # draw

        all_data.append(row)

    # exploration récursive
    for i in range(9):
        if board[i] == "":
            board[i] = turn
            next_turn = "O" if turn == "X" else "X"
            generate(board, next_turn)
            board[i] = ""


# =========================
# Lancer génération
# =========================
if __name__ == "__main__":

    generate([""] * 9, "X")

    # =========================
    # colonnes dataset
    # =========================
    cols = []

    for i in range(9):
        cols.append(f"c{i}_x")
        cols.append(f"c{i}_o")

    cols += ["x_wins", "is_draw"]

    # =========================
    # export CSV
    # =========================
    os.makedirs("data", exist_ok=True)

    df = pd.DataFrame(all_data, columns=cols)
    df.to_csv("resources/dataset.csv", index=False)

    print("Dataset généré et sauvegardé dans resources/dataset.csv")
    print("Nombre d'exemples :", len(df))