# features.py

# =========================
# Conversion plateau → features ML
# =========================
def board_to_features(board):
    """
    Convertit un plateau Tic-Tac-Toe en features exploitables par ML
    """

    features = []

    for i in range(9):
        # présence X
        features.append(1 if board[i] == "X" else 0)

        # présence O
        features.append(1 if board[i] == "O" else 0)

    return features


# =========================
# 📌 Features supplémentaires (optionnel mais puissant)
# =========================
def advanced_features(board):
    """
    Features plus avancées pour améliorer le ML
    """

    x_count = board.count("X")
    o_count = board.count("O")
    empty_count = board.count("")

    center = 1 if board[4] == "X" else 0

    return [
        x_count,
        o_count,
        empty_count,
        center
    ]