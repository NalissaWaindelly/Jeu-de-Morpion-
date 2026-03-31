# minimax.py

# =========================
# Vérification victoire
# =========================
def check_winner(board):
    wins = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]

    for a, b, c in wins:
        if board[a] == board[b] == board[c] != "":
            return board[a]

    if "" not in board:
        return "draw"

    return None


# =========================
#  MINIMAX + ALPHA-BETA
# =========================
def minimax(board, is_max, alpha=-1000, beta=1000):
    result = check_winner(board)

    # États terminaux
    if result == "X":
        return 1
    if result == "O":
        return -1
    if result == "draw":
        return 0

    #  Joueur MAX (X)
    if is_max:
        best = -1000

        for i in range(9):
            if board[i] == "":
                board[i] = "X"
                score = minimax(board, False, alpha, beta)
                board[i] = ""

                best = max(best, score)
                alpha = max(alpha, best)

                if beta <= alpha:
                    break

        return best

    #  Joueur MIN (O)
    else:
        best = 1000

        for i in range(9):
            if board[i] == "":
                board[i] = "O"
                score = minimax(board, True, alpha, beta)
                board[i] = ""

                best = min(best, score)
                beta = min(beta, best)

                if beta <= alpha:
                    break

        return best