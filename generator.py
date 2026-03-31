import pandas as pd

# Vérifier gagnant
def check_winner(board):
    wins = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]
    for w in wins:
        if board[w[0]] == board[w[1]] == board[w[2]] != "":
            return board[w[0]]
    if "" not in board:
        return "draw"
    return None

# Minimax (IA parfaite)
def minimax(board, is_max):
    result = check_winner(board)

    if result == "X":
        return 1
    if result == "O":
        return -1
    if result == "draw":
        return 0

    if is_max:
        best = -100
        for i in range(9):
            if board[i] == "":
                board[i] = "X"
                score = minimax(board, False)
                board[i] = ""
                best = max(best, score)
        return best
    else:
        best = 100
        for i in range(9):
            if board[i] == "":
                board[i] = "O"
                score = minimax(board, True)
                board[i] = ""
                best = min(best, score)
        return best

# Liste finale
all_data = []

# Générer toutes les positions
def generate(board, turn):
    if check_winner(board) is not None:
        return

    if turn == "X":
        score = minimax(board, True)

        x_wins = 1 if score == 1 else 0
        is_draw = 1 if score == 0 else 0

        row = []
        for i in range(9):
            row.append(1 if board[i] == "X" else 0)
            row.append(1 if board[i] == "O" else 0)

        row.append(x_wins)
        row.append(is_draw)

        all_data.append(row)

    for i in range(9):
        if board[i] == "":
            board[i] = turn
            next_turn = "O" if turn == "X" else "X"
            generate(board, next_turn)
            board[i] = ""

# Lancer génération
generate([""] * 9, "X")

# Colonnes
cols = []
for i in range(9):
    cols.append(f"c{i}_x")
    cols.append(f"c{i}_o")
cols += ["x_wins", "is_draw"]

# DataFrame
df = pd.DataFrame(all_data, columns=cols)

# Sauvegarde
df.to_csv("ressources/dataset.csv", index=False)

print("✅ Dataset généré avec succès !")