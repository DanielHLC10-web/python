import random
import tkinter as tk

options = ["Rock", "Paper", "Scissors"]
your_score = 0
comp_score = 0


def check_winner(player, comp):
    if player == comp:
        return "Tie!"
    elif (
        (player == "Rock" and comp == "Scissors")
        or (player == "Paper" and comp == "Rock")
        or (player == "Scissors" and comp == "Paper")
    ):
        return "You win!"
    else:
        return "Computer wins!"


def pick(player):
    global your_score, comp_score

    comp = random.choice(options)
    outcome = check_winner(player, comp)

    if outcome == "You win!":
        your_score = your_score + 1
    elif outcome == "Computer wins!":
        comp_score = comp_score + 1

    status.config(text=f"You: {player} | Computer: {comp} -> {outcome}")
    score.config(text=f"Your Score: {your_score} | Computer Score: {comp_score}")


def choose_rock():
    pick("Rock")


def choose_paper():
    pick("Paper")


def choose_scissors():
    pick("Scissors")


def reset():
    global your_score, comp_score
    your_score = 0
    comp_score = 0
    status.config(text="Click a button to play!")
    score.config(text="Your Score: 0 | Computer Score: 0")


window = tk.Tk()
window.title("Rock Paper Scissors")
window.geometry("350x180")

status = tk.Label(window, text="Click a button to play!", font=("Arial", 11))
status.pack(pady=15)

tk.Button(window, text="Rock", width=10, command=choose_rock).pack(
    side=tk.LEFT, padx=10
)
tk.Button(window, text="Paper", width=10, command=choose_paper).pack(
    side=tk.LEFT, padx=10
)
tk.Button(window, text="Scissors", width=10, command=choose_scissors).pack(
    side=tk.LEFT, padx=10
)

score = tk.Label(
    window, text="Your Score: 0 | Computer Score: 0", font=("Arial", 11)
)
score.pack(side=tk.BOTTOM, pady=15)

tk.Button(window, text="Reset", command=reset).pack(side=tk.BOTTOM)

window.mainloop()