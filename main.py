
# Rock-Paper-Scissors Game (Tkinter)
# Player vs Computer

import tkinter as tk
import random

class RPSGame:
    def __init__(self, master):
        self.master = master
        master.title("Rock-Paper-Scissors")
        self.choices = ["Rock", "Paper", "Scissors"]

        self.label = tk.Label(master, text="Choose Rock, Paper, or Scissors:", font=("Helvetica", 14))
        self.label.pack(pady=10)

        button_frame = tk.Frame(master)
        button_frame.pack(pady=10)

        for choice in self.choices:
            b = tk.Button(button_frame, text=choice, font=("Helvetica", 14), width=10,
                          command=lambda c=choice: self.play(c))
            b.pack(side=tk.LEFT, padx=5)

        self.result_label = tk.Label(master, text="", font=("Helvetica", 14))
        self.result_label.pack(pady=10)

        self.score_label = tk.Label(master, text="Player: 0 | Computer: 0", font=("Helvetica", 12))
        self.score_label.pack(pady=5)

        self.player_score = 0
        self.computer_score = 0

        restart_btn = tk.Button(master, text="Restart", command=self.restart)
        restart_btn.pack(pady=5)

        quit_btn = tk.Button(master, text="Quit", command=master.quit)
        quit_btn.pack(pady=5)

    def play(self, player_choice):
        computer_choice = random.choice(self.choices)
        result_text = f"You chose {player_choice}, Computer chose {computer_choice}.\n"

        if player_choice == computer_choice:
            result_text += "It's a draw!"
        elif (player_choice == "Rock" and computer_choice == "Scissors") or              (player_choice == "Paper" and computer_choice == "Rock") or              (player_choice == "Scissors" and computer_choice == "Paper"):
            result_text += "You win!"
            self.player_score += 1
        else:
            result_text += "Computer wins!"
            self.computer_score += 1

        self.result_label.config(text=result_text)
        self.score_label.config(text=f"Player: {self.player_score} | Computer: {self.computer_score}")

    def restart(self):
        self.player_score = 0
        self.computer_score = 0
        self.result_label.config(text="")
        self.score_label.config(text="Player: 0 | Computer: 0")

if __name__ == "__main__":
    root = tk.Tk()
    app = RPSGame(root)
    root.mainloop()
