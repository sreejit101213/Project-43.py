import tkinter as tk
import random

# Create window
root = tk.Tk()
root.geometry("400x400")
root.title("Length Converter App")  # keeping exactly what they asked

# Choices
choices = ["Rock", "Paper", "Scissors"]

# Label to show result
result_label = tk.Label(root, text="Choose Rock, Paper, or Scissors", font=("Arial", 12))
result_label.pack(pady=20)

# Function to decide winner
def play(user_choice):
    computer_choice = random.choice(choices)

    if user_choice == computer_choice:
        result = "It's a Tie!"
    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Paper" and computer_choice == "Rock") or \
         (user_choice == "Scissors" and computer_choice == "Paper"):
        result = "You Win!"
    else:
        result = "Computer Wins!"

    result_label.config(
        text=f"You: {user_choice}\nComputer: {computer_choice}\n{result}"
    )

# Buttons for user choice
rock_btn = tk.Button(root, text="Rock", width=10, command=lambda: play("Rock"))
paper_btn = tk.Button(root, text="Paper", width=10, command=lambda: play("Paper"))
scissors_btn = tk.Button(root, text="Scissors", width=10, command=lambda: play("Scissors"))

rock_btn.pack(pady=10)
paper_btn.pack(pady=10)
scissors_btn.pack(pady=10)

# Run app
root.mainloop()