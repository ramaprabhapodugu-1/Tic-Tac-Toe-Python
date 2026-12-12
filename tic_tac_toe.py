
import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Tic Tac Toe")
root.geometry("400x700")
root.configure(bg="#17172B")
root.resizable(False, False)

board = [""] * 9
buttons = []
player = "X"
game_over = False

score_x = 0
score_o = 0
draws = 0

# Title
tk.Label(
    root, text="TIC TAC TOE",
    font=("Arial", 25, "bold"),
    bg="#17172B", fg="white"
).pack(pady=15)

# Status
status = tk.Label(
    root, text="Player X's Turn",
    font=("Arial", 16, "bold"),
    bg="#17172B", fg="#FFD166"
)
status.pack(pady=10)

# Scoreboard
score = tk.Label(
    root, text="X: 0    O: 0    Draw: 0",
    font=("Arial", 14, "bold"),
    bg="#292943", fg="white"
)
score.pack(pady=10)


# Check winner
def check_winner():
    wins = [
        (0,1,2), (3,4,5), (6,7,8),
        (0,3,6), (1,4,7), (2,5,8),
        (0,4,8), (2,4,6)
    ]

    for a, b, c in wins:
        if board[a] == board[b] == board[c] != "":
            return (a, b, c)

    return None


# Button click
def click(i):
    global player, game_over
    global score_x, score_o, draws

    if board[i] != "" or game_over:
        return

    board[i] = player

    color = "#38D9F5" if player == "X" else "#FF6B9D"
    buttons[i].config(text=player, fg=color)

    winner = check_winner()

    if winner:
        game_over = True

        for pos in winner:
            buttons[pos].config(bg="#36D399")

        if player == "X":
            score_x += 1
        else:
            score_o += 1

        status.config(text=f"Player {player} Wins!")
        messagebox.showinfo("Winner", f"Player {player} Wins!")

    elif "" not in board:
        game_over = True
        draws += 1
        status.config(text="Game Draw!")
        messagebox.showinfo("Result", "Game Draw!")

    else:
        player = "O" if player == "X" else "X"
        status.config(text=f"Player {player}'s Turn")

    score.config(
        text=f"X: {score_x}    O: {score_o}    Draw: {draws}"
    )


# Create 3 rows and 3 columns
frame = tk.Frame(root, bg="#17172B")
frame.pack(pady=10)

for i in range(9):
    btn = tk.Button(
        frame,
        text="",
        font=("Arial", 28, "bold"),
        width=4,
        height=2,
        bg="#292943",
        fg="white",
        relief="flat",
        command=lambda i=i: click(i)
    )

    btn.grid(row=i//3, column=i%3, padx=6, pady=6)
    buttons.append(btn)


# Restart game
def restart():
    global board, player, game_over

    board = [""] * 9
    player = "X"
    game_over = False

    status.config(text="Player X's Turn")

    for btn in buttons:
        btn.config(text="", bg="#292943", fg="white")


tk.Button(
    root,
    text="RESTART GAME",
    font=("Arial", 13, "bold"),
    bg="#FFD166",
    fg="#17172B",
    width=20,
    command=restart
).pack(pady=20)

root.mainloop()
