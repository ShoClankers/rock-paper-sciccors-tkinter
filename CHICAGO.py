import tkinter as tk
from tkinter import messagebox
import random


choices = ["Rock", "Paper", "Scissors"]

# Scores
user_score = 0
computer_score = 0

def play(user_choice):
    global user_score, computer_score

    computer_choice = random.choice(choices)


    if user_choice == computer_choice:
        result = "It's a Tie!"
    elif (
        (user_choice == "Rock" and computer_choice == "Scissors") or
        (user_choice == "Paper" and computer_choice == "Rock") or
        (user_choice == "Scissors" and computer_choice == "Paper")
    ):
        result = "You Win!"
        user_score += 1
    else:
        result = "Computer Wins!"
        computer_score += 1


    computer_label.config(text=f"Computer chose: {computer_choice}")
    result_label.config(text=result)
    score_label.config(
        text=f"Score - You: {user_score} | Computer: {computer_score}"
    )

def reset_game():
    global user_score, computer_score
    user_score = 0
    computer_score = 0

    computer_label.config(text="Computer chose: ")
    result_label.config(text="Make your choice!")
    score_label.config(text="Score - You: 0 | Computer: 0")

root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("400x350")


title_label = tk.Label(
    root,
    text="Rock Paper Scissors",
    font=("Arial", 18, "bold")
)
title_label.pack(pady=10)


instruction_label = tk.Label(
    root,
    text="Choose Rock, Paper, or Scissors",
    font=("Arial", 12)
)
instruction_label.pack(pady=5)


button_frame = tk.Frame(root)
button_frame.pack(pady=15)

rock_button = tk.Button(
    button_frame,
    text="Rock",
    width=10,
    command=lambda: play("Rock")
)
rock_button.grid(row=0, column=0, padx=5)

paper_button = tk.Button(
    button_frame,
    text="Paper",
    width=10,
    command=lambda: play("Paper")
)
paper_button.grid(row=0, column=1, padx=5)

scissors_button = tk.Button(
    button_frame,
    text="Scissors",
    width=10,
    command=lambda: play("Scissors")
)
scissors_button.grid(row=0, column=2, padx=5)


computer_label = tk.Label(
    root,
    text="Computer chose: ",
    font=("Arial", 12)
)
computer_label.pack(pady=10)


result_label = tk.Label(
    root,
    text="Make your choice!",
    font=("Arial", 14, "bold"),
    fg="blue"
)
result_label.pack(pady=10)


score_label = tk.Label(
    root,
    text="Score - You: 0 | Computer: 0",
    font=("Arial", 12)
)
score_label.pack(pady=10)


reset_button = tk.Button(
    root,
    text="Reset Game",
    width=15,
    command=reset_game
)
reset_button.pack(pady=15)

root.mainloop()