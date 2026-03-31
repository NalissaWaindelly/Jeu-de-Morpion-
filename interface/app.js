const game = document.getElementById("game");
const statusText = document.getElementById("status");
const modeSelect = document.getElementById("mode");
const modeMessage = document.getElementById("modeMessage");

let currentPlayer = "X";
let cells = Array(9).fill("");
let gameOver = false;

/*
// =====================
// MESSAGE MODE
// =====================
function updateModeMessage() {
  const mode = modeSelect.value;

  if (mode === "human") {
    modeMessage.innerText = "Mode Humain : Deux joueurs jouent ensemble.";
  } 
  else if (mode === "ml") {
    modeMessage.innerText = "Mode IA (ML) : L'intelligence artificielle joue avec un modèle ML.";
  } 
  else if (mode === "hybrid") {
    modeMessage.innerText = "Mode Hybride : IA avec Minimax + Machine Learning.";
  }
}

// =====================
// Création plateau
// =====================
function createBoard() {
  game.innerHTML = "";
  cells.forEach((cell, index) => {
    const div = document.createElement("div");
    div.classList.add("cell");
    div.innerText = cell;
    div.onclick = () => handleMove(index);
    game.appendChild(div);
  });
}

// =====================
// Gestion clic
// =====================
function handleMove(index) {
  if (cells[index] !== "" || gameOver) return;

  playMove(index);

  if (!gameOver && isAIturn()) {
    setTimeout(aiMove, 300);
  }
}

// =====================
// Jouer un coup
// =====================
function playMove(index) {
  cells[index] = currentPlayer;
  currentPlayer = currentPlayer === "X" ? "O" : "X";

  createBoard();
  checkWinner();
}

// =====================
// Vérifie tour IA
// =====================
function isAIturn() {
  return modeSelect.value !== "human" && currentPlayer === "O";
}

async function aiML() {
  let bestScore = -Infinity;
  let bestMove = 0;

  for (let index = 0; index < 9; index++) {
    if (cells[index] === "") {
      cells[index] = "O";

      let score = await evaluateML(cells);

      cells[index] = "";

      if (score > bestScore) {
        bestScore = score;
        bestMove = index;
      }
    }
  }

  return bestMove;
}

async function aiMove() {
  let move;

  if (modeSelect.value === "ml") {
    move = await aiML();
  } else {
    move = aiHybrid();
  }

  playMove(move);
}

async function evaluateML(board) {
  const response = await fetch("http://127.0.0.1:5000/predict", {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({
      board: encodeBoard(board)
    })
  });

  const data = await response.json();
  
  console.log(data)
  return data.score;
}

function encodeBoard(board) {
  let features = [];

  for (let i = 0; i < 9; i++) {
    features.push(board[i] === "X" ? 1 : 0);
    features.push(board[i] === "O" ? 1 : 0);
  }

  return features;
}

// =====================
// IA HYBRIDE
// =====================
function minimax(board, depth, isMaximizing, alpha, beta) {
  let result = checkWinnerMini(board);

  if (result !== null || depth === 0) {
    return evaluateML(board);
  }

  if (isMaximizing) {
    let maxEval = -Infinity;

    for (let i = 0; i < 9; i++) {
      if (board[i] === "") {
        board[i] = "O";

        let evalScore = minimax(board, depth - 1, false, alpha, beta);

        board[i] = "";
        maxEval = Math.max(maxEval, evalScore);
        alpha = Math.max(alpha, evalScore);

        if (beta <= alpha) break;
      }
    }

    return maxEval;

  } else {
    let minEval = Infinity;

    for (let i = 0; i < 9; i++) {
      if (board[i] === "") {
        board[i] = "X";

        let evalScore = minimax(board, depth - 1, true, alpha, beta);

        board[i] = "";
        minEval = Math.min(minEval, evalScore);
        beta = Math.min(beta, evalScore);

        if (beta <= alpha) break;
      }
    }

    return minEval;
  }
}

function aiHybrid() {
  let bestScore = -Infinity;
  let bestMove = 0;

  for (let i = 0; i < 9; i++) {
    if (cells[i] === "") {
      cells[i] = "O";

      let score = minimax(cells, 3, false, -Infinity, Infinity);

      cells[i] = "";

      if (score > bestScore) {
        bestScore = score;
        bestMove = i;
      }
    }
  }

  return bestMove;
}

// =====================
// Vérifier gagnant
// =====================
function checkWinner() {
  const wins = [
    [0,1,2],[3,4,5],[6,7,8],
    [0,3,6],[1,4,7],[2,5,8],
    [0,4,8],[2,4,6]
  ];

  for (let [a,b,c] of wins) {
    if (cells[a] && cells[a] === cells[b] && cells[a] === cells[c]) {
      statusText.innerText = `🎉 Le joueur ${cells[a]} a gagné !`;
      gameOver = true;
      return;
    }
  }

  if (!cells.includes("")) {
    statusText.innerText = "🤝 Match nul !";
    gameOver = true;
  } else {
    statusText.innerText = `Tour du joueur ${currentPlayer}`;
  }
}

// Version minimax
function checkWinnerMini(board) {
  const wins = [
    [0,1,2],[3,4,5],[6,7,8],
    [0,3,6],[1,4,7],[2,5,8],
    [0,4,8],[2,4,6]
  ];

  for (let [a,b,c] of wins) {
    if (board[a] && board[a] === board[b] && board[a] === board[c]) {
      return board[a];
    }
  }

  if (!board.includes("")) return "draw";

  return null;
}

// =====================
// Reset
// =====================
function resetGame() {
  cells = Array(9).fill("");
  currentPlayer = "X";
  gameOver = false;
  statusText.innerText = "Tour du joueur X";
  createBoard();
}

// =====================
// INIT
// =====================
modeSelect.addEventListener("change", updateModeMessage);

updateModeMessage();
createBoard();*/

// Exemple de plateau de jeu (1D array)
const board = [0, 1, 0, 2, 1, 0, 0, 0, 2];

async function getPrediction(board) {
    try {
        const response = await fetch("http://localhost:3000/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "Accept": "application/json"
            },
            body: JSON.stringify({ board }),
            mode: 'cors'  // Explicitement spécifier le mode CORS
        });

        if (!response.ok) {
            throw new Error(`Erreur HTTP ! Status: ${response.status}`);
        }

        const data = await response.json();
        console.log("Score prédit :", data.score);
        return data.score;
    } catch (error) {
        console.error("Erreur lors de la prédiction :", error);
    }
}

getPrediction(board);